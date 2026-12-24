import json,urllib.request,urllib.parse,os,time,re
os.makedirs('out',exist_ok=True); R={}
def w(**k):
    q=dict(action='query',format='json',formatversion='2',prop='extracts',explaintext='1',redirects='1'); q.update(k)
    try:
        r=urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(q),headers={'user-agent':'TimeMachine/1.0 (https://machinet.netlify.app)'}),timeout=20); return json.loads(r.read())
    except Exception as e: return {'err':str(e)}
S=['incategory:"1955 films" incategory:"1950s Hindi-language films"','incategory:"1954 films" incategory:"1950s Hindi-language films"','incategory:"1995 films" incategory:"1990s Hindi-language films"','incategory:"1994 films" incategory:"1990s Hindi-language films"','incategory:"1975 films" incategory:"1970s Hindi-language films"','incategory:"1937 films" incategory:"1930s Hindi-language films"','incategory:"1994 films" incategory:"Punjabi-language Indian films"','incategory:"1955 films" incategory:"Punjabi-language Indian films"','incategory:"1980 films" incategory:"1980s Hindi-language films"','incategory:"1925 films" India','incategory:"1987 Indian television series debuts"']
for s in S:
    t=time.time(); j=w(generator='search',gsrsearch=s,gsrlimit='8',gsrnamespace='0',gsrsort='incoming_links_desc',exintro='1',exlimit='max',exchars='1200')
    R[s]=[round(time.time()-t,2),j.get('err') or j.get('error') or j.get('warnings'),[(x.get('index'),x['title'],len(x.get('extract','')),re.findall(r'[^.]{0,50}releas[^.]{0,90}',x.get('extract',''))[:2]) for x in j.get('query',{}).get('pages',[])]]
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
