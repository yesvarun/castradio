import json,urllib.request,urllib.parse,os,time,re
os.makedirs('out',exist_ok=True); R={}
def w(**k):
    q=dict(action='query',format='json',formatversion='2',prop='extracts',explaintext='1',redirects='1'); q.update(k)
    try:
        r=urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(q),headers={'user-agent':'TimeMachine/1.0 (https://machinet.netlify.app)'}),timeout=20); return json.loads(r.read())
    except Exception as e: return {'err':str(e)}

j=w(prop='categories',titles='Shree 420|Sholay|Dilwale Dulhania Le Jayenge|Nadiya Ke Paar|Jai Santoshi Maa|Kismet (1943 film)|Chann Pardesi',cllimit='max')
R['cats']={x['title']:[c['title'][9:] for c in x.get('categories',[]) if re.search('film',c['title'])] for x in j['query']['pages']}
R['cont']=j.get('continue')
for s in ['incategory:"1955 films" incategory:"Hindi-language films"','incategory:"1955 films" incategory:"1955 Indian films"','incategory:"1955 films" hastemplate:"Infobox film" Hindi','incategory:"1995 films" insource:/language *= *Hindi/','incategory:"1955 films" incategory:"Indian black-and-white films"','incategory:"1995 films" incategory:"1995 Indian films"']:
    j=w(generator='search',gsrsearch=s,gsrlimit='8',gsrnamespace='0',gsrsort='incoming_links_desc',exintro='1',exlimit='max',exchars='300'); R[s]=[str(j.get('error') or j.get('warnings')),[(x['title'],x.get('extract','')[:150]) for x in j.get('query',{}).get('pages',[])]]
j=w(titles='Dilwale Dulhania Le Jayenge',exchars='1200',exintro='1'); R['ddlj']=j['query']['pages'][0]['extract']
j=w(titles='Shree 420',exchars='1200',exintro='1'); R['s420']=j['query']['pages'][0]['extract']
json.dump(R,open('out/r.json','w'),indent=1,ensure_ascii=False)
