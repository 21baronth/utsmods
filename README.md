# Baron’s Mod Hub

> Unofficial community project by 21baronth. Read [IndieMax’s Modding Policy](https://steamcommunity.com/sharedfiles/filedetails/?id=3857664895) and the [project guidelines](MODDING_POLICY.md) before use or distribution.

[Open the catalog](https://21baronth.github.io/utsmods/)

Use Python 3.10+ with python -m pip install -r requirements.txt, then python build.py and python -m http.server --directory site. Set GH_TOKEN when running frequent builds to avoid anonymous API limits.

The Pages workflow runs at minute 23 each hour, on pushes to main and manually. The previous deployment stays online if a build fails.

Each mod has a PAK download and a Windows installer. The Hub mirrors the latest published release, including public test builds, from the corresponding player repository. Wagon’s PAK button downloads a ZIP containing the main PAK and three alternative return-home files. Install exactly one variant.

The build verifies both GitHub SHA-256 digests, the ZIP contents, each PAK footer and the agreement between the manual and installer payloads. Missing or unexpected packages stop deployment. The site does not package development trees or source archives for mods. The optional five-mod compatibility PAK is linked in the player guides.

The editor cards use their hosted links and Windows packages. Edit build.py and guides.py for project summaries, compatibility notes and quick starts. reference.py turns public repository README sections into searchable topics. Review the section filters after changing heading names. Update .github/ISSUE_TEMPLATE/bug.yml for new projects.

Built with OpenAI Codex (GPT-6).
