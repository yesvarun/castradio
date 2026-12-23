import json,os,time,urllib.request,urllib.error
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True); R={}
U='https://machinet.netlify.app/'
def api():
    try:
        r=urllib.request.urlopen(U+'api/page?d=15&m=8&y=1890&n=Rampura+Phul&t=Bathinda&s=Punjab&c=India&cc=in',timeout=70); return r.status,r.read().decode()[:200],r.headers.get('cache-status')
    except urllib.error.HTTPError as e: return e.code,e.read().decode()[:300],''
time.sleep(60)
import urllib.parse
def trip(d,m,y,n,t,st,c,cc):
    q=urllib.parse.urlencode(dict(d=d,m=m,y=y,n=n,t=t,s=st,c=c,cc=cc)); t0=time.time()
    try:
        r=urllib.request.urlopen(U+'api/page?'+q,timeout=70); b=json.loads(r.read()); return [round(time.time()-t0,1),r.status,r.headers.get('x-page-by'),b]
    except urllib.error.HTTPError as e: return [round(time.time()-t0,1),e.code,'',e.read().decode()[:200]]
H=("Rampura Phul","Bathinda","Punjab","India","in")
R['trips']={}
for a in ((15,8,1890)+H,(13,4,1919,"Amritsar","","Punjab","India","in"),(14,8,1925,"Lahore","","Punjab","Pakistan","pk"),(3,6,1984)+H,(10,12,2026)+H):
    R['trips'][f'{a[0]}-{a[1]}-{a[2]} {a[3]}']=trip(*a); time.sleep(8)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)))
    g.goto(U); g.wait_for_timeout(2000)
    for y in (1890,2026):
        g.evaluate(f"dials.d_yr.set({y})"); t=time.time(); g.click('#go'); g.wait_for_function("!document.getElementById('go').disabled",timeout=90000)
        R[y]=dict(secs=round(time.time()-t,1),status=g.inner_text('#status'),text=g.inner_text('#paper') if g.is_visible('#paper') else g.inner_text('#err')); g.wait_for_timeout(1200); g.screenshot(path=f'out/{y}.png',full_page=True)
    R['errors']=e
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
