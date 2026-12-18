# Baron’s Mod Hub

> Unofficial community project by 21baronth. Read [IndieMax’s Modding Policy](https://steamcommunity.com/sharedfiles/filedetails/?id=3857664895) and the [project guidelines](MODDING_POLICY.md) before use or distribution.

[Open the catalog](https://21baronth.github.io/utsmods/)

## Install from the browser

1. Close UNDER the SAND and back up `%LOCALAPPDATA%\UnderTheSandREDUX\Saved\SaveGames` separately.
2. Open [Install from your browser](https://21baronth.github.io/utsmods/#web-install) in desktop Chrome or Edge on Windows. Choose the Steam `UNDER the SAND` directory or its `UnderTheSandREDUX/Content` folder. If your browser blocks folder access, use the Windows installer below.
3. Select the mods to install or update. The Hub counts current installed mods when choosing patches, even when unchecked. If it finds an older or modified build, review the warning before replacing it.
4. Check the proposed files, confirm the game is closed and click **Install selected mods**. Allow write access when prompted. Leave the tab open until verification finishes. Avoid running another installer at the same time.

The Hub checks recognized top-level PAKs locally and verifies downloads and writes with SHA-256. It leaves unrelated files alone. For each install, `UnderTheSandREDUX/Content/ModHubBackups/Web-…` contains `Changes.txt` and any PAKs replaced or retired. To undo the most recent install, close the game, remove the installed files listed in that receipt from `Content/Paks` and copy the backed-up PAKs into `Content/Paks`.

## In-game mod list

The browser installer, offline EXE and all five individual installers include the main menu list. It detects the supported mods when the game opens and shows versions for recognized filenames. An amber **PATCH WARNING** appears above the list when a required patch is missing or another patch conflicts with the installed mods. Close the game, extract a current individual mod ZIP, run Repair.cmd and relaunch. The menu never modifies files or blocks Play.

The check covers the seven supported compatibility patches. It also recognizes the retired Sierra + UTTAF v1.1.0 filename and common browser duplicates. It cannot detect arbitrary third-party conflicts or verify file contents. The installers check file hashes.

For an existing install, close the game and run Repair.cmd from a current ZIP. To update manually, put one [menu PAK](https://21baronth.github.io/utsmods/downloads/UnderTheSand_BaronInstalledMods_40_P.pak) in UnderTheSandREDUX/Content/Paks. Keep the original filenames. Remove the menu PAK when you remove the last mod. Other mods that override the same menu can conflict.

## Windows installer

[Download the current offline installer](https://21baronth.github.io/utsmods/#installer) · [Release notes, checksum and credits](https://github.com/21baronth/utsmods/releases/latest)

One offline Windows app includes the five mods and their compatibility PAKs. Close the game and back up saves. Run the executable, confirm the game folder, choose the mods to install or update, then click Install. Unchecked mods stay installed. Requires .NET Framework 4.8. The application is unsigned.

Download a fresh copy for new releases. An EXE you already have works offline and keeps the versions it shipped with.

## Catalog maintenance

Use Python 3.10+ with python -m pip install -r requirements.txt, then python build.py and python -m http.server --directory site. Set GH_TOKEN when running frequent builds to avoid anonymous API limits.

The [Refresh catalog workflow](https://github.com/21baronth/utsmods/actions/workflows/pages.yml) checks the five mod repositories every 15 minutes, on pushes to main and on manual runs. It includes published prereleases. Drafts are ignored. It refreshes the entire site at minute 23 each hour, on pushes, on manual runs and after each new installer.

Publish each complete mod release with its main PAK, matching installer ZIP, parent patches and Steam build in the release notes. When the versions or PAK checksums change, the workflow verifies all five packages, rebuilds on Windows and tests all 32 selections. It checks for newer releases again before publishing a versioned EXE, the shared menu PAK and all five individual ZIPs with matching files. The Hub verifies the download before deployment. A failed build leaves the previous site online. Fix the release and rerun the workflow or let the next check pick it up.

Each mod has a direct main PAK, a Windows installer and direct compatibility PAKs. [Select the installed mods](https://21baronth.github.io/utsmods/#patch-finder) before a manual install. Never copy every patch. Installer 1.1.2 installs the current releases in any order. Run Repair.cmd from any current installer after manual changes.

The installer release notes contain a machine-readable catalog checksum. Keep that line and the EXE checksum intact when editing notes. The private builder revision is pinned in windows.py. Change the revision for installer code changes. Ordinary mod updates need no edits to the Hub. The Hub mirrors the latest published releases, including public test builds. The build checks GitHub asset digests, ZIP contents, PAK footers, shared patch hashes and agreement between main and installer PAKs. Each parent release supplies its patches. Keep compatibility.py and site/mod-plan.js in sync with the Windows installers when supported combinations change. Missing or unexpected packages stop deployment.

After building the site, run `node tests/installer.mjs` with Node 24 to test the generated downloads, all 32 combinations, backup and rollback in an isolated in-memory folder.

The editor cards use their hosted links and Windows packages. Edit build.py and guides.py for project summaries, compatibility notes and quick starts. reference.py turns public repository README sections into searchable topics. Review the section filters after changing heading names. Update .github/ISSUE_TEMPLATE/bug.yml for new projects.

Built with OpenAI Codex (GPT-6).
