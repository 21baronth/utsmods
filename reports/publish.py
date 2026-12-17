import os,json,urllib.request as http
from pathlib import Path

endpoint=json.loads(Path('reports/public.json').read_text())['endpoint']
github='https://api.github.com/repos/21baronth/utsmods/issues'
def call(url,key,data=None):
    req=http.Request(url,headers={'User-Agent':'Baron-Mod-Hub/1.0 (+https://github.com/21baronth/utsmods)','Authorization':'Bearer '+key,'Content-Type':'application/json'},
                     data=None if data is None else json.dumps(data).encode())
    with http.urlopen(req,timeout=30) as res:
        return json.load(res)

def publish():
    sync=os.environ['SYNC_KEY']
    gh=os.environ['GH_TOKEN']
    batch=call(endpoint+'/sync',sync,{})
    if not batch:
        return
    previous=call(github+'?state=all&per_page=100',gh)
    for row in batch:
        marker='<!-- utsmods-report-'+row['id']+' -->'
        if not any((item.get('body') or '').startswith(marker) for item in previous):
            item=json.loads(row['payload'])
            body=marker+'\nSubmitted through the public Mod Hub form. Reference '+row['id']+'\n'
            for key,title in [('version','Version and setup'),('problem','What happened'),('steps','Steps to reproduce'),('screenshot','Screenshot URL'),('contact','Public contact')]:
                if item[key]:
                    # Render untrusted text as literal code, including links and mentions.
                    body+='\n### '+title+'\n\n    '+item[key].replace('\r','').replace('\n','\n    ')+'\n'
            call(github,gh,{'title':'['+item['project']+'] '+item['summary'].replace('@','＠'),'body':body,'labels':['bug']})
        call(endpoint+'/sync',sync,{'ack':row['id']})

if __name__=='__main__':
    publish()
