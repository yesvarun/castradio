import json,os,time
from playwright.sync_api import sync_playwright
os.makedirs('out',exist_ok=True); R={}; time.sleep(75)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':390,'height':800})
    g=c.new_page(); g.goto('https://yesvarun.github.io/osho-music/'); g.wait_for_timeout(2500); g.evaluate("caches.open('canary-lekh')"); g.close()
    g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)[:200])); g.on('response',lambda r:e.append(f'{r.status} {r.url[:120]}') if r.status>=400 else None)
    g.goto('https://yesvarun.github.io/dhyan-shivir/'); g.wait_for_timeout(6000); g.screenshot(path='out/1.png')
    R['shivir']=[g.title(),g.inner_text('body')[:300]]
    R['voice']=g.evaluate("""async()=>{let said=[];const o=speechSynthesis.speak.bind(speechSynthesis);speechSynthesis.speak=u=>{said.push(u.text.slice(0,40)+'|'+u.lang);setTimeout(()=>u.onend&&u.onend({}),50)};await Promise.race([speak('नमस्ते, ध्यान शुरू करते हैं।'),new Promise(r=>setTimeout(r,4000))]);return said}""")
    R['caches']=g.evaluate("caches.keys()"); R['e1']=e[:6]
    g=c.new_page(); e=[]; g.on('pageerror',lambda x:e.append(str(x)[:200]))
    g.goto('https://yesvarun.github.io/rajmarg-/'); g.wait_for_timeout(2500); R['ver']=g.inner_text('#ver') if g.query_selector('#ver') else None
    s=g.query_selector_all('select')[0]; s.select_option(label='Punjab'); g.wait_for_timeout(75000); g.screenshot(path='out/2.png'); R['raj']=g.inner_text('body')[-700:]; R['dbg']=g.evaluate("DBG.join('\\n')"); R['e2']=e
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
