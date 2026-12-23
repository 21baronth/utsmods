from gallery import gallery
from report_form import configure
from packages import api, package, mirror_patches, mod_releases
from release_dates import dates
from hashlib import sha256
from compatibility import MENU, panel, finder, browser_installer
from windows import installer_box
from reference import reference, POI_FIELD, POI_QUICK, POI_PREFABS
from guides import guides
import re
from html import escape
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

owner = '21baronth'
projects = [
 ('uttaf','Under the Tweaks and Fixes','Recommended base','UTTAF is the foundation of Baron’s mod collection. It fixes bugs, improves driving and towing, expands your garage and lets you find supported mod vehicles on the road.', ''),
 ('utsroadrituals','Road Rituals','Perks','Feed the cat, check your vehicle and pack supplies to earn buffs. The compact trip HUD shows each bonus and its remaining tunnels.', ''),
 ('utskangaroo','Kangaroo','Camper','Set up the awning and chairs, then walk straight into the camper. The folding steps now work with the stabilizers down.', ''),
 ('utssierra','Sierra','Vehicles','Drive the ’98 and ’99 pickups with swappable panels. The installer includes the UTTAF compatibility patch.', ''),
 ('utswagon','Wagon','Vehicles','Drive the Huntress and Outback. Store six cassettes beside the player and match replacement panels by model and position.', ''),
 ('utsvehicleworkshop','Vehicle Workshop','Vehicles','Fit panels and components to a 3D model and export a vehicle PAK. The Windows edition needs Python and Tk.', 'dist/'),
 ('utspoicreator','POI Creator','World building','Browse buildings, props and spawn points by category. Design rooms, link prefabs and test the furnished Sundown Motor Lodge in game.', '/'),
 ('utscollisionworkshop','Collision Workshop','Physics','Adjust vehicle collision shapes in 3D and export a patch. The Windows source includes the native convex cooking tools.', '/')]
icons = [
 'M3 6h5m4 0h9M3 12h11m4 0h3M3 18h3m4 0h11M8 4h4v4H8zM14 10h4v4h-4zM6 16h4v4H6z',
 'M12 2l3 7 7 1-5 5 1 7-6-4-6 4 1-7-5-5 7-1z',
 'M2 17V8q0-4 4-4h8q5 0 5 8v5h-7m-6 0H2m17 0h4M5 8h5v4H5zM14 17V9h2M6 17a3 3 0 1 0 6 0 3 3 0 1 0-6 0',
 'M2 16V9h8V5h5l3 5 4 1v5h-2m-4 0H8m-4 0H2M10 9h7M4 16a2 2 0 1 0 4 0 2 2 0 1 0-4 0M16 16a2 2 0 1 0 4 0 2 2 0 1 0-4 0',
 'M2 16V9l2-4h11l4 5 3 1v5h-2m-4 0H8m-4 0H2M3 10h16M10 5v5M4 16a2 2 0 1 0 4 0 2 2 0 1 0-4 0M16 16a2 2 0 1 0 4 0 2 2 0 1 0-4 0',
 'M21 4l-5 5-3-3 4-4a6 6 0 0 0-8 8L2 17l5 5 7-8a6 6 0 0 0 7-10z',
 'M2 6l7-3 6 3 7-3v15l-7 3-6-3-7 3zM9 3v15m6-12v15',
 'M12 2l10 5v10l-10 5-10-5V7zM2 7l10 5 10-5M12 12v10']

book_note=Path('vehicle-book.html').read_text(encoding='utf-8-sig').replace(
    'BOOKEXAMPLE',escape(Path('site/addons/example.dustfox.json').read_text(encoding='utf8').strip()))

def card(pair):
    i,(repo,title,kind,desc,web) = pair
    base=f'https://github.com/{owner}/{repo}'
    buttons=[]
    def link(label,url):
        buttons.append(f'<a href="{escape(url)}">{escape(label)}</a>')
    version_info=integrity=''
    download=None
    rows = api(repo, 'releases')
    if web:
        link('Open editor ↗',f'https://{owner}.github.io/{repo}/'+web.lstrip('/'))
        for release in sorted(rows,key=lambda r:r['published_at'] or '',reverse=True):
            if release['draft'] or release['prerelease']:
                continue
            for asset in release['assets']:
                if asset['state']=='uploaded' and re.search('windows.*[.]zip$',asset['name'],re.I):
                    label = 'Windows + both PDFs' if repo == 'utsvehicleworkshop' and asset['name'].endswith('-offline.zip') else 'Windows ZIP'
                    link(label+' · '+release['tag_name'],asset['browser_download_url'])
            if len(buttons)>1:
                eligible = [r for r in rows if not r['prerelease'] and any(
                    a['state']=='uploaded' and re.search('windows.*[.]zip$',a['name'],re.I) for a in r['assets'])]
                version_info = dates(eligible, release['tag_name'])
                break
        if repo=='utspoicreator':
            link('Interior Designer','poi-creator.html#interior-designer')
            link('Construction guide','poi-creator.html#modular-construction')
            link('Prefab guide',POI_PREFABS)
            link('Field guide PDF',POI_FIELD)
            link('Quick reference PDF',POI_QUICK)
        if repo=='utscollisionworkshop' and len(buttons)==1:
            link('Windows source ZIP',base+'/archive/refs/heads/main.zip')
    else:
        pak,installer,version,digest,compatibility=package(repo, lambda key, path: rows if key == repo and path == 'releases' else api(key,path))
        download=(repo, dict(file=pak, version=version, digest=digest, compatibility=compatibility))
        version_info=f'<span class="version">{escape(version)}</span>'
        if compatibility:
            version_info+=f'<span class="build">{escape(compatibility)}</span>'
        buttons=[f'<a href="downloads/{file}" download>{label}</a>' for file,label in [(pak,'PAK'),(installer,'Installer')]]
        version_info += dates(mod_releases(repo, rows), version.split()[0])
        integrity=f'<details><summary>Manual download filename and SHA-256</summary><p><code>{pak}</code></p><code>{digest}</code></details>'
        if repo=='utskangaroo':
            camper_tag=version.split()[0]
            buttons.append(f'<a href="{base}/releases/tag/{camper_tag}">Release notes</a>')
    slug,features,steps,note=guides[repo]
    if not web:
        steps=[
            'Close the game and back up %LOCALAPPDATA%/UnderTheSandREDUX/Saved/SaveGames.',
            'Installer · Extract each ZIP into its own folder and run Install.cmd. Install your mods in any order. Keep the Patches folder beside Install.cmd.',
            'Manual · Move old versions outside Paks. Copy the main PAK and only the matching patches into UnderTheSandREDUX/Content/Paks. Keep their original names.',
            'If the main menu warns about patches, choose Exit & Fix Patches. Wait for confirmation before reopening the game. Previous files are backed up under Content/ModHubBackups.']
        if repo=='utswagon':
            steps.append('On foot, leave at least 10 metres of open ground ahead. Press Ctrl+1 for the Outback or Ctrl+4 for the Huntress.')
        elif repo=='utskangaroo':
            steps.append('On foot, press Ctrl+Y on level ground with 10 metres clear ahead.')
        elif repo=='utsroadrituals':
            steps.append('Press B for the handbook or Shift+B to hide or show the tracker. Save before quitting to keep your progress.')
    patch_panel=panel(repo) if not web else ''
    if repo=='utskangaroo':
        patch_panel += f'<div class="links"><a download href="downloads/Kangaroo_{camper_tag}_Public_Beta.zip">Manual ZIP with guide ↓</a><a download href="downloads/Kangaroo_{camper_tag}_Optional_Compatibility.zip">Wagon and Road Rituals ZIP ↓</a></div>'
    patch_link=f'<a class="guide" href="{slug}.html#patches">Patch PAKs ↓</a>' if not web else ''
    def items(lines):
        return ''.join(f'<li>{escape(line)}</li>' for line in lines)
    credits='<p class="model-link"><a href="#credits">Model credits ↓</a></p>' if repo in ('utswagon','utssierra','utskangaroo') else ''
    category='tools' if web else 'mods'
    body=f"""<main class="detail" id="top">
    <a class="back" href="./#{category}">← All {category}</a> <a class="jump" href="#manual">Browse all topics ↓</a>
    <div class="overview">
      <div class="meta"><header><svg viewBox="0 0 24 24"><path d="{icons[i]}"/></svg>{kind}</header>{version_info}</div>
      <h1>{title}</h1><p>{desc}</p>
      <div class="actions">{''.join(buttons)}</div>
    </div>
    {book_note if repo in ('uttaf','utsvehicleworkshop') else ''}
    {patch_panel}{integrity}{credits}{gallery(repo)}<div class="guidegrid"><article><h2>Features</h2><ul>{items(features)}</ul></article>
    <article><h2>Getting started</h2><ol>{items(steps)}</ol></article></div>
    <aside><h2>Compatibility</h2><p>{escape(note)}</p>
    <p>Game folder <code>UnderTheSandREDUX/Content/Paks</code></p>
    <div class="links"><a class="guide" href="{base}#readme">Project README ↗</a><a href="{base}">GitHub ↗</a></div></aside>
    {reference(repo,api)}</main>"""
    before=page.split('<div class="hero">')[0].replace('<title>',f'<title>{title} · ').replace('href="#','href="./#')
    before=before.replace('</style>', '</style><link rel="stylesheet" href="guide.css">').replace('<strong>', '<strong><a href="./">').replace('</strong>', '</a></strong>')
    from urllib.parse import quote
    project='SIERRA' if repo=='utssierra' else title
    before=before.replace('href="report.html"',f'href="report.html?project={quote(project)}"')
    Path(f'site/{slug}.html').write_text(before+body+page[page.index('<footer>'):],encoding='utf-8')
    return f"""<article class="project">
    <div class="meta"><header><svg viewBox="0 0 24 24"><path d="{icons[i]}"/></svg>{kind}</header>{version_info}</div>
    <h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p><div class="actions">{''.join(buttons)}</div>
    <div class="links"><a class="guide" href="{slug}.html">View details →</a>{patch_link}<a href="{base}">GitHub ↗</a></div></article>""",download

page=configure(Path('template.html').read_text(encoding='utf-8-sig'), [p[1] for p in projects])
with ThreadPoolExecutor(5) as pool:
    cards, downloads=zip(*pool.map(card,enumerate(projects)))
mirror_patches()
page=page.replace('BOOKNOTE',book_note).replace('ROADSCENE',Path('site/road.svg').read_text(encoding='utf-8'))
catalog=dict(d for d in downloads if d)
setup_box=installer_box(api, catalog)
# Mod guides quote their parent READMEs. The Hub installer ZIPs come from the
# latest offline build, so their embedded menu and repair app can be newer.
for key,item in catalog.items():
    name=f"{key}_{item['version'].split()[0]}_Installer.zip"
    digest=sha256((Path('site/downloads') / name).read_bytes()).hexdigest()
    detail=Path('site') / (guides[key][0]+'.html')
    html=detail.read_text(encoding='utf8')
    label='<code>'+name+'</code> · <code>'
    updated=re.sub(re.escape(label)+r'[0-9a-f]{64}(?=</code>)', label+digest, html)
    if updated!=html:
        detail.write_text(updated,encoding='utf8')
menu_digest=sha256((Path('site/downloads') / MENU).read_bytes()).hexdigest()
page=page.replace('BROWSERINSTALLER',browser_installer(catalog, menu_digest))
Path('site/index.html').write_text(page.replace('INSTALLERBOX',setup_box).replace('PATCHFINDER',finder()).replace('MODCARDS',''.join(cards[:5])).replace('TOOLCARDS',''.join(cards[5:])),encoding='utf-8')
