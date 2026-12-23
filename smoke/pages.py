import json,os,time,urllib.request,urllib.error
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True); R={}
U='https://machinet.netlify.app/'
def api():
    try:
        r=urllib.request.urlopen(U+'api/page?d=15&m=8&y=1890&n=Rampura+Phul&t=Bathinda&s=Punjab&c=India&cc=in',timeout=70); return r.status,r.read().decode()[:200],r.headers.get('cache-status')
    except urllib.error.HTTPError as e: return e.code,e.read().decode()[:300],''
for i in range(12):
    R['first']=api()
    if 'key missing' not in R['first'][1]: break
    time.sleep(15)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2); g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)))
    g.goto(U); g.wait_for_timeout(2000)
    for y in ((1890,) if R['first'][0]!=200 else (1890,2026)):
        g.evaluate(f"dials.d_yr.set({y})"); t=time.time(); g.click('#go'); g.wait_for_function("!document.getElementById('go').disabled",timeout=90000)
        R[y]=dict(secs=round(time.time()-t,1),status=g.inner_text('#status'),text=g.inner_text('#paper') if g.is_visible('#paper') else g.inner_text('#err')); g.wait_for_timeout(1200); g.screenshot(path=f'out/{y}.png',full_page=True)
    R['errors']=e
R['repeat']=api()
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
