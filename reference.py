import base64,re
from html import escape
from markdown_it import MarkdownIt
from urllib.parse import urljoin

def reference(repo,api):
    doc=api(repo,'readme')
    raw=base64.b64decode(doc['content']).decode('utf-8-sig').replace('\r','')
    base='https://github.com/21baronth/'+repo+'/blob/HEAD/'
    # Keep the quick start separate from source builds and archived releases.
    raw=raw[raw.index('\n## '):]
    if repo=='uttaf':
        raw=raw.split('## Installer documentation')[0]
        raw=raw[raw.find('### Changes'):] if '### Changes' in raw else raw
    if repo=='utsroadrituals':
        raw=re.sub(r'^Download the single PAK.*$', 'For manual installation, use the PAK button above. Keep the filename unchanged.',raw,flags=re.M)
    if repo=='utssierra':
        raw=raw.replace('## Install on Windows','## Optional source installer (requires Python)')
    if repo=='utskangaroo':
        raw=raw.replace('## Earlier versions and implementation notes','## Earlier versions and implementation notes\n\nThe remaining entries document older releases. Use the current installation steps above for the public beta.')
    if repo=='utspoicreator':
        raw='## Illustrated field guide\n\n[Read the 20-page POI Creator guide (PDF)](https://raw.githubusercontent.com/21baronth/utspoicreator/HEAD/docs/POI_Creator_Field_Guide_0.10.0.pdf)\n'+raw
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
