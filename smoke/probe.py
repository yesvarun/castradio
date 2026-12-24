import json,time,urllib.request,urllib.parse,os,hashlib
time.sleep(60); R=[]
def g(**k):
    q=urllib.parse.urlencode({**dict(d=5,m=5,t='',part='life',v=1),**k}); t=time.time()
    try:
        r=urllib.request.urlopen('https://machinet.netlify.app/api/page/'+hashlib.md5(q.encode()).hexdigest()+'?'+q,timeout=70); l=json.loads(r.read())['life']
        R.append([k['n'],k['y'],round(time.time()-t,1),r.headers.get('x-page-by'),l['name'],[x['name'] for z in l['day'] for x in z.get('places',[])]])
    except Exception as e: R.append([str(k),str(e)])
    time.sleep(5)
for y in (1936,1978,2010): g(n='London',s='England',c='United Kingdom',cc='gb',ll='51.5,-0.1',y=y)
g(n='New York',s='New York',c='United States',cc='us',ll='40.7,-74.0',y=1955); g(n='Amritsar',t='Amritsar',s='Punjab',c='India',cc='in',ll='31.6,74.9',y=1965); g(n='Barnala',t='Barnala',s='Punjab',c='India',cc='in',ll='30.4,75.5',y=1990)
os.makedirs('out',exist_ok=True); json.dump(R,open('out/probe.json','w'),indent=1,ensure_ascii=False)
