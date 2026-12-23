import json,os,time
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True); R={}; time.sleep(75)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':800},geolocation={'latitude':30.2745,'longitude':75.2397},permissions=['geolocation'])
    for i,u in enumerate(['rajmarg-','wayfarer','wayfarer-2']):
        g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)[:200])); T={}
        g.on('response',lambda r:T.__setitem__(r.url.split('/')[2]+' '+str(r.status),T.get(r.url.split('/')[2]+' '+str(r.status),0)+1) if '.png' in r.url else None)
        g.goto(f'https://yesvarun.github.io/{u}/'); g.wait_for_timeout(2500)
        if i: g.get_by_text('Begin journey').first.click(); g.wait_for_timeout(9000)
        else: g.wait_for_timeout(4000)
        if u=='wayfarer-2':
            try: g.get_by_text('Map').last.click(timeout=3000); g.wait_for_timeout(5000)
            except Exception as x: e.append('map btn '+str(x)[:80])
        g.screenshot(path=f'out/{i}.png'); R[u]=[T,e]
json.dump(R,open('out/r.json','w'),indent=1)
