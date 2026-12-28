"""Mirror complete, verified player releases. Never rebuild from a source tree."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import json, os, re
from urllib.request import Request, urlopen
from zipfile import ZipFile
from compatibility import MENU, parents, files, hashes, parent_files, parent_hashes, parent_sources

CAMPER_BETAS = ('v0.8.1', 'v0.8.2')

names = {
    'uttaf': 'BaronsUnderTheTweaksAndFixes',
    'utskangaroo': 'CamperMini',
    'utsroadrituals': 'RoadRituals_Standalone',
    'utssierra': 'SIERRA98',
    'utswagon': 'Wagon',
}


def api(repo, path):
    headers = {}
    if os.getenv('GH_TOKEN'):
        headers['Authorization'] = 'Bearer '+os.environ['GH_TOKEN']
    with urlopen(Request(f'https://api.github.com/repos/21baronth/{repo}/{path}',headers=headers),timeout=30) as response:
        return json.load(response)

def fetch(asset):
    with urlopen(asset['browser_download_url'], timeout=90) as stream:
        data = stream.read()
    if asset.get('digest') != 'sha256:' + sha256(data).hexdigest():
        raise ValueError(f"GitHub digest mismatch for {asset['name']}")
    return data


def unpack(data, expected):
    with ZipFile(BytesIO(data)) as z:
        if sorted(z.namelist()) != sorted(expected):
            raise ValueError('Unexpected ZIP contents')
        return {Path(n).name: z.read(n) for n in expected}


def current_uttaf(repo, name):
    # Earlier parent ZIPs shipped the retired Combined patch and older adapters.
    match = re.fullmatch(r'UnderTheSand_BaronsUnderTheTweaksAndFixes_v(\d+)\.(\d+)\.(\d+)_\d+_P\.pak', name)
    return repo == 'uttaf' and match is not None and tuple(map(int, match.groups())) >= (2, 18, 0)


def verify(repo, name, manual, installer, assets, menu=None):
    contents = ['Install.cmd', 'Repair.cmd', 'Install.ps1', 'MODDING_POLICY.md', 'Readme.txt', name]
    # Older parent releases predate the shared menu. Hub ZIPs must match it exactly.
    with ZipFile(BytesIO(installer)) as z:
        if 'Patches/' + MENU in z.namelist():
            contents.append('Patches/' + MENU)
        helpers = [n for n in z.namelist() if re.fullmatch(r'BaronPatchRepair-1\.0\.\d+\.exe', n)]
        if len(helpers) > 1:
            raise ValueError('Multiple repair apps in ' + repo)
        contents.extend(helpers)
    # Parent releases predating Beta 17 have seven patches. Verify original bundles against their original manifest.
    available = (parent_hashes if assets is not None and not current_uttaf(repo, name) else hashes).copy()
    if assets is not None and repo != 'uttaf' and 'spare' in files:
        with ZipFile(BytesIO(installer)) as z:
            if 'Patches/' + files['spare'] not in z.namelist():
                available.pop(files['spare'])
    installed = unpack(installer, contents + ['Patches/' + n for n in available])
    if menu is not None and installed.get(MENU) != menu:
        raise ValueError(f'Missing or mismatched menu in {repo}')
    if helpers:
        helper = installed[helpers[0]]
        if not helper.startswith(b'MZ') or sha256(helper).hexdigest().encode() not in installed['Install.ps1']:
            raise ValueError('Unverified repair app in ' + repo)
        embedded = unpack(helper, list(available))
        if any(embedded[n] != installed[n] for n in available):
            raise ValueError('Repair patches differ in ' + repo)
    if installed[name] != manual:
        raise ValueError(f'{repo} manual and installer PAKs differ')
    for n, digest in available.items():
        if sha256(installed[n]).hexdigest() != digest:
            raise ValueError(f'Unexpected patch in {repo} installer: {n}')
    for key in (parents if current_uttaf(repo, name) else parent_sources)[repo]:
        n = parent_files[key]
        if key == 'spare' and repo == 'utskangaroo': continue
        if assets is not None and assets[n]['digest'] != 'sha256:' + parent_hashes[n]:
            raise ValueError(f'Patch differs in parent release: {repo}/{n}')
    for n, data in installed.items():
        if n.endswith('.pak') and bytes.fromhex('e1126f5a') not in data[-2048:]:
            raise ValueError(f'Invalid PAK footer in {n}')
    return installed


# Collect from one verified release per patch. Write once after all workers finish.
mirrors = {}


def mirror_patches():
    for name in hashes:
        (Path('site/downloads') / name).write_bytes(mirrors[name])


def mod_releases(repo, rows):
    return [r for r in rows if not (repo == 'utskangaroo' and r['tag_name'] in ('v0.6.0','v0.8.0'))
            and not (repo == 'uttaf' and r['tag_name'].startswith('vehicle-book-v'))]


def describe(repo, api):
    # Prereleases include the public camper beta and Wagon test builds.
    releases = sorted(api(repo, 'releases'), key=lambda r: r['published_at'] or '', reverse=True)
    release = next(r for r in mod_releases(repo, releases) if not r['draft'] and r['published_at'])
    tag = release['tag_name']
    if not re.fullmatch(r'v\d+\.\d+\.\d+(?:-beta\d+(?:\.\d+)?)?', tag):
        raise ValueError(f'Unexpected version for {repo}')
    assets = {a['name']: a for a in release['assets'] if a['state'] == 'uploaded'}
    suffix = r'\d+_P\.pak'
    pattern = rf'UnderTheSand_{names[repo]}_{re.escape(tag)}_{suffix}'
    name, = [n for n in assets if re.fullmatch(pattern, n)]
    setup = f'{repo}_{tag}_Installer.zip'
    version = tag + {'utskangaroo': ' Public Beta', 'utswagon': ' Test' if tag.startswith('v0.') else ''}.get(repo, '')
    build = re.search(r'Update (\d+) \(Windows build (\d+)\)', release['body'] or '')
    compatibility = f'Update {build[1]} · Steam build {build[2]}' if build else ''
    if repo == 'utskangaroo' and tag in CAMPER_BETAS:
        for suffix in ('Public_Beta', 'Optional_Compatibility'):
            if f'Kangaroo_{tag}_{suffix}.zip' not in assets:
                raise ValueError('Missing Kangaroo archive: ' + suffix)
        compatibility = 'Update 36 · Steam build 27473603'
    elif setup not in assets:
        raise ValueError(f'Missing Windows installer for {repo} {tag}')
    return assets, name, setup, version, compatibility


def package(repo, api):
    assets, name, setup, version, compatibility = describe(repo, api)
    tag = version.split()[0]
    if repo == 'utskangaroo' and tag in CAMPER_BETAS:
        # The public release ships no installer. The offline builder generates
        # its ZIP from this verified PAK and the shared patch manifest.
        folder = Path('site/downloads')
        folder.mkdir(exist_ok=True)
        manual = fetch(assets[name])
        docs = ['README.md','RELEASE_NOTES.md','MODDING_POLICY.md','ModelCredits.txt']
        main_zip = f'Kangaroo_{tag}_Public_Beta.zip'
        opt_zip = f'Kangaroo_{tag}_Optional_Compatibility.zip'
        main, opt = fetch(assets[main_zip]), fetch(assets[opt_zip])
        if unpack(main, docs+[name])[name] != manual or bytes.fromhex('e1126f5a') not in manual[-2048:]:
            raise ValueError('Invalid Kangaroo PAK or beta ZIP')
        adapters = [files[k] for k in ('camper','cat')]
        payload = unpack(opt, docs+adapters)
        for n in adapters:
            if sha256(payload[n]).hexdigest() != hashes[n]:
                raise ValueError('Unexpected compatibility PAK: '+n)
            mirrors[n] = payload[n]
        for n, data in [(main_zip, main), (opt_zip, opt), (name, manual)]:
            (folder/n).write_bytes(data)
        return name, setup, version, sha256(manual).hexdigest(), compatibility
    manual, installer = fetch(assets[name]), fetch(assets[setup])
    installed = verify(repo, name, manual, installer, assets)
    for key in (parents if current_uttaf(repo, name) else parent_sources)[repo]:
        n = parent_files[key]
        if repo == next(r for r in parent_sources if key in parent_sources[r]):
            if fetch(assets[n]) != installed[n]:
                raise ValueError(f'Manual patch differs from installer: {n}')
            if n in hashes:
                mirrors[n] = installed[n]
    folder = Path('site/downloads')
    folder.mkdir(exist_ok=True)
    (folder / name).write_bytes(manual)
    (folder / setup).write_bytes(installer)
    # Preserve existing Wagon bundle bookmarks, including the original return variants.
    bundle_name = f'UnderTheSand_Wagon_{tag}_Test.zip'
    if repo == 'utswagon' and bundle_name in assets:
        data = fetch(assets[bundle_name])
        returns = ['ReturnHome/' + files[k] for k in ('stock', 'sierra', 'tweaks')]
        bundle = unpack(data, [name, 'README.txt', 'MODDING_POLICY.md', *returns])
        for n, pak in bundle.items():
            if n.endswith('.pak') and pak != installed[n]:
                raise ValueError(f'Inconsistent Wagon bundle: {n}')
        (folder / bundle_name).write_bytes(data)
    return name, setup, version, sha256(manual).hexdigest(), compatibility
