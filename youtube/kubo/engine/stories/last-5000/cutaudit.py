"""Kesme denetimi: her 3B->3B kesmede bakilan karakterin ekrandaki yeri ne kadar zipliyor, ikili sag-sol yer degistiriyor mu, olcek degisiyor mu."""
import json,math,os,re,sys
HERE=os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0,HERE)
import shots
BK=os.environ['T3']+'/bk/%s/bake.json'
def proj(c,p,asp=16/9):
    P,T=c['pos'],c['target']; f=[T[i]-P[i] for i in range(3)]; L=math.sqrt(sum(v*v for v in f)); f=[v/L for v in f]
    r=[f[1],-f[0],0]; l=math.hypot(*r[:2]) or 1; r=[v/l for v in r]; u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]]
    d=[p[i]-P[i] for i in range(3)]; z=sum(d[i]*f[i] for i in range(3))
    if z<.2: return None
    k=1/math.tan(math.radians(c['fov'])/2)   # fov yatay
    return .5+.5*k*sum(d[i]*r[i] for i in range(3))/z, .5-.5*k*asp*sum(d[i]*u[i] for i in range(3))/z, z
def info(n,i):
    b=json.load(open(BK%n)); F=b['frames'][i]; o={}
    for a,v in F['actors'].items():
        q=proj(F['cam'],[v['loc'][0],v['loc'][1],v['loc'][2]+4.4])
        if q and -.05<q[0]<1.05 and -.05<q[1]<1.05: o[a]=q
    return o
bad=[]
O=shots.ORDER
for a,b in zip(O,O[1:]):
    if a[0]=='p' or b[0]=='p' or not(os.path.exists(BK%a) and os.path.exists(BK%b)): continue
    A,B=info(a,-1),info(b,0); same=shots.ZONE[a[0]]==shots.ZONE[b[0]]
    main=lambda D:min((k for k in D if not k.startswith(('e','w'))),key=lambda k:abs(D[k][0]-.5)*6+D[k][2]*.1,default=None)
    mb=main(B); ma=mb if mb in A else main(A)
    j=math.hypot(A[ma][0]-B[mb][0],(A[ma][1]-B[mb][1])*.56) if ma and mb else None
    fl=[]
    if same:
        C=[k for k in A if k in B and not k.startswith(('e','w'))]
        for i,x in enumerate(C):
            for y in C[i+1:]:
                if (A[x][0]-A[y][0])*(B[x][0]-B[y][0])<0 and min(abs(A[x][0]-A[y][0]),abs(B[x][0]-B[y][0]))>.08: fl.append(x+y)
    bad.append((j if j is not None else -1,a,b,ma,mb,same,fl, round(A[ma][2]/B[mb][2],2) if j is not None else 0))
J=sorted(x[0] for x in bad if x[0]>=0); print('kesme',len(bad),'ortanca',round(J[len(J)//2],3),'>.25:',sum(v>.25 for v in J))
for x in sorted(bad,key=lambda x:-x[0])[:24]: print('%.2f %s>%s %s>%s %s %s olcek%.2f'%x)
print('YER DEGISEN',[(x[1],x[2],x[6]) for x in bad if x[6]])
print('SICRAMA (ayni kisi, olcek ~ayni, yer ~ayni)',[(x[1],x[2]) for x in bad if x[5] and x[3]==x[4] and 0<=x[0]<.05 and .88<x[7]<1.13])

if 'write' in sys.argv:   # NOMATCH=1 ile pisirilmis sahnelerden: gecissiz, ayni mekandaki buyuk ziplamalar icin acilis kaydirmasi
    TRN=set(re.findall(r'"(\w+)": \("\w+", \.?\d',open(HERE+'/compose.py').read())); M={}
    for j,a,b,ma,mb,same,fl,o in bad:
        if same and j>.18 and b not in TRN:
            A,B=info(a,-1)[ma],info(b,0)[mb]; d=(A[0]-B[0],A[1]-B[1]); k=min(.26,j-.1)/j; M[b]=[round(d[0]*k,3),round(d[1]*k,3)]
    [M.pop(n,0) for n in ('d_no1','d_some')]; 'i_no' in M and M.update(i_no=[.08,-.07])   # setin disi gorunuyordu
    json.dump(M,open(HERE+'/match.json','w')); print('match',len(M),M)
