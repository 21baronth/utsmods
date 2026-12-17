"""Expose the offline Windows build only while its payload matches the catalog."""
from hashlib import sha256
from pathlib import Path
from packages import fetch

TAG = 'installer-v1.0.0'
EXE = 'Baron-Mod-Installer-1.0.0.exe'
DIGEST = '1dbf122cadb66ea5c5841d857a92408141a4c96c25dcb7ed57d172e5f3b80cf8'
PAYLOAD = {
    "UnderTheSand_BaronsUnderTheTweaksAndFixes_v2.0.0-beta15.1_26_P.pak": "7b7ea978063d2ad7d9ff1e1912d1fb34712613cafa5a2d727ec7b23676254e2d",
    "UnderTheSand_SIERRA98_v1.1.1_2_P.pak": "270092d9a0146e8024cd58b1cdd0ed776719cc7cda7398c1fbe665df2d274368",
    "UnderTheSand_Wagon_v0.3.11_23_P.pak": "b370bbc3b48c04269babb1fe183d8861f294778651f9f72c6ab259501d0e4421",
    "UnderTheSand_CamperMini_v0.5.1_27_P.pak": "8bcce79902f327fd2945bcd5a7bb4ae9baef7df1afa9c58e28d13a7460dfba6f",
    "UnderTheSand_RoadRituals_Standalone_v0.9.2_1_P.pak": "73bf60c95aa7b17c64cbe159b33831fe272ca77b8efa6dbafd50762115a2bd24",
    "UnderTheSand_BaronCombined_v36.1_35_P.pak": "54f835fab410074c3ef94a1732c20602977e775be56d788b42dd425c7da35ee8",
    "UnderTheSand_Sierra_v1.1.1_UTTAFbeta15_34_P.pak": "b059f56fe335be61362e02a0c375a6058f286cdcbd3efbdb982f9317ea7f3b86",
    "UnderTheSand_Wagon_Return_Stock_27_P.pak": "1b4af2d5638130e193be72d118873b0a225aebe9403dc4256d2345bbda443a9d",
    "UnderTheSand_Wagon_Return_UTTAFBeta14or15_27_P.pak": "5d41ca2a6db97ecd1a2303db22609c2c9bbb6adc9826fc5907901d87c69854ec",
    "UnderTheSand_Wagon_Return_Sierra104_27_P.pak": "d74a0d079355c3556b4fca00beb1ba93ab8179615938512456ab328b6fa26d00",
    "UnderTheSand_Wagon_Kangaroo_v36.1_35_P.pak": "cc54447454e75e51eab2968df8d48ad60d00939270be4993981112ee70d3b726",
    "UnderTheSand_RoadRituals_Kangaroo_v36.1_36_P.pak": "65152b63389375fc24ca40dab5b434000a8f55279bb80e3acd0884e5688d9f1c"
}


def installer_box(api):
    directory = Path('site/downloads')
    if any(not (directory / name).is_file() or sha256((directory / name).read_bytes()).hexdigest() != digest
           for name, digest in PAYLOAD.items()):
        return '<p>For the current versions, use the individual installers below.</p>'
    release = api('utsmods', 'releases/tags/' + TAG)
    asset, = [a for a in release['assets'] if a['name'] == EXE and a['state'] == 'uploaded']
    if release['draft'] or asset['digest'] != 'sha256:' + DIGEST:
        raise ValueError('Unverified Windows installer')
    data = fetch(asset)
    (directory / EXE).write_bytes(data)
    return f"""<div id="installer" class="installbox">
    <div><h3>Choose your mods in one installer</h3>
    <p>Pick any of the five mods or install them all. The app detects your game folder and adds the required patches. Unchecked mods stay installed.</p></div>
    <div class="get"><a download href="downloads/{EXE}">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/></svg>Download Windows installer</a>
    <span>Offline EXE · v1.0.0 · {len(data)/1000000:.1f} MB · Update 36</span></div>
    <details><summary>How to install &amp; verify the download</summary>
    <p>Close the game and back up your saves. Run the downloaded file, confirm the game folder, choose your mods and click Install. No extraction is needed. The app backs up files it replaces in UnderTheSandREDUX/Content/ModHubBackups.</p>
    <p>Requires .NET Framework 4.8. This executable is unsigned. Check the SHA-256 against the <a href="https://github.com/21baronth/utsmods/releases/tag/{TAG}">release notes and credits ↗</a>.</p>
    <p><code>{DIGEST}</code></p></details></div>"""
