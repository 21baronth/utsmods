from pathlib import Path
from html import escape
import json,re,urllib.request

def configure(page, titles):
    settings=Path('reports/public.json')
    if not settings.exists():
        return page
    config=json.loads(settings.read_text(encoding='utf-8-sig'))
    site=config['sitekey']
    endpoint=config['endpoint']
    assert re.fullmatch(r'[\w-]{10,100}',site)
    assert re.fullmatch(r'https://utsmods-reports\.[a-z0-9-]+\.workers\.dev',endpoint)
    # Leave the direct GitHub form available if the Worker is offline during a build.
    try:
        with urllib.request.urlopen(urllib.request.Request(endpoint+'/health',headers={'User-Agent':'Baron-Mod-Hub/1.0 (+https://github.com/21baronth/utsmods)'}),timeout=10) as response:
            if not json.load(response).get('ready'):
                return page
    except (OSError,ValueError):
        print('Report service unreachable. Keeping the GitHub form for this build.')
        return page
    original='https://github.com/21baronth/utsmods/issues/new?template=bug.yml'
    page=page.replace(original,'report.html')
    head=page.split('<div class="hero">')[0].replace('href="#','href="./#').replace('<title>','<title>Report a bug · ')
    form=Path('reports/form.html').read_text(encoding='utf-8-sig')
    worker=Path('reports/worker.mjs').read_text(encoding='utf-8-sig')
    import ast
    projects=ast.literal_eval(re.search(r'^const projects=(\[.*\])$',worker,re.M)[1])
    # Match the catalog order while retaining the Worker’s existing project IDs.
    ids={name.casefold():name for name in projects}
    options=''.join(f'<option value="{escape(ids[name.casefold()])}">{escape(name)}</option>'
                    for name in [*titles, 'Mod Hub'])
    form=form.replace('PROJECT_OPTIONS',options).replace('SITE_KEY',site).replace('WORKER_URL',endpoint)
    Path('site/report.html').write_text(head+form+page[page.index('<footer>'):],encoding='utf8')
    return page
