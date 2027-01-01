"""Google Trends karşılaştırması: python3 trends.py youtube "scams" "free trial" ... (en çok 5 terim; web araması için ilk değer web). Hızlı sorulunca 429 verir, sorgular arasında 20 sn bekle. Değerler 0-100 göreli ilgidir, arama sayısı değildir. Çerez dosyasını (ck) çalışılan klasöre yazar."""
import json,subprocess,urllib.parse as U,time,sys,statistics as st
B='https://trends.google.com/trends'
def get(u):
    for w in (0,8,20):
        time.sleep(w+1); r=subprocess.run(['curl','-s','-m','25','-L','-b','ck','-c','ck','-H','Accept-Language: en-US','-w','\n%{http_code}',u],capture_output=True,text=True).stdout.rsplit('\n',1)
        if r[1]=='200': return r[0]
        print('  http',r[1],flush=True)
        if r[1]!='429': return None
def explore(terms,prop,geo='',t='today 5-y'):
    q=json.dumps({'comparisonItem':[{'keyword':k,'geo':geo,'time':t} for k in terms],'category':0,'property':prop})
    b=get(f'{B}/api/explore?'+U.urlencode({'hl':'en-US','tz':'0','req':q}))
    return json.loads(b[b.index('{'):])['widgets'] if b else []
def wid(w,path):
    b=get(f'{B}/api/widgetdata/{path}?'+U.urlencode({'hl':'en-US','tz':'0','req':json.dumps(w['request']),'token':w['token']})); return json.loads(b[b.index('{'):])['default'] if b else None
def compare(terms,prop):
    W=explore(terms,prop)
    for w in W:
        if w['id']=='TIMESERIES':
            d=wid(w,'multiline')
            if not d: return
            v=[x['value'] for x in d['timelineData']]
            for i,k in enumerate(terms):
                s=[x[i] for x in v]; print(f'  {k:28s} 5y {st.mean(s):5.1f}  first-year {st.mean(s[:52]):5.1f}  last-year {st.mean(s[-52:]):5.1f}  last-3-months {st.mean(s[-13:]):5.1f}',flush=True)
    return W
def related(term,prop,t='today 12-m'):
    for w in explore([term],prop,t=t):
        if w['id']=='RELATED_QUERIES':
            d=wid(w,'relatedsearches')
            if d:
                for n,l in zip(('top','rising'),d['rankedList']): print('  ',n,':',', '.join(f"{x['query']} {x['formattedValue']}" for x in l['rankedKeyword'][:12]),flush=True)
if __name__ == '__main__':
    compare(sys.argv[2:7], '' if sys.argv[1] == 'web' else sys.argv[1])
