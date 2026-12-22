"""Manual downloads for the supported Windows release set."""
from hashlib import sha256
from pathlib import Path
from html import escape
import json

MENU = 'UnderTheSand_BaronInstalledMods_40_P.pak'


SHORTCUTS = 'UnderTheSand_BaronSpawnShortcuts_41_P.pak'


def shortcuts():
    data = (Path('site/addons') / SHORTCUTS).read_bytes()
    if bytes.fromhex('e1126f5a') not in data[-2048:]:
        raise ValueError('Invalid Spawn Shortcuts PAK')
    return dict(file=SHORTCUTS, title='Spawn Shortcuts', digest=sha256(data).hexdigest())


def menu_link():
    return f'''<p><a download href="downloads/{MENU}">Mod list &amp; patch warnings PAK ↓</a> · Included in every installer. If a <strong>PATCH WARNING</strong> appears, choose <strong>Exit &amp; Fix Patches</strong> and reopen the game after repair. Windows installers add an offline repair app. For browser and PAK installs, the button opens <a href="./?repair=1#web-install">Hub repair</a>. Choose your game folder and confirm the changes.</p>
    <p><a download href="addons/{SHORTCUTS}">Spawn Shortcuts PAK ↓</a> · Optional. Press Esc during a trip to see spawn keys for your installed mods. <a href="addons/spawn-shortcuts.png">Preview ↗</a></p>'''


parent_files = {'spare': 'UnderTheSand_Kangaroo_UTTAF17_Spare_42_P.pak',
 'combined': 'UnderTheSand_BaronCombined_v36.1_35_P.pak',
 'trucks': 'UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak',
 'stock': 'UnderTheSand_Wagon_Return_Stock_27_P.pak',
 'tweaks': 'UnderTheSand_Wagon_Return_UTTAFBeta14or15_27_P.pak',
 'sierra': 'UnderTheSand_Wagon_Return_Sierra104_27_P.pak',
 'camper': 'UnderTheSand_Wagon_Kangaroo_v36.1_35_P.pak',
 'cat': 'UnderTheSand_RoadRituals_Kangaroo_v36.1_36_P.pak'}

files = {k:v for k,v in parent_files.items() if k!='combined'}
files.update(camper='UnderTheSand_Kangaroo081_Wagon_43_P.pak',
             cat='UnderTheSand_Kangaroo081_RoadRituals_43_P.pak')

parent_sources = {'uttaf': ['spare', 'trucks', 'tweaks', 'combined'],
 'utssierra': ['trucks', 'sierra', 'combined'],
 'utswagon': ['stock', 'sierra', 'tweaks', 'camper', 'combined'],
 'utskangaroo': ['spare', 'camper', 'cat', 'combined'],
 'utsroadrituals': ['cat', 'combined']}

parents = {k:[key for key in keys if key!='combined'] for k,keys in parent_sources.items()}

mods = {'uttaf': 'UTTAF',
 'utsroadrituals': 'Road Rituals',
 'utskangaroo': 'Kangaroo',
 'utssierra': 'Sierra',
 'utswagon': 'Wagon'}

titles = {'spare': 'Kangaroo + UTTAF spare wheel',
 'trucks': 'Sierra + UTTAF',
 'stock': 'Wagon return · Stock',
 'sierra': 'Wagon return · Sierra',
 'tweaks': 'Wagon return · UTTAF',
 'camper': 'Wagon + Kangaroo',
 'cat': 'Kangaroo + Road Rituals',
 'combined': 'All five · Combined'}

descriptions = {'spare': 'Use whenever Kangaroo and UTTAF 2.17.1 are installed together, including all five mods.',
 'trucks': 'Use with Sierra and UTTAF to keep both pickups compatible with vehicle changes.',
 'stock': 'Use with Wagon when Sierra, Kangaroo and UTTAF are absent.',
 'sierra': 'Use with Wagon and Sierra without UTTAF or Kangaroo. The Sierra104 file also fits Sierra 1.1.1.',
 'tweaks': 'Use with Wagon and UTTAF, unless Kangaroo is installed.',
 'camper': 'With Wagon and Kangaroo, this replaces the other Wagon return patches. It preserves cassette size and camper cargo.',
 'cat': 'Use with Kangaroo and Road Rituals for cat interactions and preparation buffs.'}

warnings = {'uttaf': 'With Kangaroo, add the spare wheel patch. With Sierra, add the pickup patch. For Wagon with Kangaroo use their joint adapter instead of Wagon return.',
 'utssierra': 'With UTTAF, add the pickup patch. With Wagon, check the patch finder for the correct return file.',
 'utswagon': 'With Kangaroo, use only Wagon + Kangaroo for return trips. Otherwise choose one Wagon return PAK.',
 'utskangaroo': 'Add the matching patch for each mod you use below. Remove older Kangaroo adapters, BaronCombined and separate Wagon return patches.',
 'utsroadrituals': 'With Kangaroo, add the cat patch even when all five mods are installed.'}

parent_hashes = {'UnderTheSand_Kangaroo_UTTAF17_Spare_42_P.pak': '8cb034debd82a03b8084cfdf8fc7e244345f4301973083c03dfe38f0df1a513a',
 'UnderTheSand_BaronCombined_v36.1_35_P.pak': '54f835fab410074c3ef94a1732c20602977e775be56d788b42dd425c7da35ee8',
 'UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak': 'b059f56fe335be61362e02a0c375a6058f286cdcbd3efbdb982f9317ea7f3b86',
 'UnderTheSand_Wagon_Return_Stock_27_P.pak': '1b4af2d5638130e193be72d118873b0a225aebe9403dc4256d2345bbda443a9d',
 'UnderTheSand_Wagon_Return_UTTAFBeta14or15_27_P.pak': '5d41ca2a6db97ecd1a2303db22609c2c9bbb6adc9826fc5907901d87c69854ec',
 'UnderTheSand_Wagon_Return_Sierra104_27_P.pak': 'd74a0d079355c3556b4fca00beb1ba93ab8179615938512456ab328b6fa26d00',
 'UnderTheSand_Wagon_Kangaroo_v36.1_35_P.pak': 'cc54447454e75e51eab2968df8d48ad60d00939270be4993981112ee70d3b726',
 'UnderTheSand_RoadRituals_Kangaroo_v36.1_36_P.pak': '65152b63389375fc24ca40dab5b434000a8f55279bb80e3acd0884e5688d9f1c'}

hashes = {n:parent_hashes[n] for n in files.values() if n in parent_hashes}
hashes[files['camper']] = '1f6945bbb395f0b0ffa05e73a1b5fb141c3bfb530b23c2b181b113f979b3dd87'
hashes[files['cat']] = '3fc8aeed4dd7043263bed4edb14dce4b8f4d643bd6e75d1a9e7b398914f0d355'

def links(keys):
    return ''.join(
        f'<div class="patchrow" data-patch="{key}">'
        f'<a download href="downloads/{files[key]}">{escape(titles[key])} PAK ↓</a>'
        f'<span>{escape(descriptions[key])}</span></div>'
        for key in keys
    )


def panel(repo):
    return f'''<div id="patches" class="patchbox">
    <h2>Compatibility patches</h2>
    <p><b>Manual installation warning</b> · {escape(warnings[repo])}</p>
    <p>The current installer handles these files in any order. <a href="./#patch-finder">Find patches for your setup →</a></p>
    {menu_link()}
    {links(parents[repo])}
    </div>'''


def browser_installer(downloads, menu_digest):
    """Embed the digests checked for this build, including shared patches."""
    if set(downloads) != set(mods):
        raise ValueError('Incomplete browser installer catalog')
    catalog = {
        'shortcuts': shortcuts(),
        'menu': dict(file=MENU, digest=menu_digest, title='In-game mod list and patch warnings'),
        'mods': {k: dict(downloads[k], title=name) for k, name in mods.items()},
        'patches': {k: dict(file=name, digest=hashes[name], title=titles[k]) for k, name in files.items()}
    }
    data = json.dumps(catalog).replace('<', r'\u003c')
    return f'''<section id="web-install" aria-labelledby="install-title">
    <div class="install-start">
      <div><h3 id="install-title">Install from your browser</h3>
      <p id="pick-hint">Select your <strong>UNDER the SAND</strong> folder, choose mods and review patches. Your files stay on this device.</p></div>
      <button id="choose-folder" type="button" disabled aria-describedby="pick-hint">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 6V4h7l2 3h11v13H2zM2 10h20"/></svg>Choose game folder</button>
    </div>
    <noscript>Enable JavaScript or use a Windows installer below.</noscript>
    <div id="selection" hidden>
      <div class="folder-bar"><strong id="folder-label"></strong><button type="button" id="forget-folder">Disconnect</button></div>
      <fieldset><legend>Choose mods to install or update</legend>
        <p>We recommend <strong>Under the Tweaks and Fixes (UTTAF)</strong> as a base for game fixes and improvements. The other four mods also work without it.</p>
        <div id="mod-choices"></div>
        <label class="optional-guide"><input type="checkbox" value="shortcuts" id="spawn-shortcuts">
          <strong>Spawn Shortcuts</strong><span class="optional-label">Optional</span><em id="shortcuts-status"></em>
          <span class="guide-detail">Press Esc to see spawn keys during a trip. Replaces the pause menu.</span>
        </label>
        <p>Unchecked mods stay installed. Gameplay mods include the main menu list and matching patches. Browser installs use Hub repair.</p>
        <div class="all-controls"><button type="button" id="all-mods">Select all 5</button>
          <button type="button" id="clear-mods">Clear selection</button></div>
      </fieldset>
      <div id="review" aria-live="polite"></div>
      <div id="commit" hidden>
        <label><input type="checkbox" id="closed"> I closed the game and backed up my saves.</label>
        <button type="button" id="install-selected" disabled>Install selected mods</button>
      </div>
    </div>
    <p id="install-status" role="status"></p>
    <details><summary>Folder access, backups and recovery</summary>
      <p>For Steam Update 36 on Windows. Use a desktop browser with folder write access, such as Chrome or Edge. If the browser blocks the game folder, use the Windows installer below.</p>
      <p>Choose the game folder or its <code>UnderTheSandREDUX/Content</code> folder. The installer checks the original PAK and recognized mods in <code>Content/Paks</code>. Review the file list before allowing writes. Keep the tab open and avoid other installers until it finishes.</p>
      <p>Back up <code>%LOCALAPPDATA%/UnderTheSandREDUX/Saved/SaveGames</code> separately. To undo an install with the game closed, remove the files listed as added or replaced and copy the previous PAKs from the indicated <code>Content/ModHubBackups</code> folder back into <code>Content/Paks</code>.</p>
    </details>
    <script id="mod-catalog" type="application/json">{data}</script>
    <script type="module" src="installer.js"></script>
    </section>'''


def finder():
    choices = ''.join(f'<label><input type="checkbox" value="{key}"> {name}</label>'
                      for key, name in mods.items())
    return f'''<div id="patch-finder" class="patchbox">
    <h3>Manual PAKs</h3>
    {menu_link()}
    <p>With the game closed, copy manual PAKs into <code>UnderTheSandREDUX/Content/Paks</code>. Keep one copy of each file. Other mods replacing the same menu can conflict.</p>
    <details><summary>Find compatibility patches</summary>
    <p>Choose every mod you use from the current releases. Copy only the listed patches alongside the main PAKs.
    After changing mods, remove patches no longer listed or use <a href="./?repair=1#web-install">Hub repair</a>. Remove the menu PAK with the last mod.</p>
    <fieldset><legend>Installed mods</legend>{choices}</fieldset>
    <output aria-live="polite"></output>
    <noscript>Use the compatibility list on each mod page if JavaScript is disabled.</noscript>
    <div id="matches" hidden>{links(files)}</div>
    </details></div><script type="module" src="patches.js"></script>'''
