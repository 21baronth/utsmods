"""Shared catalog cards and project pages. All panels remain accessible without JS."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import re
from gallery import gallery, photos
from compatibility import parents

# Thumbnail, category, compact card description
CARDS = {
    'uttaf': ('garage', 'Core', 'Game fixes, better towing, garage storage and roadside repairs.'),
    'utsroadrituals': ('perks', 'Gameplay', 'Earn perks and track active buffs from the driver’s seat.'),
    'utskangaroo': ('kangaroo-081-garage', 'Vehicles', 'Tow a camper with a kitchen, folding steps and an awning.'),
    'utssierra': ('front', 'Vehicles', 'Find two classic pickups and customize their panels and equipment.'),
    'utswagon': ('wagon-huntress', 'Vehicles', 'Drive the Outback or Huntress and bring six extra tapes along.'),
    'utsvehicleworkshop': ('vehicle-parts', 'Tools', 'Vehicle parts and materials'),
    'utspoicreator': ('poi-024-motel', 'Tools', 'Locations and interiors'),
    'utscollisionworkshop': ('collision-side', 'Tools', 'Collision shapes'),
}


def render_project(page, repo, title, kind, desc, web, slug, base, buttons, version,
                   info, integrity, patches, features, steps, note, book, manual):
    image, category, summary = CARDS[repo]
    assert any(name == image for name, _ in photos[repo])
    short = 'UTTAF' if repo == 'uttaf' else title
    heading = title + (' <span>(UTTAF)</span>' if repo == 'uttaf' else '')
    dates = re.findall(r'<time datetime="([^"]+)">([^<]+)</time>', info)
    updated, date = dates[0] if dates else ('', '')
    date = 'Updated ' + date.split(',')[0] if date else 'Web editor'
    label = version.split()[0] if version else ''
    badge = {'utskangaroo':'Camper','utssierra':'Pickup','utswagon':'Station wagon'}.get(repo, category)
    artwork = f'screenshots/{image}.png' if web else f'cards/{repo}.png'
    thumb = f'''<img src="{artwork}" alt="{'' if web else badge}" decoding="async">'''
    counter = f'<span class="downloads" data-count="{repo}" title="Hub download starts and verified browser installs since 23 Dec 2026"><span aria-hidden="true">↓</span> <span class="number">…</span> downloads</span>'
    # Only the project files, never compatibility patches, editor launches or guides.
    buttons = [button.replace('<a ', f'<a data-download="{repo}" ', 1)
               if (not web and i < 2) or (web and '.zip"' in button) else button
               for i,button in enumerate(buttons)]
    heading_link = f'<h3><a href="{slug}.html">{short}</a></h3>'
    if web:
        card = f"""<article class="tool" data-name="{title}">{thumb}
        <div>{heading_link}<p>{summary}</p>{counter}<div class="quick">{buttons[0]}<a href="{slug}.html#downloads-panel">Files</a></div></div></article>"""
    else:
        card = f"""<article class="project" data-id="{repo}" data-name="{title}" data-category="{category}" data-date="{updated}">
        <div class="pic">{thumb}</div>
        <div class="info"><div class="title">{heading_link}<small>{escape(label)}</small></div>
        <div class="by">by <a href="{base}">21baronth</a></div><p>{summary}</p>
        <div class="posted"><span>{date}</span>{counter}</div><div class="actions">{''.join(buttons[:2])}</div></div></article>"""
    history = f'<div class="history"><a href="{slug}.html#versions">{short}</a>{info or "Web editor · no tagged release"}</div>'
    group = 'Tools' if web else 'Mods'
    primary = buttons[:2] if web else [buttons[0].replace('>PAK<','>Manual PAK<'),
                                         buttons[1].replace('>Installer<','>Download installer<')]
    highlights = list(features)
    notice = ''
    if repo == 'uttaf' and label == 'v2.17.1':
        notice = f'<div class="highlight"><b>New in {label}</b>{escape(highlights.pop(0))}</div>'
    def items(lines):
        return ''.join(f'<li>{escape(line)}</li>' for line in lines)
    feature_list = f'<h2>Key features</h2><ul class="features">{items(highlights)}</ul>' if highlights else ''
    overview = f'<h2>About this {"tool" if web else "mod"}</h2><p>{escape(desc)}</p>{notice}{feature_list}'
    install = f'<ol>{items(steps)}</ol>' if steps else ''
    if web:
        install += '<p>Open the editor in your browser or choose a desktop download under Files.</p>'
    else:
        install += '<p>Game folder <code>UnderTheSandREDUX/Content/Paks</code></p><a class="gold" href="./#web-install">Install from browser →</a>'
    panels = [
        ('summary-panel', 'Overview', overview),
        ('downloads-panel', f'Files <em>{len(buttons)}</em>', '<h2>Downloads and resources</h2><div class="actions">'+''.join(buttons)+'</div>'+integrity),
        ('setup-panel', 'Getting started' if web else 'Installation', '<h2>Getting started</h2>'+install),
    ]
    if patches:
        panels.append(('patch-panel', f'Compatibility patches <em>{len(parents[repo])}</em>', patches))
    panels.append(('versions','Version history', f'<h2>Version history</h2>{info}<p><a class="gold" href="{base}/releases">All GitHub releases ↗</a></p>'))
    tabs = ''.join(f'<a href="#{key if key!="patch-panel" else "patches"}">{text}</a>' for key,text,_ in panels)
    sections = ''.join(f'<div id="{key}" class="pane">{body}</div>' for key,_,body in panels)
    extras = book if repo in ('uttaf','utsvehicleworkshop') else ''
    credits = ''
    if repo in ('utswagon','utssierra','utskangaroo'):
        anchor = next((key for key in ('model-credit','credits','model-credits') if f'id="{key}"' in manual), None)
        url = '#'+anchor if anchor else base+'#readme'
        credits = f'<a href="{url}">Model credits ↓</a>'
    if patches:
        credits += '<a href="#patches">View compatibility patches →</a>'
    sub = '　·　'.join(v for v in ('By <a class="gold" href="https://github.com/21baronth">21baronth</a>',escape(version),date) if v)
    body = f"""<main class="detail" id="top">
    <div class="mast"><div class="wrap">
    <div class="crumb"><a href="./">UNDER the SAND</a>　›　<a href="./#{group.lower()}">{group}</a>　›　{short}</div>
    <div class="top"><div><h1>{heading}</h1><div class="sub">{sub}　·　{counter}</div></div>
    <div class="actions">{''.join(primary)}</div></div>{gallery(repo)}</div></div>
    <div class="wrap"><div class="tabs project-tabs">{tabs}<a href="#manual">Full guide</a>
    <a class="push" href="{base}">View on GitHub ↗</a></div>
    <div class="columns"><div>{sections}</div><aside class="sidebar">
    <div><h3>{"Tool" if web else "Mod"} information</h3><p>Author　21baronth</p>{info or 'Web editor'}
    <details class="method"><summary>How downloads are counted</summary>
    Hub file download starts and verified browser installs since 23 Dec 2026. Repeat downloads count.
    Page views, editor launches, separate patches, offline selections and direct GitHub traffic are excluded.</details>
    <a href="{base}#readme">Project README ↗</a></div>
    <div><h3>Compatibility</h3><p>{escape(note)}</p>{credits}</div></aside></div>
    {extras}{manual}</div></main>"""
    head = page.split('<div class="hero">')[0].replace('<title>',f'<title>{title} · ').replace('href="#','href="./#')
    head = head.replace('href="report.html"',f'href="report.html?project={quote("SIERRA" if repo=="utssierra" else title)}"')
    head = head.replace('href="hub.css">','href="guide.css"><link rel="stylesheet" href="hub.css">')
    Path(f'site/{slug}.html').write_text(head+body+page[page.index('<footer>'):],encoding='utf8')
    return card, history
