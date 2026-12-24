import json,os,time,urllib.request,urllib.error,urllib.parse
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True); R={}; U='https://machinet.netlify.app/'
for i in range(20):
    if '(upload|thumb)' in urllib.request.urlopen(U).read().decode(): break
    time.sleep(8)
time.sleep(8)
def more(d,m,y,part='more',v=1,**k):
    q=urllib.parse.urlencode({**dict(d=d,m=m,y=y,n='Rampura Phul',t='Bathinda',s='Punjab',c='India',cc='in',part=part,v=v),**k}); t0=time.time()
    try:
        r=urllib.request.urlopen(U+'api/page?'+q,timeout=70); return [round(time.time()-t0,1),r.status,r.headers.get('x-page-by'),r.headers.get('x-notes'),json.loads(r.read())]
    except urllib.error.HTTPError as e: return [round(time.time()-t0,1),e.code,'','',e.read().decode()[:200]]
time.sleep(45)
for a in ((15,8,1975),(1,11,1955),(5,3,1938),(15,8,1995),(20,6,1927),(10,12,2026),(9,9,1987),(2,2,2016),(6,6,1992),(8,10,1968)): R['-'.join(map(str,a))]=more(*a,ll='30.3,75.2'); time.sleep(5)
R['London 1936']=more(5,5,1936,n='London',t='',s='England',c='United Kingdom',cc='gb',ll='51.5,-0.1'); time.sleep(5)
R['Kolkata 1970']=more(5,5,1970,n='Kolkata',t='',s='West Bengal',c='India',cc='in',ll='22.6,88.4')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)))
    g.goto(U); g.wait_for_timeout(1500); g.evaluate("dials.d_yr.set(1981)"); t=time.time(); g.click('#go'); g.wait_for_function("!document.getElementById('go').disabled",timeout=90000); a=round(time.time()-t,1)
    try: g.wait_for_function("!document.getElementById('moreBox').hidden",timeout=80000)
    except Exception: pass
    g.wait_for_timeout(4000); R['browser 1981']=[a,round(time.time()-t,1),g.inner_text('#status'),g.inner_text('#moreWait'),g.inner_text('#cineBox'),g.evaluate("(document.querySelector('.poster')||{}).naturalWidth||0"),e]; g.wait_for_timeout(1000); (g.locator('.cine').screenshot(path='out/c.png') if g.query_selector('.cine') else 0, g.locator('#paper').screenshot(path='out/p.png')) if g.is_visible('#paper') else g.screenshot(path='out/p.png')
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
# run 3
