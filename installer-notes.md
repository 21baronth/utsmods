**Kangaroo v0.8.2** fixes the step that blocked entry when camp was set up. Select Kangaroo to upgrade. The same v0.8.1 adapters still work. With Wagon, the installer selects the Kangaroo adapter in place of a separate return patch. With Road Rituals it adds the cat adapter. Both work together with the UTTAF spare wheel patch. Older Combined and Kangaroo adapters are backed up during upgrades.

Choose any of the five mods and the optional **Spawn Shortcuts** guide in one offline Windows app. The installer detects your Steam game folder, displays existing mods and selects the required compatibility PAKs. It installs or updates only the mods you check and backs up replaced files under `UnderTheSandREDUX/Content/ModHubBackups`.

**Spawn Shortcuts** starts unchecked. Select it by itself or alongside your mods. **Select all 5** leaves this option alone. Press Esc during a trip to see the keys for your installed mods. Installing only the guide leaves gameplay mods and patches untouched. Unchecking it preserves an existing copy. To uninstall, close the game and remove `UnderTheSand_BaronSpawnShortcuts_41_P.pak` from `UnderTheSandREDUX/Content/Paks`. Other pause menu replacements may conflict.

The in-game main menu lists the supported mods it detects, with versions for matching filenames. An amber **PATCH WARNING** names missing or conflicting compatibility patches. The check covers the five supported mods and seven patches, including the Kangaroo adapters and Wagon return variants. It also flags common duplicate downloads. Choose **Exit & Fix Patches** when the warning appears. The Windows installers place a versioned `BaronPatchRepair` app in `UnderTheSandREDUX/Content`. It runs only on request, waits for the game to close, backs up conflicts and restores required patches offline. Reopen the game after confirmation. Play stays available.

Without the matching app, the button opens [Hub repair](https://21baronth.github.io/utsmods/?repair=1#web-install). Wait for the game to close, choose your folder in desktop Chrome or Edge, review changes and allow writes. Patch repair leaves mods and saves alone. If Windows blocks the app or a mod build differs, close the game and use the current Windows installer.

Already installed the mods? Close the game and run Repair.cmd from any new ZIP. For a manual update, replace the [menu PAK](https://21baronth.github.io/utsmods/downloads/UnderTheSand_BaronInstalledMods_40_P.pak) in `UnderTheSandREDUX/Content/Paks`. Keep the mod filenames unchanged. Remove the menu PAK with the last supported mod.

## Getting started

1. Close the game and back up `%LOCALAPPDATA%/UnderTheSandREDUX/Saved/SaveGames`.
2. Download **@EXE@**. This standalone executable is unsigned. Verify the SHA-256 below.
3. Check the game folder, select your mods and click Install. No extraction or internet connection is needed.
4. Open Help & credits for rollback instructions, attribution and policy details. The installer leaves unchecked mods installed. Avoid replacing newer releases with an older installer.

Requires Windows with .NET Framework 4.8 and a purchased copy of UNDER the SAND, Steam Update @UPDATE@ (build @BUILD@). This is an unofficial community project. Read [IndieMax’s Modding Policy](https://steamcommunity.com/sharedfiles/filedetails/?id=3857664895) and the [policy notice](https://github.com/21baronth/utsmods/blob/main/MODDING_POLICY.md).

## Included versions

@VERSIONS@

The compiled warning logic passed all 4,096 combinations of mods and compatibility patches. All 32 patch repair combinations and all 63 nonempty selections passed file and patch checks in isolated folders. The installer also blocked the empty selection and passed repeat installation and backup checks.

## Credits

[Chevy Silverado 1500 1998 Offroader](https://sketchfab.com/3d-models/chevy-silverado-1500-1998-offroader-a860d3dda964454f8fc3c692bfd8cf08) by [David_Holiday](https://sketchfab.com/David_Holiday) • [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Baron adapted the model for Sierra, adjusting bodywork, separating moving parts and fitting it to the game’s vehicle system. No endorsement is implied.

[Stylized Cartoon Wagon Car 80s](https://www.cgtrader.com/3d-models/car/car/stylized-cartoon-vagon-car-80s) and [Stylized Small Camper Trailer Classic](https://www.cgtrader.com/3d-models/vehicle/other/stylized-small-camper-trailer-classic) by [slvpnk](https://www.cgtrader.com/designers/slvpnk) on CGTrader, adapted by Baron for Wagon and Kangaroo.

Mod design by Baron. Installer developed with OpenAI Codex (GPT-6). [Report a problem](https://21baronth.github.io/utsmods/report.html).

SHA-256 for the Windows executable

`@SHA@`
