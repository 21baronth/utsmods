"""Match one published offline EXE to the complete, verified catalog."""
from hashlib import sha256
import json
from pathlib import Path
import re
from compatibility import MENU, mods, files, hashes, shortcuts
from packages import fetch, verify, unpack

BUILDER = 'f10649acf314a83bc87aff05327344cf7119813f'


def snapshot(downloads):
    if set(downloads) != set(mods):
        raise ValueError('Missing mod releases')
    targets = {d['compatibility'] for d in downloads.values()}
    game = re.fullmatch(r'Update (\d+) · Steam build (\d+)', next(iter(targets)))
    if len(targets) != 1 or not game:
        raise ValueError('All five releases must target the same Steam build')
    return {
        'builder': BUILDER,
        'shortcuts': shortcuts(),
        'game': list(game.groups()),
        'mods': {k: downloads[k] for k in mods},
        'patches': {k: {'file': n, 'digest': hashes[n]} for k, n in files.items()},
    }


def marker(bundle):
    # Include the row order, release tags, private builder revision and all PAK hashes.
    key = json.dumps([list(bundle['mods']), bundle], sort_keys=True).encode()
    return '<!-- offline-bundle-sha256 ' + sha256(key).hexdigest() + ' -->'


def current(api):
    found = {}
    for release in api('utsmods', 'releases?per_page=100'):
        match = re.fullmatch(r'installer-v1\.0\.(\d+)', release['tag_name'])
        if match and not release['draft'] and not release['prerelease']:
            found[int(match[1])] = release
    if not found:
        raise ValueError('Cannot determine the current installer version')
    return max(found), found[max(found)]


def verified_asset(release):
    version = release['tag_name'].removeprefix('installer-v')
    expected = f'Baron-Mod-Installer-{version}.exe'
    asset, = [a for a in release['assets'] if a['name'] == expected and a['state'] == 'uploaded']
    digest = asset['digest'].removeprefix('sha256:')
    if not re.fullmatch('[0-9a-f]{64}', digest) or f'`{digest}`' not in release['body']:
        raise ValueError('Offline installer checksum differs from the release notes')
    return asset


def companions(bundle):
    return [MENU, *(f"{k}_{item['version'].split()[0]}_Installer.zip"
                    for k, item in bundle['mods'].items())]


def check_companions(bundle, folder, read, installer=None, version=None):
    names = companions(bundle)
    menu = read(MENU)
    if bytes.fromhex('e1126f5a') not in menu[-2048:]:
        raise ValueError('Invalid mod list PAK')
    checked = {MENU: menu}
    helper = None
    if installer is not None:
        app = f'BaronPatchRepair-{version}.exe'
        guide = bundle['shortcuts']
        payload = unpack(installer, [app, MENU, guide['file'], *hashes, *(item['file'] for item in bundle['mods'].values())])
        if sha256(payload[guide['file']]).hexdigest() != guide['digest']:
            raise ValueError('Windows installer and Hub shortcut guides differ')
        if payload[MENU] != menu or any(sha256(payload[n]).hexdigest() != digest for n, digest in hashes.items()):
            raise ValueError('Windows installer and Hub patches differ')
        helper = (app, payload[app])
    for (key, item), name in zip(bundle['mods'].items(), names[1:], strict=True):
        package = read(name)
        main = (folder / item['file']).read_bytes()
        if sha256(main).hexdigest() != item['digest']:
            raise ValueError('Main PAK changed for ' + key)
        installed = verify(key, item['file'], main, package, None, menu)
        if installer is not None and payload[item['file']] != main:
            raise ValueError('Different Windows installer PAK for ' + key)
        apps = [(n, data) for n, data in installed.items() if n.endswith('.exe')]
        if len(apps) != 1 or (helper is not None and apps[0] != helper):
            raise ValueError('Missing or mismatched repair app for ' + key)
        helper = apps[0]
        checked[name] = package
    return checked


def installer_box(api, downloads):
    bundle = snapshot(downloads)
    from release_dates import dates
    rows = api('utsmods', 'releases?per_page=100')
    _, release = current(lambda *_: rows)
    history = dates([r for r in rows if not r['prerelease'] and r['tag_name'].startswith('installer-v')], release['tag_name'])
    if marker(bundle) not in release['body']:
        raise ValueError('Offline installer rebuild required. Keeping the previous deployment.')
    asset = verified_asset(release)
    tag = release['tag_name']
    version = tag.removeprefix('installer-v')
    exe, digest = asset['name'], asset['digest'].removeprefix('sha256:')
    update = bundle['game'][0]
    data = fetch(asset)
    folder = Path('site/downloads')
    assets = {a['name']: a for a in release['assets'] if a['state'] == 'uploaded'}
    checked = check_companions(bundle, folder, lambda n: fetch(assets[n]), data, version)
    for name, content in checked.items():
        (folder / name).write_bytes(content)
    (folder / exe).write_bytes(data)
    return f"""<div id="installer" class="installbox">
    <div><h3>Offline installer</h3>{history}
    <p>Choose any of the five mods or add the optional Spawn Shortcuts guide. The installer finds your game folder. Gameplay mods include the mod list, required patches and offline repair app. Unchecked mods stay installed.</p></div>
    <div class="get"><a download href="downloads/{exe}">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/></svg>Download Windows installer</a>
    <span>Offline EXE · v{version} · {len(data)/1000000:.1f} MB · Update {update}</span></div>
    <details><summary>How to install &amp; verify the download</summary>
    <p>Close the game and back up your saves. Run the downloaded file, confirm the game folder, choose your mods and click Install. No extraction is needed. If a patch warning appears, choose Exit &amp; Fix Patches in the main menu. The local repair app waits for the game to close. Reopen the game after it finishes. The app backs up files it replaces in UnderTheSandREDUX/Content/ModHubBackups.</p>
    <p>Requires .NET Framework 4.8. This executable is unsigned. Check the SHA-256 against the <a href="https://github.com/21baronth/utsmods/releases/tag/{tag}">release notes and credits ↗</a>.</p>
    <p><code>{digest}</code></p></details></div>"""
