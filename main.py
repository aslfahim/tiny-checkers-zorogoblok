import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
F="abcdefgh"
S=[];J=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+r%2;A=[];B=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;c=f+df;A.append(a*4+c//2 if 0<=a<8 and 0<=c<8 else -1)
  a+=dr;c+=df;B.append(a*4+c//2 if 0<=a<8 and 0<=c<8 else -1)
 S.append(A);J.append(B)
def nm(s):return F[(s&3)*2+(s>>2)%2]+str((s>>2)+1)
def ps(p):
 B=[0,0,0,0]
 for i,c in enumerate(p.split()[0]):
  if c!='.':B['bBwW'.index(c)]|=1<<i
 return B
def cp(B,sd,sq,kg,pa,cc):
 r=[];e=B[2]|B[3] if sd==0 else B[0]|B[1];o=B[0]|B[1]|B[2]|B[3];f=0
 for d in range(4) if kg else range(2) if sd==0 else range(2,4):
  m=S[sq][d];l=J[sq][d]
  if m<0 or l<0 or not(e>>m)&1 or(o>>l)&1:continue
  f=1;C=list(B);C[2-sd*2]&=~(1<<m);C[3-sd*2]&=~(1<<m)
  C[sd*2+(kg==1)]&=~(1<<sq)
  cr=not kg and(l>=28 if sd==0 else l<4)
  C[sd*2+(kg or cr)]|=1<<l
  if cr:r.append((pa+(l,),cc|(1<<m),kg,1))
  else:r+=cp(C,sd,l,kg,pa+(l,),cc|(1<<m))
 if not f and len(pa)>1:r.append((pa,cc,kg,0))
 return r
def gn(B,sd):
 c=[];o=B[0]|B[1] if sd==0 else B[2]|B[3];b=o;e=B[2]|B[3] if sd==0 else B[0]|B[1];O=o|e
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l;kg=(B[1]|B[3])>>s&1
  for d in range(4) if kg else range(2) if sd==0 else range(2,4):
   m=S[s][d];t=J[s][d]
   if m>=0 and t>=0 and(e>>m)&1 and not(O>>t)&1:c+=cp(B,sd,s,kg,(s,),0);break
 if c:return c
 m=[];b=o
 while b:
  l=b&-b;s=l.bit_length()-1;b^=l;kg=(B[1]|B[3])>>s&1
  for d in range(4) if kg else range(2) if sd==0 else range(2,4):
   t=S[s][d]
   if t>=0 and not(O>>t)&1:m.append(((s,t),0,kg,1 if not kg and(t>=28 if sd==0 else t<4) else 0))
 return m
def ap(B,sd,v):
 p,cc,kg,cr=v;C=list(B);C[sd*2+(kg==1)]&=~(1<<p[0]);C[sd*2+(kg or cr)]|=1<<p[-1];C[2-sd*2]&=~cc;C[3-sd*2]&=~cc;return C
def ev(B,sd):
 n=(B[0]|B[1]|B[2]|B[3]).bit_count();k=150+(24-n)*9
 v=100*(B[0].bit_count()-B[2].bit_count())+k*(B[1].bit_count()-B[3].bit_count())
 v+=6*(B[0]&15).bit_count()-6*(B[2]&4026531840).bit_count()
 for r in range(8):
  m=15<<(4*r);v+=3*r*(B[0]&m).bit_count()-3*(7-r)*(B[2]&m).bit_count()
 if n<=8:v+=8*((B[1]&417792).bit_count()-(B[3]&417792).bit_count())
 return v if sd==0 else-v
TT={};KL={};HS={};N=[0]
class X(Exception):pass
def sr(B,sd,d,a,b,pl):
 N[0]+=1
 if N[0]>6000:raise X
 k=(B[0],B[1],B[2],B[3],sd);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  else:b=min(b,e[2])
  if a>=b:return e[2]
 ms=gn(B,sd)
 if not ms:return-99999+pl
 if d<=0:
  v=ev(B,sd)
  if v>=b:return v
  a=max(a,v);ms=[m for m in ms if m[1]]
  if not ms:return v
 def ok(m):
  s=m[1].bit_count()*10+m[3]*5+(8 if KL.get(pl)==m else 0)+(12 if e and m==e[3] else 0)
  return-s-HS.get((m[0][0],m[0][-1]),0)
 ms.sort(key=ok)
 bs=-10**9;ao=a;bm=None
 for i,mv in enumerate(ms):
  C=ap(B,sd,mv)
  if i==0:v=-sr(C,1-sd,d-1,-b,-a,pl+1)
  else:
   v=-sr(C,1-sd,d-1,-a-1,-a,pl+1)
   if a<v<b:v=-sr(C,1-sd,d-1,-b,-a,pl+1)
  if v>bs:bs=v;bm=mv
  if bs>a:a=bs
  if a>=b:
   if not mv[1]:KL[pl]=mv;HS[(mv[0][0],mv[0][-1])]=HS.get((mv[0][0],mv[0][-1]),0)+d*d
   break
 TT[k]=(d,2 if bs<=ao else 1 if bs>=b else 0,bs,bm)
 return bs
def ch(p,lg):
 B=ps(p);sd=0 if p.split()[1]=='b' else 1;N[0]=0
 if len(TT)>200000:TT.clear()
 ms=gn(B,sd)
 if len(ms)==1:return''.join(nm(s) for s in ms[0][0])
 bs=lg[0]
 try:
  for d in range(1,13):
   a=-10**9;bb=None
   ms.sort(key=lambda m:0 if''.join(nm(s) for s in m[0])==bs else 1)
   for mv in ms:
    v=-sr(ap(B,sd,mv),1-sd,d-1,-10**9,-a,1)
    if v>a:a=v;bb=mv
   if bb:bs=''.join(nm(s) for s in bb[0])
 except X:pass
 return bs if bs in lg else lg[0]
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  try:mv=ch(g["position"],g["legal_moves"])
  except Exception:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
