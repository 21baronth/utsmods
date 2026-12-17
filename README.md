# Baron’s Mod Hub

> Unofficial community project by 21baronth. Read [IndieMax’s Modding Policy](https://steamcommunity.com/sharedfiles/filedetails/?id=3857664895) and the [project guidelines](MODDING_POLICY.md) before use or distribution.

[Open the catalog](https://21baronth.github.io/utsmods/)

Use Python 3.10+ with python -m pip install -r requirements.txt, then python build.py and python -m http.server --directory site. Set GH_TOKEN when running frequent builds to avoid anonymous API limits.

The Pages workflow runs at minute 23 each hour, on pushes to main and manually. The previous deployment stays online if a build fails.

Each mod publishes one manual download and one Windows installer ZIP under site/downloads. These files are generated during deployment and stay out of Git. packages.py reads the newest matching UTTAF beta archive, Kangaroo and Road Rituals release PAKs and the SIERRA Windows bundle. Wagon uses the latest matching test ZIP from utswagon releases. Its PAK button downloads the original ZIP because a matching return-home PAK is required. Wagon.ps1 selects a variant by installed filename. SIERRA keeps its own compatibility logic. The other installers use Install.ps1 and verify the bundled PAK digest before replacing recognized versions. Test changes in an isolated game folder with backups. Update package matchers if upstream filenames or formats change.

The editor cards use their hosted links and Windows packages. Edit build.py and guides.py for project summaries, compatibility notes and quick starts. reference.py turns public repository README sections into searchable topics. Review the section filters after changing heading names. Update .github/ISSUE_TEMPLATE/bug.yml for new projects.

Built with OpenAI Codex (GPT-6).
