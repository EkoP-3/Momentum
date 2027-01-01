"""Kanalların son 90 uzun videosunu kendi ortancasına göre sıralar: python3 uzun_tutanlar.py <yt-dlp yolu> @kanal ..."""
import subprocess,sys,statistics
from concurrent.futures import ThreadPoolExecutor
def go(c):
    o=subprocess.run([sys.argv[1],'--flat-playlist','--playlist-end','90','--no-warnings','--print','%(view_count)s|%(duration)s|%(title)s',f'https://www.youtube.com/{c}/videos'],capture_output=True,text=True,timeout=80)
    r=[]
    for l in o.stdout.splitlines():
        a,b,t=l.split('|',2)
        if a.isdigit() and b.replace('.','').isdigit(): r.append((int(a),float(b),t))
    return c,r,o.stderr[:120]
for c,v,e in ThreadPoolExecutor(4).map(go,sys.argv[2:]):
    if len(v)<8: print('\n',c,len(v),e); continue
    md=statistics.median(x[0] for x in v); print(f'\n{c} n={len(v)} ortanca {md:,.0f} süre ort. {statistics.median(x[1] for x in v)/60:.0f} dk')
    for a,b,t in sorted(v,reverse=True)[:8]: print(f'  {a/md:4.1f}x {a/1e6:6.2f}M {b/60:4.0f}dk {t[:90]}')
