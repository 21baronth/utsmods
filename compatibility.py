"""Manual downloads for the supported Windows release set."""
from html import escape
import json

files = {'combined': 'UnderTheSand_BaronCombined_v36.1_35_P.pak',
 'trucks': 'UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak',
 'stock': 'UnderTheSand_Wagon_Return_Stock_27_P.pak',
 'tweaks': 'UnderTheSand_Wagon_Return_UTTAFBeta14or15_27_P.pak',
 'sierra': 'UnderTheSand_Wagon_Return_Sierra104_27_P.pak',
 'camper': 'UnderTheSand_Wagon_Kangaroo_v36.1_35_P.pak',
 'cat': 'UnderTheSand_RoadRituals_Kangaroo_v36.1_36_P.pak'}

parents = {'uttaf': ['trucks', 'tweaks', 'combined'],
 'utssierra': ['trucks', 'sierra', 'combined'],
 'utswagon': ['stock', 'sierra', 'tweaks', 'camper', 'combined'],
 'utskangaroo': ['camper', 'cat', 'combined'],
 'utsroadrituals': ['cat', 'combined']}

mods = {'uttaf': 'UTTAF',
 'utssierra': 'SIERRA',
 'utswagon': 'Wagon',
 'utskangaroo': 'Kangaroo',
 'utsroadrituals': 'Road Rituals'}

titles = {'trucks': 'SIERRA + UTTAF',
 'stock': 'Wagon return · Stock',
 'sierra': 'Wagon return · SIERRA',
 'tweaks': 'Wagon return · UTTAF',
 'camper': 'Wagon + Kangaroo',
 'cat': 'Kangaroo + Road Rituals',
 'combined': 'All five · Combined'}

descriptions = {'trucks': 'Use with SIERRA and UTTAF to keep both pickups compatible with vehicle changes.',
 'stock': 'Use with Wagon when neither SIERRA nor UTTAF is installed.',
 'sierra': 'Use with Wagon and SIERRA without UTTAF. The Sierra104 file also fits SIERRA 1.1.1.',
 'tweaks': 'Use with Wagon and UTTAF, even with SIERRA installed.',
 'camper': 'Keeps the correct car and camper together on return. Skip this file if using all five mods.',
 'cat': 'Preserves cat interactions and preparation buffs. Skip this file if using all five mods.',
 'combined': 'Only for all five current mods. Keep SIERRA + UTTAF and Wagon return · UTTAF. Remove both '
             'separate Kangaroo patches.'}

warnings = {'uttaf': 'With SIERRA or Wagon, add the matching patch for each. With all five, also add Combined.',
 'utssierra': 'With UTTAF, add the pickup patch. With Wagon, choose exactly one return file on its page.',
 'utswagon': 'Wagon requires exactly one return PAK. Use the one that matches your setup. Add the camper '
             'or combined patch when needed.',
 'utskangaroo': 'With Wagon or Road Rituals, add the matching patch for each. With all five, use Combined '
                'in place of both camper patches.',
 'utsroadrituals': 'With Kangaroo, patch the cat interactions. With all five, use Combined in place of '
                   'both camper patches.'}

hashes = {'UnderTheSand_BaronCombined_v36.1_35_P.pak': '54f835fab410074c3ef94a1732c20602977e775be56d788b42dd425c7da35ee8',
 'UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak': 'b059f56fe335be61362e02a0c375a6058f286cdcbd3efbdb982f9317ea7f3b86',
 'UnderTheSand_Wagon_Return_Stock_27_P.pak': '1b4af2d5638130e193be72d118873b0a225aebe9403dc4256d2345bbda443a9d',
 'UnderTheSand_Wagon_Return_UTTAFBeta14or15_27_P.pak': '5d41ca2a6db97ecd1a2303db22609c2c9bbb6adc9826fc5907901d87c69854ec',
 'UnderTheSand_Wagon_Return_Sierra104_27_P.pak': 'd74a0d079355c3556b4fca00beb1ba93ab8179615938512456ab328b6fa26d00',
 'UnderTheSand_Wagon_Kangaroo_v36.1_35_P.pak': 'cc54447454e75e51eab2968df8d48ad60d00939270be4993981112ee70d3b726',
 'UnderTheSand_RoadRituals_Kangaroo_v36.1_36_P.pak': '65152b63389375fc24ca40dab5b434000a8f55279bb80e3acd0884e5688d9f1c'}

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
    <p>Installer 1.1.0 handles these files in any order. Run Repair.cmd after adding or removing mods by hand. <a href="./#patch-finder">Find patches for your setup →</a></p>
    {links(parents[repo])}
    </div>'''


def browser_installer(downloads):
    """Embed the digests checked for this build, including shared patches."""
    if set(downloads) != set(mods):
        raise ValueError('Incomplete browser installer catalog')
    catalog = {
        'mods': {k: dict(downloads[k], title=name) for k, name in mods.items()},
        'patches': {k: dict(file=name, digest=hashes[name], title=titles[k]) for k, name in files.items()}
    }
    data = json.dumps(catalog).replace('<', r'\u003c')
    return f'''<section id="web-install" aria-labelledby="install-title">
    <div class="install-start">
      <div><h3 id="install-title">Install from your browser</h3>
      <p id="pick-hint">Choose your <strong>UNDER the SAND</strong> folder. Select mods, review the matching patches and install them directly. Your files stay on this device.</p></div>
      <button id="choose-folder" type="button" disabled aria-describedby="pick-hint">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 6V4h7l2 3h11v13H2zM2 10h20"/></svg>Choose game folder</button>
    </div>
    <noscript>Enable JavaScript or use a Windows installer below.</noscript>
    <div id="selection" hidden>
      <div class="folder-bar"><strong id="folder-label"></strong><button type="button" id="forget-folder">Disconnect</button></div>
      <fieldset><legend>Choose mods to install or update</legend>
        <p>We recommend <strong>Under the Tweaks and Fixes (UTTAF)</strong> as a base for game fixes and improvements. The other four mods also work without it.</p>
        <div id="mod-choices"></div>
        <p>Unchecked mods stay installed. Patches include those mods too.</p>
        <div class="all-controls"><button type="button" id="all-mods">Select all</button>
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
    <h3>Manual PAKs and compatibility patches</h3>
    <p>Both the browser and Windows installers handle patches automatically. If you copy PAKs by hand, missing or conflicting patches can affect pickups, returning home and cat interactions.</p>
    <details><summary>Find my patches for a manual install</summary>
    <p>Choose every mod you use from the current releases below. Copy only the listed patches alongside the main PAKs.
    After changing mods, remove any patches no longer listed or run Repair.cmd from any current installer.</p>
    <fieldset><legend>Installed mods</legend>{choices}</fieldset>
    <output aria-live="polite"></output>
    <noscript>Use the compatibility list on each mod page if JavaScript is disabled.</noscript>
    <div id="matches" hidden>{links(files)}</div>
    </details></div><script type="module" src="patches.js"></script>'''
