# Baron’s Mod Hub

[Open the catalog](https://21baronth.github.io/utsmods/)

Run python build.py with Python 3.10+ and open site/index.html. No external packages are needed.

GitHub Actions refreshes Pages on pushes to main, manual runs and hourly at minute 23. A failed build leaves the previous site online. Only public downloads are linked. The site hosts no mod binaries.

Edit projects and icons in build.py to add entries. The first four entries are mods. The generator scans the latest 30 release records for the newest stable and prerelease with eligible ZIP or PAK files. Web bundles, source assets, debug files and symbols are skipped. UTTAF also uses the highest numbered stable and beta ZIPs in releases/. SIERRA and Collision Workshop fall back to main branch source archives. Review descriptions and compatibility notes manually when requirements change.

Built with OpenAI Codex (GPT-6).
Road Rituals also supports standalone versioned PAK files committed directly to the repository when no release exists. Update the project choices in .github/ISSUE_TEMPLATE/bug.yml when adding a project.
Each project needs a guides.py entry with a unique page slug, features, setup steps and compatibility notes. Download buttons are shared between the catalog and detail pages.
