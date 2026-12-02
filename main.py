import os,json,time,urllib.request as R
A=[[0]*32 for _ in range(4)];J=[[0]*32 for _ in range(4)];P=[0]*32;Q=[0]*32;Y=['']*32
D=((4,3,-4,-5),(5,4,-3,-4));S=(1,1,-1,-1)
for i in range(32):
 r=i>>2;f=2*(i&3)+(r&1);g=2*(2<=f<=5);Y[i]=chr(97+f)+str(r+1)
 for d in range(4):
  j=i+D[r&1][d]
  if 0<=j<32 and (j>>2)-r==S[d]:
   A[d][i]=1<<j;k=j+D[1-(r&1)][d]
   if 0<=k<32 and (k>>2)-r==2*S[d] and abs((k&3)-(i&3))==1:J[d][i]=1<<k
 P[i]=5*r+g+6*(r==0)
 Q[i]=g+(2<=r<=5)
T={};C=0;Z=lambda m:-m[5]
class E(Exception):pass
def jp(sd,q,k,cp,pt,oc,em,ok,out):
 f=0
 for d in ((0,1,2,3) if k else (0,1) if sd==0 else (2,3)):
  o=A[d][q]
  if o&em:
   l=J[d][q]
   if l and not l&oc:
    n=l.bit_length()-1
    if not k and (n>=28 if sd==0 else n<4):out.append((pt[0],n,cp|o,1,pt+(n,),100*(10+(cp|o).bit_count())))
    else:jp(sd,n,k,cp|o,pt+(n,),oc^o,em^o,ok,out)
    f=1
 if not f and cp:out.append((pt[0],q,cp,0,pt,100*(10+cp.bit_count())))
def qm(p,ds,sd,oc,pm,pr,out):
 while p:
  b=p&-p;p^=b;q=b.bit_length()-1
  for d in ds:
   t=A[d][q]
   if t and not t&oc:
    n=t.bit_length()-1;out.append((q,n,0,pr and (n>=28 if sd==0 else n<4),(q,n),pm[n if sd==0 else 31-n]))
def gn(mn,kg,om,ok,sd):
 em=om|ok;oc=mn|kg|em;out=[];p=mn|kg
 while p:
  b=p&-p;p^=b;q=b.bit_length()-1;jp(sd,q,1 if b&kg else 0,0,(q,),oc^b,em,ok,out)
 if out:return out,1
 qm(mn,(0,1) if sd==0 else (2,3),sd,oc,P,1,out)
 qm(kg,range(4),sd,oc,Q,0,out)
 return out,0
def ap(mn,kg,om,ok,sd,s,m):
 f,t,c,p,_,_=m;B=1<<f;W=1<<t;v=0;x=c
 while x:
  b=x&-x;x^=b;j=b.bit_length()-1;h=j if sd else 31-j;v+=(175+Q[h]) if b&ok else (100+P[h])
 s+=v if sd==0 else -v
 if B&kg:kg^=B;kg|=W;d=Q[t]-Q[f] if sd==0 else Q[31-f]-Q[31-t]
 elif p:mn^=B;kg|=W;d=175+Q[t]-100-P[f] if sd==0 else 100+P[31-f]-175-Q[31-t]
 else:mn^=B;mn|=W;d=P[t]-P[f] if sd==0 else P[31-f]-P[31-t]
 return om&~c,ok&~c,mn,kg,1-sd,s+d
def qs(mn,kg,om,ok,sd,s,al,be,pl):
 global N;N+=1
 if N>L:raise E
 mv,cp=gn(mn,kg,om,ok,sd)
 if not mv:return -99999+pl
 if not cp:
  v=s if sd==0 else -s;n=(mn|kg|om|ok).bit_count()
  return v+v//8 if n<=10 else v
 mv.sort(key=Z)
 for m in mv:
  v=-qs(*ap(mn,kg,om,ok,sd,s,m),-be,-al,pl+1)
  if v>=be:return v
  if v>al:al=v
 return al
def sr(mn,kg,om,ok,sd,s,d,al,be,pl):
 global N;N+=1
 if N>L:raise E
 k=mn|kg<<32|om<<64|ok<<96|sd<<128;e=T.get(k)
 if e and e[0]>=d and (e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=al):return e[1]
 if d<=0:return qs(mn,kg,om,ok,sd,s,al,be,pl)
 mv,cp=gn(mn,kg,om,ok,sd)
 if not mv:return -99999+pl
 mv.sort(key=Z)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 a0=al;bv=-10**9;bm=None
 for m in mv:
  v=-sr(*ap(mn,kg,om,ok,sd,s,m),d-1,-be,-al,pl+1)
  if v>bv:bv=v;bm=m
  if v>al:al=v
  if al>=be:break
 if abs(bv)<90000 and len(T)<250000:T[k]=(d,bv,2 if bv<=a0 else 1 if bv>=be else 0,bm)
 return bv
def rt(mn,kg,om,ok,sd,s):
 global N,L
 L=(15000,25000,40000)[(C<400)+(C<700)]
 mv,cp=gn(mn,kg,om,ok,sd)
 if len(mv)==1:return mv[0]
 mv.sort(key=Z);best=mv[0];N=0
 for d in range(1,15):
  bv=-10**9;nb=None
  try:
   for m in mv:
    v=-sr(*ap(mn,kg,om,ok,sd,s,m),d-1,-10**9,10**9,1)
    if v>bv:bv=v;nb=m
  except E:break
  if not nb:break
  best=nb;mv.remove(nb);mv.insert(0,nb)
 return best
def main():
 U=os.environ['MAKEFUN_ENV_URL']
 def post(a,d):
  return json.load(R.urlopen(R.Request(U+a,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'}),timeout=120))
 global C
 while True:
  try:g=post('/game',{})
  except Exception:time.sleep(1);continue
  if g.get('status')=='done':break
  if g.get('status')!='your_move':continue
  bd,wd,_=g['position'].split();sd=wd=='w';mn=kg=om=ok=0;s=0
  for i,ch in enumerate(bd):
   if ch=='b':mn|=1<<i;s+=100+P[i]
   elif ch=='B':kg|=1<<i;s+=175+Q[i]
   elif ch=='w':om|=1<<i;s-=100+P[31-i]
   elif ch=='W':ok|=1<<i;s-=175+Q[31-i]
  if sd:mn,kg,om,ok=om,ok,mn,kg
  C+=1;m=rt(mn,kg,om,ok,sd,s);mv=''.join(Y[x] for x in m[4])
  try:g=post('/move',{'game':g['game'],'move':mv})
  except Exception:
   try:g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
   except Exception:pass
if __name__=='__main__':main()
