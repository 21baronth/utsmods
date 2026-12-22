"""Standalone Kangaroo beta, separate from the older installer release."""
from hashlib import sha256
from pathlib import Path
from packages import fetch
from compatibility import files

PAK = 'UnderTheSand_CamperMini_v0.8.0_27_P.pak'
ZIP = 'Kangaroo_v0.8.0_Public_Beta.zip'
PATCHES = 'Kangaroo_v0.8.0_Optional_Compatibility.zip'


def beta(api):
    release = api('utskangaroo', 'releases/tags/v0.8.0')
    assets = {a['name']: a for a in release['assets'] if a['state']=='uploaded'}
    folder = Path('site/downloads')
    folder.mkdir(exist_ok=True)
    for name in (PAK, ZIP, PATCHES):
        data = fetch(assets[name])
        if name == PAK:
            digest = sha256(data).hexdigest()
        (folder/name).write_bytes(data)
    return PAK, ZIP, 'v0.8.0 Public Beta', digest, 'Update 36 · Steam build 27473603'


beta_panel = f"""<div id="patches" class="patchbox">
<h2>Optional patches for v0.8.0</h2>
<p>Playing with just Kangaroo? Skip this step. For Wagon 1.0.0 or Road Rituals 1.0.1, extract only the matching PAK from the ZIP. Use both if you run both mods.</p>
<div class="actions"><a download href="downloads/{PATCHES}">Compatibility ZIP</a>
<a download href="downloads/{files['spare']}">UTTAF 2.17.1 spare wheel PAK</a></div>
<p>The Wagon adapter replaces the old Wagon Return beta 14/15 patch. Move that patch outside Paks. Keep the separate spare wheel PAK if you use UTTAF 2.17.1.</p>
<p>The Hub installers and patch finder target Kangaroo v0.5.1. Follow the manual steps here for v0.8.0.</p></div>"""
