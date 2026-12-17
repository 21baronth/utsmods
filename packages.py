from hashlib import sha256
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from urllib.request import urlopen
import re

# Match only the mod's own payload. Keep vehicle overrides and other mods intact.
names = {
    'uttaf': 'BaronsUnderTheTweaksAndFixes',
    'utskangaroo': 'CamperMini',
    'utsroadrituals': 'RoadRituals_Standalone',
    'utssierra': 'SIERRA98',
}
def fetch(url):
    with urlopen(url,timeout=90) as stream:
        return stream.read()

def package(repo,api):
    prefix=names[repo]
    pattern=rf'UnderTheSand_{prefix}_v([0-9][0-9A-Za-z.-]*)_\d+_P\.pak'
    original=None
    if repo=='uttaf':
        candidates=[f for f in api(repo,'contents/releases') if re.fullmatch(r'UTTAF_[\d.]+_Beta\d+\.zip',f['name'],re.I)]
        file=max(candidates,key=lambda f:tuple(map(int,re.findall(r'\d+',f['name']))))
        data=fetch(file['download_url'])
    else:
        releases=sorted(api(repo,'releases'),key=lambda r:r['published_at'] or '',reverse=True)
        asset=next(a for r in releases if not r['draft'] for a in r['assets']
                   if a['state']=='uploaded' and (re.fullmatch(pattern,a['name']) if repo!='utssierra'
                   else re.fullmatch(r'SIERRA_v[\d.]+_Windows.zip',a['name'])))
        data=fetch(asset['browser_download_url'])
        if asset.get('digest') and 'sha256:'+sha256(data).hexdigest()!=asset['digest']:
            raise ValueError('Release digest mismatch')
    if repo in ('uttaf','utssierra'):
        with ZipFile(BytesIO(data)) as archive:
            if repo=='utssierra':
                assert {'Install.cmd','Install.ps1','beta15.pak'} <= set(archive.namelist())
                original=data
            name,=[n for n in archive.namelist() if re.fullmatch(pattern,Path(n).name)]
            data=archive.read(name)
            name=Path(name).name
    else:
        name=asset['name']
    if bytes.fromhex('e1126f5a') not in data[-2048:]:
        raise ValueError(f'Invalid Unreal PAK for {repo}')
    version=re.fullmatch(pattern,name)[1]
    digest=sha256(data).hexdigest()
    folder=Path('site/downloads')
    folder.mkdir(exist_ok=True)
    (folder/name).write_bytes(data)
    target=folder/f'{repo}_v{version}_Installer.zip'
    if original:
        target.write_bytes(original)
    else:
        old={'utskangaroo':'CamperMini(?:_CollisionProfile)?','utsroadrituals':'(?:RoadRituals(?:_Standalone)?|Energized)'}.get(repo,prefix)
        retired=rf'^UnderTheSand_{old}_v[0-9][0-9a-z.-]*_\d+_P( \(\d+\))?\.pak$'
        note={'uttaf':'If using SIERRA, run its installer again to update the compatibility patch.',
              'utskangaroo':'Check for older CamperMini collision patches before playing.',
              'utsroadrituals':'Check for older Energized files before playing.'}[repo]
        script=Path('Install.ps1').read_text().replace('@PAK@',name).replace('@HASH@',digest).replace('@OLD@',retired).replace('@NOTE@',note)
        cmd='@echo off\r\npowershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Install.ps1" %*\r\nset "result=%errorlevel%"\r\nif "%~1"=="" pause\r\nexit /b %result%\r\n'
        with ZipFile(target,'w',ZIP_DEFLATED) as archive:
            archive.writestr(name,data)
            archive.writestr('Install.cmd',cmd)
            archive.writestr('Install.ps1',script)
            archive.writestr('Readme.txt',f'Close the game and back up saves. Extract all files and run Install.cmd. Select your UNDER the SAND folder. Previous recognized versions go to UnderTheSandREDUX/Content/ModHubBackups. {note}\nManual install: copy only {name} to UnderTheSandREDUX/Content/Paks.\nSHA-256 {digest}\nInstaller built with OpenAI Codex (GPT-6).')
    print(repo,name,digest)
    return name,target.name,'v'+version+(' Public Beta' if repo=='utskangaroo' and r_is_beta(releases,asset) else ''),digest

def r_is_beta(releases,asset):
    return next(r['prerelease'] for r in releases if asset in r['assets'])
