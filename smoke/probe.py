import json,time,urllib.request,urllib.parse,os
R=[]
def g(**k):
    q=urllib.parse.urlencode({**dict(n='Rampura Phul',t='Bathinda',s='Punjab',c='India',cc='in',ll='30.3,75.2',part='life'),**k}); t=time.time()
    try:
        r=urllib.request.urlopen('https://machinet.netlify.app/api/page?'+q,timeout=70); b=json.loads(r.read()); l=b['life']
        R.append([k,round(time.time()-t,1),dict(r.headers).get('Cache-Status'),r.headers.get('Age'),r.headers.get('x-page-by'),r.headers.get('Netlify-Vary'),l['name'],l['age'],l['work'],l['day'][0].get('price')])
    except Exception as e: R.append([k,str(e)])
for v in (2,2,3): g(d=15,m=8,y=1981,v=v); time.sleep(3)
g(d=4,m=1,y=1902,v=1); g(d=15,m=8,y=1981,v=2); g(d=6,m=9,y=1981,v=2)
os.makedirs('out',exist_ok=True); json.dump(R,open('out/probe.json','w'),indent=1)
