import os,json,urllib.request as u
N=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);q=[]
 for dr,df in ((-1,-1),(-1,1),(1,-1),(1,1)):
  a=r+dr;b=f+df;q.append(a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1)
 N.append(q)
PM=[(i//4)*6+(2<=2*(i%4)+(i//4&1)<=5)+(4 if i<4 else 0) for i in range(32)]
PK=[(7-max(abs(2*(i//4)-7),abs(4*(i%4)+2*(i//4&1)-7)))//2 for i in range(32)]
T={};K=[[0,0] for _ in range(64)];H=[0]*1024;O=0;L=15000
class A(Exception):pass
def jp(s,oc,fo,pa,cp,kg,t,ou):
 j=0
 for x in (range(4) if kg else ((2,3) if t==0 else (0,1))):
  m=N[s][x]
  if m<0 or not fo>>m&1:continue
  l=N[m][x]
  if l<0 or oc>>l&1:continue
  j=1
  if not kg and (l>=28 if t==0 else l<4):ou.append((pa+(l,),cp|1<<m))
  else:jp(l,oc^(1<<s)^(1<<m)|(1<<l),fo^(1<<m),pa+(l,),cp|1<<m,kg,t,ou)
 if not j and cp:ou.append((pa,cp))
def ev(a,b,c,d):
 s=0
 for x,v,p,m in ((a,100,PM,0),(b,300,PK,0),(c,100,PM,1),(d,300,PK,1)):
  while x:
   y=x&-x;x^=y;i=y.bit_length()-1;s+=(v+p[31-i if m else i])*(1-2*m)
 n=(a|b|c|d).bit_count();return s+s*(24-n)//16
def gn(a,b,c,d,t):
 om=a if t==0 else c;ok=b if t==0 else d;fo=(c|d) if t==0 else (a|b);oc=a|b|c|d;ou=[]
 p=om|ok
 while p:
  q=p&-p;p^=q;s=q.bit_length()-1;jp(s,oc,fo,(s,),0,(ok>>s)&1,t,ou)
 if ou:return ou
 p=om|ok
 while p:
  q=p&-p;p^=q;s=q.bit_length()-1;kg=(ok>>s)&1
  for x in (range(4) if kg else ((2,3) if t==0 else (0,1))):
   l=N[s][x]
   if l>=0 and not oc>>l&1:ou.append(((s,l),0))
 return ou
def ap(a,b,c,d,t,m):
 pa,cp=m;s=pa[0];e=pa[-1]
 if t==0:
  k=b>>s&1;a&=~(1<<s);b&=~(1<<s);c&=~cp;d&=~cp
  if k or e>=28:b|=1<<e
  else:a|=1<<e
 else:
  k=d>>s&1;c&=~(1<<s);d&=~(1<<s);a&=~cp;b&=~cp
  if k or e<4:d|=1<<e
  else:c|=1<<e
 return a,b,c,d
def sc(m,t,h,z,k):
 pa,cp=m;v=cp.bit_count()*1000+(500 if cp&k else 0);e=pa[-1]
 if (t==0 and e>=28) or (t==1 and e<4):v+=60
 if m==z:v+=100000
 if m==K[h][0]:v+=500
 elif m==K[h][1]:v+=400
 return v+H[pa[0]*32+e]
def sr(a,b,c,d,t,e,f,g,h):
 global O
 O+=1
 if O>L:raise A
 of=f;og=g;k=(a,b,c,d,t);z=T.get(k)
 if z and z[0]>=e:
  if z[2]==0:return z[1]
  if z[2]==1:f=max(f,z[1])
  elif z[2]==2:g=min(g,z[1])
  if f>=g:return z[1]
 ms=gn(a,b,c,d,t)
 if not ms:return -9999+h
 if e<=0:
  cp=[m for m in ms if m[1]]
  if not cp:
   s=ev(a,b,c,d);return (s if t==0 else -s)+4
  ms=cp
 ms.sort(key=lambda m:-sc(m,t,h,z[3] if z else 0,b|d))
 bs=-99999;bv=ms[0];al=f
 for m in ms:
  na,nb,nc,nd=ap(a,b,c,d,t,m)
  s=-sr(na,nb,nc,nd,1-t,e-1,-g,-al,h+1)
  if s>bs:bs=s;bv=m
  if s>al:al=s
  if al>=g:
   if not m[1]:K[h][1]=K[h][0];K[h][0]=m;H[m[0][0]*32+m[0][-1]]+=e*e
   break
 T[k]=(e,bs,0 if of<bs<og else (1 if bs>=og else 2),bv)
 return bs
def rt(a,b,c,d,t):
 global O
 ms=gn(a,b,c,d,t)
 if len(ms)==1:return ms[0]
 bm=ms[0];O=0
 for e in range(1,13):
  try:
   v=-99999;cb=ms[0];om=sorted(ms,key=lambda m:-sc(m,t,0,0,b|d))
   if bm in om:om.remove(bm);om.insert(0,bm)
   for m in om:
    na,nb,nc,nd=ap(a,b,c,d,t,m)
    s=-sr(na,nb,nc,nd,1-t,e-1,-99999,99999,1)
    if s>v:v=s;cb=m
   bm=cb
   if abs(v)>9000:break
  except A:break
 return bm
def nm(i):
 r=i//4;return chr(97+2*(i%4)+(r&1))+str(r+1)
def pk(s,lg):
 if len(lg)==1:return lg[0]
 p=s.split();bd=p[0];t=0 if p[1]=='b' else 1
 a=b=c=d=0
 for i,ch in enumerate(bd):
  if ch=='b':a|=1<<i
  elif ch=='B':b|=1<<i
  elif ch=='w':c|=1<<i
  elif ch=='W':d|=1<<i
 try:m=rt(a,b,c,d,t)
 except Exception:return lg[0]
 r=''.join(nm(x) for x in m[0])
 return r if r in lg else lg[0]
U=os.environ['MAKEFUN_ENV_URL']
def post(p,d):
 q=u.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'})
 try:
  with u.urlopen(q,timeout=9) as r:return json.load(r)
 except Exception:return {}
er=0;cur=None
while 1:
 g=cur if cur else post('/game',{})
 if not g:
  er+=1
  if er>3:break
  cur=None;continue
 er=0
 if g.get('status')=='done':break
 if g.get('status')!='your_move':cur=None;continue
 r=post('/move',{'game':g['game'],'move':pk(g['position'],g.get('legal_moves') or [])})
 cur=r if r.get('status') in ('your_move','over') else None
