"""Check release metadata first. Stage verified PAKs only when a rebuild is due."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from compatibility import mods
from guides import guides
from packages import api, describe, fetch, mirror_patches, package
from windows import BUILDER, check_companions, current, marker, snapshot, verified_asset

REPO = '21baronth/utsmods'
STAGE = Path('.offline-stage')


def catalog(read=api, verify=False):
    downloads = {}
    for key in mods:
        if verify:
            name, _, version, digest, compatibility = package(key, read)
        else:
            assets, name, _, version, compatibility = describe(key, read)
            digest = assets[name]['digest'].removeprefix('sha256:')
            if not re.fullmatch('[a-f0-9]{64}', digest):
                raise ValueError('Missing release digest for ' + key)
        downloads[key] = dict(file=name, version=version, digest=digest, compatibility=compatibility)
    return snapshot(downloads)


def next_version(bundle, read=api):
    number, latest = current(read)
    if marker(bundle) in (latest['body'] or ''):
        verified_asset(latest)
        return None
    return f'1.0.{number+1}'


def check():
    bundle = catalog()
    version = next_version(bundle)
    print('Verified release metadata:', ', '.join(k+' '+m['version'] for k,m in bundle['mods'].items()))
    print('Build '+version if version else 'Current installer already matches.')
    if os.getenv('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf8') as out:
            print('rebuild=' + ('yes' if version else 'no'), file=out)
            print('builder=' + BUILDER, file=out)


def prepare():
    bundle = catalog(verify=True)
    mirror_patches()
    version = next_version(bundle)
    if not version:
        raise RuntimeError('The installer is already current. Refresh the plan.')
    STAGE.mkdir(exist_ok=True)
    for item in [*bundle['mods'].values(), *bundle['patches'].values(), bundle['shortcuts']]:
        source = Path('site/addons' if item == bundle['shortcuts'] else 'site/downloads') / item['file']
        if sha256(source.read_bytes()).hexdigest() != item['digest']:
            raise ValueError('Invalid payload: '+source.name)
        shutil.copyfile(source, STAGE / source.name)
    (STAGE / 'input.json').write_text(json.dumps(dict(bundle, version=version)), encoding='utf8')
    print('Verified all five installers, main PAKs and seven shared patches for', version)


def notes(bundle, exe, digest):
    entries = []
    for key, item in bundle['mods'].items():
        title = 'Under the Tweaks and Fixes' if key == 'uttaf' else mods[key]
        slug = guides[key][0]
        entries.append(f"- [{title} {item['version']}](https://21baronth.github.io/utsmods/{slug}.html)")
    body = Path('installer-notes.md').read_text(encoding='utf8')
    update, build = bundle['game']
    for token, value in {'EXE':exe, 'VERSIONS':'\n'.join(entries), 'UPDATE':update,
                         'BUILD':build, 'SHA':digest}.items():
        body = body.replace('@'+token+'@', value)
    return body.rstrip() + '\n\n' + marker(bundle) + '\n'


def publish():
    # Reread all five sources to avoid publishing a mixed or superseded snapshot.
    saved = json.loads((STAGE / 'input.json').read_text(encoding='utf8'))
    version = saved.pop('version')
    if marker(saved) != marker(catalog()) or version != next_version(saved):
        raise RuntimeError('The catalog or installer changed during testing. Retry with fresh input.')
    exe = STAGE / f'Baron-Mod-Installer-{version}.exe'
    data = exe.read_bytes()
    if not data.startswith(b'MZ'):
        raise ValueError('Missing tested Windows installer')
    checked = check_companions(saved, STAGE, lambda n: (STAGE / n).read_bytes(), data, version)
    body = notes(saved, exe.name, sha256(data).hexdigest())
    tag = 'installer-v' + version
    # Upload only the validated outputs. The input PAKs and build files stay local.
    subprocess.run(['gh','release','create',tag,str(exe),*[str(STAGE / n) for n in checked],
                    '--repo',REPO,'--latest',
                    '--title',f'Baron’s Mod Installer {version} · Windows',
                    '--notes-file','-'], input=body.encode('utf8'), check=True)
    published = api('utsmods','releases/tags/'+tag)
    if published['draft'] or marker(saved) not in published['body'] or fetch(verified_asset(published)) != data:
        raise RuntimeError('Published installer verification failed')
    assets = {a['name']: a for a in published['assets'] if a['state'] == 'uploaded'}
    for name, content in checked.items():
        if fetch(assets[name]) != content:
            raise RuntimeError('Published asset differs from the tested file: ' + name)
    print('Published and downloaded verified build', version)


if __name__ == '__main__':
    {'check':check, 'prepare':prepare, 'publish':publish}[sys.argv[1]]()
