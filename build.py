from guides import guides
import json, os, re
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen
from concurrent.futures import ThreadPoolExecutor

owner = '21baronth'
projects = [
 ('uttaf','Under the Tweaks and Fixes','Gameplay','Customize garage features, vehicle handling and roadside repairs. Choose the beta PAK bundle or the older configurable installer.', ''),
 ('utskangaroo','Kangaroo','Camper','Tow a compact home with folding stairs, a working bed and 39 cargo mounts. The standalone PAK is also inside the ZIP.', ''),
 ('utssierra','SIERRA ’98 & ’99','Vehicles','Add two full-size pickups with swappable panels. Extract the Windows ZIP and run Install.cmd. It includes the UTTAF Beta 15 patch. Rerun after changing UTTAF.', ''),
 ('utsroadrituals','Road Rituals','Perks','Prep your vehicle, feed the cat and pack supplies to earn buffs. Press B in the garage to check your progress.', ''),
 ('utsvehicleworkshop','Vehicle Workshop','Vehicles','Fit panels and components to a 3D model and export a vehicle PAK. The Windows edition needs Python and Tk.', 'dist/'),
 ('utspoicreator','POI Creator','World building','Sculpt terrain, arrange roadside buildings and export playable locations. Use the browser for the newest editor features.', '/'),
 ('utscollisionworkshop','Collision Workshop','Physics','Adjust vehicle collision shapes in 3D and export a patch. The Windows source includes the native convex cooking tools.', '/')]
icons = [
 'M3 6h5m4 0h9M3 12h11m4 0h3M3 18h3m4 0h11M8 4h4v4H8zM14 10h4v4h-4zM6 16h4v4H6z',
 'M2 17V8q0-4 4-4h8q5 0 5 8v5h-7m-6 0H2m17 0h4M5 8h5v4H5zM14 17V9h2M6 17a3 3 0 1 0 6 0 3 3 0 1 0-6 0',
 'M2 16V9h8V5h5l3 5 4 1v5h-2m-4 0H8m-4 0H2M10 9h7M4 16a2 2 0 1 0 4 0 2 2 0 1 0-4 0M16 16a2 2 0 1 0 4 0 2 2 0 1 0-4 0',
 'M12 2l3 7 7 1-5 5 1 7-6-4-6 4 1-7-5-5 7-1z',
 'M21 4l-5 5-3-3 4-4a6 6 0 0 0-8 8L2 17l5 5 7-8a6 6 0 0 0 7-10z',
 'M2 6l7-3 6 3 7-3v15l-7 3-6-3-7 3zM9 3v15m6-12v15',
 'M12 2l10 5v10l-10 5-10-5V7zM2 7l10 5 10-5M12 12v10']

def api(repo, path):
    headers = {}
    if os.getenv('GH_TOKEN'):
        headers['Authorization'] = 'Bearer '+os.environ['GH_TOKEN']
    with urlopen(Request(f'https://api.github.com/repos/{owner}/{repo}/{path}',headers=headers),timeout=30) as response:
        return json.load(response)

def card(pair):
    i,(repo,title,kind,desc,web) = pair
    base=f'https://github.com/{owner}/{repo}'
    buttons=[]
    def link(label,url):
        buttons.append(f'<a href="{escape(url)}">{escape(label)}</a>')
    if web:
        link('Open editor ↗',f'https://{owner}.github.io/{repo}/'+web.lstrip('/'))
    seen=set()
    for release in sorted(api(repo,'releases'),key=lambda r:r['published_at'] or '',reverse=True):
        beta=release['prerelease']
        if release['draft'] or beta in seen:
            continue
        for a in release['assets']:
            name=a['name'].lower()
            if a['state']!='uploaded' or not name.endswith(('.zip','.pak')) or re.search(r'web|source|debug|symbols', name):
                continue
            label=('Windows ZIP' if web or repo=='utssierra' and name.endswith('.zip') else name[-3:].upper())+' · '+release['tag_name']
            link(label+(' beta' if beta else ''),a['browser_download_url'])
            seen.add(beta)
    if repo=='uttaf':
        files=api(repo,'contents/releases')
        for beta in (True,False):
            matches=[a for a in files if a['name'].lower().endswith('.zip') and ('beta' in a['name'].lower())==beta]
            if matches:
                asset=max(matches,key=lambda a:tuple(map(int,re.findall(r'\d+',a['name']))))
                version=re.search(r'\d.*',asset['name'][:-4])[0].replace('_',' ')
                link(('ZIP · ' if beta else 'Installer · ')+version,asset['download_url'])
    if repo in ('utssierra','utscollisionworkshop') and not seen:
        link('Installer source ZIP' if not web else 'Windows source ZIP',base+'/archive/refs/heads/main.zip')
    if repo=='utsroadrituals' and not seen:
        tree=api(repo,'git/trees/HEAD?recursive=1')
        packages=[]
        for file in tree['tree']:
            match=re.fullmatch(r'UnderTheSand_RoadRituals_Standalone_v(\d+\.\d+\.\d+)_\d+_P\.pak',Path(file['path']).name)
            if match and file.get('size',0)>1024:
                packages.append((tuple(map(int,match[1].split('.'))),file['path']))
        if packages:
            from urllib.parse import quote
            version,path=max(packages)
            link('PAK · v'+'.'.join(map(str,version)),f"https://raw.githubusercontent.com/{owner}/{repo}/{tree['sha']}/{quote(path)}")
    if not buttons:
        buttons.append('<small>Download pending</small>')
    slug,features,steps,note=guides[repo]
    def items(lines):
        return ''.join(f'<li>{escape(line)}</li>' for line in lines)
    category='tools' if web else 'mods'
    body=f"""<main class="detail">
    <a class="back" href="./#{category}">← All {category}</a>
    <header><svg viewBox="0 0 24 24"><path d="{icons[i]}"/></svg>{kind}</header>
    <h1>{title}</h1><p>{desc}</p>
    <div class="actions">{''.join(buttons)}</div>
    <div class="guidegrid"><article><h2>Features</h2><ul>{items(features)}</ul></article>
    <article><h2>Getting started</h2><ol>{items(steps)}</ol></article></div>
    <aside><h2>Compatibility</h2><p>{escape(note)}</p>
    <p>Game folder <code>UnderTheSandREDUX/Content/Paks</code></p>
    <div class="links"><a class="guide" href="{base}#readme">Full guide ↗</a><a href="{base}">GitHub ↗</a></div></aside>
    </main>"""
    before=page.split('<div class="hero">')[0].replace('<title>',f'<title>{title} · ').replace('href="#','href="./#')
    before=before.replace('<strong>', '<strong><a href="./">').replace('</strong>', '</a></strong>')
    Path(f'site/{slug}.html').write_text(before+body+page[page.index('<footer>'):],encoding='utf-8')
    return f"""<article class="project"><header><svg viewBox="0 0 24 24"><path d="{icons[i]}"/></svg>{kind}</header>
    <h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p><div class="actions">{''.join(buttons)}</div>
    <div class="links"><a class="guide" href="{slug}.html">View details →</a><a href="{base}">GitHub ↗</a></div></article>"""

page=Path('template.html').read_text(encoding='utf-8-sig')
with ThreadPoolExecutor(5) as pool:
    cards=list(pool.map(card,enumerate(projects)))
Path('site/index.html').write_text(page.replace('MODCARDS',''.join(cards[:4])).replace('TOOLCARDS',''.join(cards[4:])),encoding='utf-8')
