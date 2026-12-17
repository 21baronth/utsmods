"""First deployment from the repository root. Requires authenticated Wrangler and gh."""
import json,os,re,secrets,subprocess,tempfile,shutil,time,urllib.request
from pathlib import Path

def setup():
    cli=['node',os.environ['WRANGLER_JS']] if 'WRANGLER_JS' in os.environ else ['wrangler']
    def wrangler(*args):
        return subprocess.check_output(cli+list(args),env={**os.environ,'WRANGLER_HIDE_BANNER':'true'},text=True,encoding='utf8')
    config=Path('reports/public.json')
    if config.exists():
        raise SystemExit('Already configured. Use wrangler deploy --config reports/wrangler.jsonc for code updates.')
    wrangler('deploy','--config','reports/wrangler.jsonc','--dry-run')
    widget=json.loads(wrangler('turnstile','widget','create','Baron Mod Hub reports','--domain','21baronth.github.io','--mode','managed','--json'))
    key=secrets.token_hex(32)
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'keys.json'
        path.write_text(json.dumps({'TURNSTILE_SECRET':widget['secret'],'SYNC_KEY':key}),encoding='utf8')
        deployed=wrangler('deploy','--config','reports/wrangler.jsonc','--secrets-file',str(path))
    endpoint=re.search(r'https://utsmods-reports\.[a-z0-9-]+\.workers\.dev',deployed)[0]
    for attempt in range(12):
        try:
            with urllib.request.urlopen(urllib.request.Request(endpoint+'/health',headers={'User-Agent':'Baron-Mod-Hub/1.0 (+https://github.com/21baronth/utsmods)'}),timeout=10) as res:
                if json.load(res)['ready']:break
        except OSError:
            pass
        time.sleep(5)
    else:
        raise RuntimeError('Worker endpoint not ready')
    subprocess.run(['gh','secret','set','REPORT_SYNC_KEY','-R','21baronth/utsmods'],input=key.encode(),check=True)
    config.write_text(json.dumps({'sitekey':widget['sitekey'],'endpoint':endpoint},indent=2)+'\n',encoding='utf8')
    shutil.copyfile('reports/publish.yml','.github/workflows/reports.yml')
    print('Worker ready',endpoint)

if __name__=='__main__':
    setup()
