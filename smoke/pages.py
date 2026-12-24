import hashlib,json,os,time,urllib.request,urllib.error,urllib.parse
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True); R={}; U='https://machinet.netlify.app/'
for i in range(20):
    if 'tripKey' in urllib.request.urlopen(U).read().decode(): break
    time.sleep(8)
time.sleep(8)
def more(d,m,y,part='more',v=1,**k):
    q=urllib.parse.urlencode({**dict(d=d,m=m,y=y,n='Rampura Phul',t='Bathinda',s='Punjab',c='India',cc='in',part=part,v=v),**k}); t0=time.time()
    try:
        r=urllib.request.urlopen(U+'api/page/'+hashlib.md5(q.encode()).hexdigest()+'?'+q,timeout=70); return [round(time.time()-t0,1),r.status,r.headers.get('x-page-by'),r.headers.get('x-notes'),json.loads(r.read())]
    except urllib.error.HTTPError as e: return [round(time.time()-t0,1),e.code,'','',e.read().decode()[:200]]
time.sleep(45)
for a in ((15,8,1981),(6,6,1992)): R['-'.join(map(str,a))]=more(*a,ll='30.3,75.2'); time.sleep(5)
import concurrent.futures as cf
with cf.ThreadPoolExecutor(4) as ex:   # four different trips in the same second must give four different men
    f={k:ex.submit(more,*k[:3],part='life',v=k[3],ll='30.3,75.2') for k in ((15,8,1981,2),(23,3,1902,2),(1,1,1950,1),(9,9,2015,1))}
    for k,x in f.items(): R['same second '+str(k)]=x.result()
time.sleep(5)
R['life v2 1981']=more(15,8,1981,part='life',v=2,ll='30.3,75.2'); time.sleep(5)
R['Chandigarh 2023']=more(5,5,2023,n='Chandigarh',t='',s='Chandigarh',c='India',cc='in',ll='30.7,76.8',part='life'); time.sleep(5)
R['London 1936']=more(5,5,1936,n='London',t='',s='England',c='United Kingdom',cc='gb',ll='51.5,-0.1'); time.sleep(5)
R['Kolkata 1970']=more(5,5,1970,n='Kolkata',t='',s='West Bengal',c='India',cc='in',ll='22.6,88.4')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)))
    g.goto(U); g.wait_for_timeout(1500); g.evaluate("dials.d_yr.set(1981)"); t=time.time(); g.click('#go'); g.wait_for_function("!document.getElementById('go').disabled",timeout=90000); a=round(time.time()-t,1)
    try: g.wait_for_function("!document.getElementById('moreBox').hidden",timeout=80000)
    except Exception: pass
    g.wait_for_timeout(4000); g.wait_for_timeout(1500); g.locator('#lifeBox').screenshot(path='out/l.png'); R['pins']=g.eval_on_selector_all('.pin','l=>l.map(x=>x.innerText+" => "+x.href)'); R['browser 1981']=[a,round(time.time()-t,1),g.inner_text('#status'),g.inner_text('#moreWait'),g.inner_text('#cineBox'),g.evaluate("(document.querySelector('.poster')||{}).naturalWidth||0"),e]; g.wait_for_timeout(1000); (g.locator('.cine').screenshot(path='out/c.png') if g.query_selector('.cine') else 0, g.locator('#paper').screenshot(path='out/p.png')) if g.is_visible('#paper') else g.screenshot(path='out/p.png')
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
# run 3
