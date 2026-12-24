import json,os,time,urllib.request,urllib.parse
os.makedirs('out',exist_ok=True); R={}; H={'user-agent':'TimeMachine/1.0 (https://machinet.netlify.app)','accept':'application/json'}
def get(u,data=None,t=60):
    t0=time.time()
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,data=data,headers=H),timeout=t).read()),round(time.time()-t0,1)
    except Exception as e: return {'err':str(e)},round(time.time()-t0,1)
CL='Q22698 Q22746 Q1107656 Q167346 Q11707 Q30022 Q212198 Q24354 Q33506 Q207694 Q17431399 Q43501 Q27686 Q330284 Q216107 Q483110 Q194195 Q55488 Q18543139 Q57831 Q1785071 Q16560 Q842402 Q32815 Q16970 Q174782 Q7075 Q11315 Q1060829 Q4989906 Q1329623 Q153562 Q751876 Q570116 Q839954'
for k,(la,lo) in {'Bathinda':(30.21,74.95),'Ludhiana':(30.90,75.86),'Amritsar':(31.63,74.87),'Patiala':(30.34,76.39),'London':(51.51,-.12),'Mumbai':(18.95,72.83)}.items():
    q='''SELECT ?i ?iLabel ?tLabel (MIN(YEAR(?o)) AS ?a) (MIN(YEAR(?c)) AS ?z) (SAMPLE(?ad) AS ?d) ?n WHERE { VALUES ?t { %s } SERVICE wikibase:around { ?i wdt:P625 ?loc. bd:serviceParam wikibase:center "Point(%s %s)"^^geo:wktLiteral; wikibase:radius "10". } ?i wdt:P31 ?t; wikibase:sitelinks ?n; wdt:P1619|wdt:P571 ?o. OPTIONAL{?i wdt:P576|wdt:P3999 ?c} OPTIONAL{?i wdt:P6375 ?ad} SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } } GROUP BY ?i ?iLabel ?tLabel ?n ORDER BY DESC(?n) LIMIT 80'''%(' '.join('wd:'+c for c in CL.split()),lo,la)
    j,s=get('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q))
    R['wd '+k]=[s,j.get('err') or [[b.get(x,{}).get('value','') for x in('iLabel','tLabel','a','z','d')] for b in j['results']['bindings']]]; time.sleep(3)
for k,(la,lo,r) in {'Rampura':(30.273,75.24,.035),'Bathinda':(30.21,74.945,.05)}.items():
    L=[]
    for w in ('restaurant','cafe','fast food','park','garden','mall','sweets','bakery','library','stadium','marketplace','market','temple','gurdwara','mandir','cinema','bus station','railway station','bazar','chowk','dharamshala','hotel','road','college','club','museum','lake'):
        j,s=get('https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(dict(q=w,format='jsonv2',addressdetails=1,limit=20,bounded=1,viewbox=f'{lo-r},{la+r},{lo+r},{la-r}',**{'accept-language':'en'})))
        for o in (j if isinstance(j,list) else []):
            a=o['address']; L.append(json.dumps([w,o['name'],o['category']+'='+o['type'],a.get('road',''),a.get('suburb') or a.get('neighbourhood',''),o['lat'][:7],o['lon'][:7]],ensure_ascii=False))
        if not isinstance(j,list): L.append(w+' '+str(j))
        time.sleep(1.2)
    R['nom '+k]=[0,sorted(set(L))]
    for host in ('https://overpass.kumi.systems/api/interpreter','https://overpass.private.coffee/api/interpreter','https://overpass-api.de/api/interpreter'):
        j,s=get(host,urllib.parse.urlencode({'data':f'[out:json][timeout:50];nwr({la-r},{lo-r},{la+r},{lo+r})[name][~"^(amenity|leisure|tourism|shop|historic|railway)$"~"."];out center tags 600;'}).encode(),70)
        if 'err' not in j: break
    R['osm '+k]=[s,j.get('err') or sorted({json.dumps([e['tags'].get('name:en') or e['tags']['name'],next((a+'='+e['tags'][a] for a in('amenity','leisure','tourism','shop','historic','railway') if a in e['tags']),''),e['tags'].get('addr:street',''),round(e.get('lat') or e['center']['lat'],4),round(e.get('lon') or e['center']['lon'],4)],ensure_ascii=False) for e in j['elements']})]
json.dump(R,open('out/probe.json','w'),indent=0,ensure_ascii=False)
