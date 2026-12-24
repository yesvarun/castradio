import json,os,time,urllib.request,urllib.parse
os.makedirs('out',exist_ok=True); R={}; H={'user-agent':'TimeMachine/1.0 (https://machinet.netlify.app)','accept':'application/json'}
def get(u,data=None,t=60):
    t0=time.time()
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,data=data,headers=H),timeout=t).read()),round(time.time()-t0,1)
    except Exception as e: return {'err':str(e)},round(time.time()-t0,1)
P={'Rampura':(30.28,75.24),'Bathinda':(30.21,74.95),'Ludhiana':(30.90,75.86),'London':(51.51,-.12)}
for k,(la,lo) in P.items():
    q='''SELECT ?i ?iLabel ?tLabel ?loc ?o ?c ?ad ?links WHERE { SERVICE wikibase:around { ?i wdt:P625 ?loc. bd:serviceParam wikibase:center "Point(%s %s)"^^geo:wktLiteral; wikibase:radius "%s". } ?i wdt:P31 ?t; wdt:P571|wdt:P1619 ?o; wikibase:sitelinks ?links. OPTIONAL{?i wdt:P576|wdt:P3999 ?c} OPTIONAL{?i wdt:P6375 ?ad} SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } } ORDER BY DESC(?links) LIMIT 60'''%(lo,la,2 if k=='London' else 12)
    j,s=get('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q))
    R['wd '+k]=[s,j.get('err') or [[b.get(x,{}).get('value','') for x in('iLabel','tLabel','o','c','ad')] for b in j['results']['bindings']]]; time.sleep(3)
    j,s=get('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',formatversion=2,generator='geosearch',ggscoord='%s|%s'%(la,lo),ggsradius=10000,ggslimit=50,prop='extracts|description',exintro=1,explaintext=1,exlimit='max',exchars=400)))
    R['wp '+k]=[s,j.get('err') or [[x['title'],x.get('description',''),x.get('extract','')[:300]] for x in j.get('query',{}).get('pages',[])]]; time.sleep(2)
    if k=='London': continue
    q='''[out:json][timeout:40];(nwr(around:6000,%s,%s)[name][amenity~"^(restaurant|cafe|fast_food|cinema|theatre|marketplace|library|place_of_worship|college)$"];nwr(around:6000,%s,%s)[name][leisure~"^(park|stadium|garden|sports_centre)$"];nwr(around:6000,%s,%s)[name][tourism~"^(attraction|museum|zoo|hotel)$"];nwr(around:6000,%s,%s)[name][shop~"^(mall|sweets|confectionery)$"];nwr(around:6000,%s,%s)[name][historic];nwr(around:6000,%s,%s)[name][railway=station];way(around:3000,%s,%s)[name][highway];);out center tags;'''%((la,lo)*7)
    for host in ('https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter'):
        j,s=get(host,urllib.parse.urlencode({'data':q}).encode(),90)
        if 'err' not in j: break
    R['osm '+k]=[s,j.get('err') or sorted({json.dumps([e['tags'].get('name:en') or e['tags']['name'],next((a+'='+e['tags'][a] for a in('amenity','leisure','tourism','shop','historic','railway','highway') if a in e['tags']),''),e['tags'].get('addr:street',''),e['tags'].get('addr:full',''),e['tags'].get('start_date',''),round(e.get('lat') or e['center']['lat'],4),round(e.get('lon') or e['center']['lon'],4)],ensure_ascii=False) for e in j['elements']})]
json.dump(R,open('out/probe.json','w'),indent=0,ensure_ascii=False)
