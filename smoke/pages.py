import json,os,time
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True); R={}
U='https://machinet.netlify.app/'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,geolocation={'latitude':30.2745,'longitude':75.2397},permissions=['geolocation'])
    g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)))
    for i in range(20):
        g.goto(U)
        if g.query_selector('#locNow'): break
        time.sleep(10)
    R['deployed']=bool(g.query_selector('#locNow')); g.wait_for_timeout(2000); g.screenshot(path='out/a.png')
    for q in ('Rampura Phul','Mehraj Bathinda','Amritsar'):
        g.fill('#locQ',q); g.click('#locGo'); g.wait_for_timeout(4000); R[q]=[g.inner_text('#locHits'),g.inner_text('#locMsg')]
    g.click('#locGps'); g.wait_for_timeout(4000); R['gps']=[g.inner_text('#locNow'),g.inner_text('#locMsg')]
    g.evaluate("setPlace(HOME)"); g.evaluate("dials.d_yr.set(1890)"); t=time.time(); g.click('#go')
    g.wait_for_function("!document.getElementById('go').disabled",timeout=120000); R['secs']=round(time.time()-t,1); R['status']=g.inner_text('#status')
    R['paper']=g.inner_text('#paper') if g.is_visible('#paper') else g.inner_text('#err'); g.wait_for_timeout(1500); g.screenshot(path='out/b.png',full_page=True); R['errors']=e
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
