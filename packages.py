"""Mirror complete, verified player releases. Never rebuild from a source tree."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from urllib.request import urlopen
from zipfile import ZipFile

names = {
    'uttaf': 'BaronsUnderTheTweaksAndFixes',
    'utskangaroo': 'CamperMini',
    'utsroadrituals': 'RoadRituals_Standalone',
    'utssierra': 'SIERRA98',
    'utswagon': 'Wagon',
}
variants = ('Stock', 'Sierra104', 'UTTAFBeta14or15')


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


def verify(repo, tag, name, manual, installer):
    files = ['Install.cmd', 'Install.ps1', 'MODDING_POLICY.md', 'Readme.txt']
    if repo == 'utswagon':
        main = f'UnderTheSand_Wagon_{tag}_23_P.pak'
        patches = [f'ReturnHome/UnderTheSand_Wagon_Return_{v}_27_P.pak' for v in variants]
        bundle = unpack(manual, [main, 'README.txt', 'MODDING_POLICY.md', *patches])
        payload = {n: data for n, data in bundle.items() if n.endswith('.pak')}
    else:
        payload = {name: manual}
    if repo == 'utssierra':
        files.append('beta15.pak')
    installed = unpack(installer, files + list(payload))
    if any(installed[n] != data for n, data in payload.items()):
        raise ValueError(f'{repo} manual and installer PAKs differ')
    for n, data in installed.items():
        if n.endswith('.pak') and bytes.fromhex('e1126f5a') not in data[-2048:]:
            raise ValueError(f'Invalid PAK footer in {n}')


def package(repo, api):
    # Prereleases include the public camper beta and Wagon test builds.
    releases = sorted(api(repo, 'releases'), key=lambda r: r['published_at'] or '', reverse=True)
    release = next(r for r in releases if not r['draft'] and r['published_at'])
    tag = release['tag_name']
    if not re.fullmatch(r'v\d+\.\d+\.\d+(?:-beta\d+(?:\.\d+)?)?', tag):
        raise ValueError(f'Unexpected version for {repo}')
    assets = {a['name']: a for a in release['assets'] if a['state'] == 'uploaded'}
    suffix = r'Test\.zip' if repo == 'utswagon' else r'\d+_P\.pak'
    pattern = rf'UnderTheSand_{names[repo]}_{re.escape(tag)}_{suffix}'
    name, = [n for n in assets if re.fullmatch(pattern, n)]
    setup = f'{repo}_{tag}_Installer.zip'
    manual, installer = fetch(assets[name]), fetch(assets[setup])
    verify(repo, tag, name, manual, installer)
    folder = Path('site/downloads')
    folder.mkdir(exist_ok=True)
    (folder / name).write_bytes(manual)
    (folder / setup).write_bytes(installer)
    version = tag + {'utskangaroo': ' Public Beta', 'utswagon': ' Test'}.get(repo, '')
    build = re.search(r'Update (\d+) \(Windows build (\d+)\)', release['body'] or '')
    compatibility = f'Update {build[1]} · Steam build {build[2]}' if build else ''
    return name, setup, version, sha256(manual).hexdigest(), compatibility
