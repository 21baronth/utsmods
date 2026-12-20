import base64,re
from html import escape
from markdown_it import MarkdownIt
from urllib.parse import urljoin

WORKSHOP_SITE='https://21baronth.github.io/utsvehicleworkshop/'
WORKSHOP_COVER=re.compile(
    r'<a href="(https://21baronth\.github\.io/utsvehicleworkshop/dist/Vehicle-Workshop-[\w.\-]+\.pdf(?:\?rev=[a-f0-9]+)?)">'
    r'<img src="(dist/docs/[\w-]+-cover\.png)" width="\d+%" alt="([^"\[\]<>]+)"></a>'
)


def workshop_covers(raw):
    # Convert the README's two linked covers to Markdown while keeping raw HTML disabled.
    def replace_block(block):
        covers=WORKSHOP_COVER.findall(block[1])
        if len(covers)!=2 or WORKSHOP_COVER.sub('',block[1]).replace('&nbsp;','').strip():
            return block[0]
        return ' '.join(f'[![{alt}]({urljoin(WORKSHOP_SITE,src)})]({href})'
                        for href,src,alt in covers)

    return re.sub(r'<p align="center">(.*?)</p>',replace_block,raw,flags=re.S)


def reference(repo,api):
    doc=api(repo,'readme')
    raw=base64.b64decode(doc['content']).decode('utf-8-sig').replace('\r','')
    base='https://github.com/21baronth/'+repo+'/blob/HEAD/'
    # The page already has the title, description and download buttons.
    raw=raw[raw.index('\n## '):]
    if repo=='utspoicreator':
        docs='https://21baronth.github.io/utspoicreator/docs/'
        guide=docs+'POI_Creator_Field_Guide_0.12.3.pdf'
        raw=('## Illustrated field guide\n\n'
             f'[Read the 24-page POI Creator guide (PDF)]({guide}). '
             'Select Classic to match the v0.12.3 screenshots. For newer tools, see '
             '[Road grading](#draw-and-grade-roads) with the '
             '[Hillside Bend example](https://21baronth.github.io/utspoicreator/examples/Hillside%20Bend.uts-poi.json), '
             '[Terrain brushes](#sculpt-a-hill), '
             '[Save finder](#pick-a-road-and-prepare-a-checkpoint), '
             '[Launch on Windows](#launch-the-exported-poi-on-windows), '
             '[Export lineups](#reviewing-and-reusing-a-lineup), '
             '[Spawner inspector](#spawner-inspector), '
             '[Asset browser and viewport](#asset-browser-and-viewport) and '
             '[Workspaces and editing](#workspaces-and-editing).\n\n'
             f'[![Roadside Diner on the POI Creator field guide cover]({docs}poi-creator-field-guide-cover.png)]({guide})\n'+raw)
    if repo=='utsvehicleworkshop':
        raw=workshop_covers(raw)
    md=MarkdownIt('commonmark',{'html':False}).enable('table')
    tokens=md.parse(raw)
    blocks=[]
    for i,t in enumerate(tokens):
        if t.type=='heading_open':
            text=tokens[i+1].content
            slug=re.sub(r'[^a-z0-9]+','-',text.lower()).strip('-')
            if any(x[0]==slug for x in blocks):
                slug+=f'-{i}'
            blocks.append((slug,text,t.tag,[]))
            continue
        if not blocks or t.type=='heading_close' or tokens[i-1].type=='heading_open':
            continue
        for c in t.children or []:
            if c.type=='link_open':
                href=c.attrGet('href')
                if href and not href.startswith('#'):
                    c.attrSet('href',urljoin(base,href))
        blocks[-1][3].append(t)
    links=[]
    parts=[]
    for slug,title,tag,body in blocks:
        title=escape(title)
        links.append(f'<a class="{tag}" href="#{slug}">{title}</a>')
        html=md.renderer.render(body,md.options,{})
        html=html.replace('<table>', '<div class="tablebox" tabindex="0"><table>').replace('</table>','</table></div>')
        parts.append(f'<section id="{slug}"><{tag}>{title}</{tag}>{html}</section>')
    return f"""<div class="manual" id="manual"><div class="contents">
    <label for="search">Find a topic</label><input type="search" id="search" placeholder="Search this guide">
    <output aria-live="polite"></output>
    <div class="topics">{''.join(links)}</div><a href="#top">↑ Back to downloads</a></div>
    <div class="chapters">{''.join(parts)}</div></div><script src="guide.js" defer></script>"""
