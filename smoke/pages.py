import json,os
from playwright.sync_api import sync_playwright
A="osho-music osho-meditations reel-and-right flyer-splitter bathinda-radar bathinda-beacon bathinda-beacon-2 pul-trains wayfarer wayfarer-2 wayfarer-3 wayfarer-4".split()
os.makedirs('out',exist_ok=True); R={}
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':800})
    g=c.new_page(); g.goto('https://yesvarun.github.io/kosh/'); g.wait_for_timeout(3000); g.evaluate("caches.open('canary-lekh')")
    for a in A:
        g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)[:150])); g.on('response',lambda r:e.append(f'{r.status} {r.url[:110]}') if r.status>=400 else None)
        r=g.goto(f'https://yesvarun.github.io/{a}/'); g.wait_for_timeout(7000); g.screenshot(path=f'out/p-{a}.png')
        R[a]=dict(status=r.status,title=g.title(),text=g.inner_text('body')[:120],errors=e[:6]); g.close()
    g=c.new_page(); g.goto('https://yesvarun.github.io/osho-music/'); g.wait_for_timeout(2000)
    R['caches']=g.evaluate("caches.keys()"); R['sw']=g.evaluate("navigator.serviceWorker.getRegistrations().then(r=>r.map(x=>x.scope))")
json.dump(R,open('out/pages.json','w'),indent=1,ensure_ascii=False)
