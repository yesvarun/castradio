import re,os,json,urllib.request,urllib.parse,posixpath,time
S="rollerr machinet shivir sukoonmeditate malwa-news watvch satsangosho splitter123 hammu noost khabaro khbari gaddip townd sheh ponsa konsa osho-harman 20-minute-osho".split()
EXT=r'html?|js|mjs|css|json|webmanifest|png|jpe?g|svg|webp|gif|ico|mp3|m4a|ogg|wav|woff2?|ttf|otf|wasm|txt|xml|pdf|csv|webm|mp4|geojson'
EX="manifest.json manifest.webmanifest site.webmanifest sw.js service-worker.js icon-192.png icon-512.png icon.svg favicon.ico apple-touch-icon.png robots.txt _redirects _headers netlify.toml".split()
def get(u):
    for i in range(3):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60); return r.status,r.headers.get('content-type',''),r.read(),dict(r.headers)
        except urllib.error.HTTPError as e: return e.code,'',b'',{}
        except Exception as e: time.sleep(3); err=e
    return 0,str(err),b'',{}
rep={}
for s in S:
    base=f'https://{s}.netlify.app/'; seen=set(); q=['']+EX; out={}
    st,ct,idx,h=get(base)
    while q and len(seen)<600:
        p=q.pop(0)
        if p in seen: continue
        seen.add(p)
        st,ct,b,h=get(base+urllib.parse.quote(p)) if p else (st,ct,idx,h)
        if p in EX and st!=200: continue
        fallback=(p and b==idx) or ('html' in ct and p and not re.search(r'\.html?$',p))
        out[p or 'index.html']=[st,ct,len(b),'fallback' if fallback else '']
        if st!=200 or fallback: continue
        fp=f'sites/{s}/'+(p or 'index.html'); os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'wb').write(b)
        if re.search(r'html|javascript|json|css|manifest|xml',ct):
            t=b.decode('utf8','replace'); d=posixpath.dirname(p)
            for m in re.findall(r'''["'`(=]\s*((?!https?:|//|data:|blob:|#)[\w./%@ -]+?\.(?:%s))(?:\?[^"'`)]*)?["'`)\s>]'''%EXT,t):
                n=posixpath.normpath(m.lstrip('/') if m.startswith('/') else posixpath.join(d,m))
                if not n.startswith('..') and len(n)<150 and n not in seen: q.append(n)
    rep[s]=out
json.dump(rep,open('sites/report.json','w'),indent=1)
