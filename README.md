# Baron’s Mod Hub

> Unofficial community project by 21baronth. Read [IndieMax’s Modding Policy](https://steamcommunity.com/sharedfiles/filedetails/?id=3857664895) and the [project guidelines](MODDING_POLICY.md) before use or distribution.

[Open the catalog](https://21baronth.github.io/utsmods/)

## Windows installer

[Download Baron’s Mod Installer 1.0.0](https://github.com/21baronth/utsmods/releases/download/installer-v1.0.0/Baron-Mod-Installer-1.0.0.exe) · [Release notes and credits](https://github.com/21baronth/utsmods/releases/tag/installer-v1.0.0)

One offline Windows app includes the five Update 36 mods and their compatibility PAKs. Close the game and back up saves. Run the executable, confirm the game folder, choose the mods to install or update, then click Install. Unchecked mods stay installed. Requires .NET Framework 4.8. The application is unsigned.

SHA-256 • 1dbf122cadb66ea5c5841d857a92408141a4c96c25dcb7ed57d172e5f3b80cf8

## Catalog maintenance

Use Python 3.10+ with python -m pip install -r requirements.txt, then python build.py and python -m http.server --directory site. Set GH_TOKEN when running frequent builds to avoid anonymous API limits.

The Pages workflow runs at minute 23 each hour, on pushes to main and manually. The previous deployment stays online if a build fails.

Each mod has a direct main PAK, a Windows installer and direct compatibility PAKs. [Select the installed mods](https://21baronth.github.io/utsmods/#patch-finder) before a manual install. Never copy every patch. Installer 1.1.0 installs the current releases in any order. Run Repair.cmd from any current installer after manual changes.

The homepage offers the all-in-one installer when its bundled PAK hashes match the current catalog. Update the release and SHA-256 pins in windows.py when rebuilding it. The Hub mirrors the latest published releases, including public test builds. The build checks GitHub asset digests, ZIP contents, PAK footers, shared patch hashes and agreement between main and installer PAKs. Each parent release supplies its patches. Update compatibility.py and site/patches.js with the installers whenever supported combinations change. Missing or unexpected packages stop deployment.

The editor cards use their hosted links and Windows packages. Edit build.py and guides.py for project summaries, compatibility notes and quick starts. reference.py turns public repository README sections into searchable topics. Review the section filters after changing heading names. Update .github/ISSUE_TEMPLATE/bug.yml for new projects.

Built with OpenAI Codex (GPT-6).
