import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
J=[];S=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;j=[];s=[]
 for a in(-1,1):
  for d in(-1,1):
   n=r+a;m=f+d
   if 0<=n<8 and 0<=m<8:
    s.append(n*4+m//2)
    o=r+2*a;g=f+2*d
    if 0<=o<8 and 0<=g<8:j.append((n*4+m//2,o*4+g//2))
 J.append(j);S.append(s)
def caps(b,w,i,t,o):
 p=b[i];k=p==2*w;f=0
 for m,l in J[i]:
  e=b[m]
  if e*w<0 and not b[l] and (k or l//4-i//4==2*w):
   f=1;b[i]=0;b[m]=0;b[l]=p
   if p==w and l//4==(7 if w>0 else 0):o.append(t+[l])
   else:caps(b,w,l,t+[l],o)
   b[i]=p;b[m]=e;b[l]=0
 if not f and len(t)>1:o.append(t)
def moves(b,w):
 o=[]
 for i,p in enumerate(b):
  if p and p*w>0:caps(b,w,i,[i],o)
 if o:return o
 for i,p in enumerate(b):
  if p and p*w>0:
   for d in S[i]:
    if not b[d] and (p==2*w or d//4-i//4==w):o.append([i,d])
 return o
def ev(b,w):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=(i%4)*2+r%2
   if p*p==1:v=100+7*(r if p>0 else 7-r)+(4 if 1<f<6 else 0)+(8 if r==(0 if p>0 else 7) else 0)
   else:v=175+(3 if 1<r<6 and 1<f<6 else 0)
   s+=v if p>0 else -v
 return s*w*(72-n)//48
def ap(b,t):
 p=b[t[0]];b[t[0]]=0
 for a,c in zip(t,t[1:]):
  if abs(c//4-a//4)==2:
   ra=a//4;fa=(a%4)*2+ra%2;rc=c//4;fc=(c%4)*2+rc%2
   b[(ra+rc)//2*4+(fa+fc)//2//2]=0
 b[t[-1]]=2*(1 if p>0 else -1) if p*p==1 and t[-1]//4==(7 if p>0 else 0) else p
 return b
class D(Exception):pass
T={};N=[0];L=17000;H=[0]*1024
def qs(b,w,a,c):
 N[0]+=1
 if N[0]>L:raise D
 s=ev(b,w)
 if s>=c:return s
 if s>a:a=s
 ms=[]
 for i,p in enumerate(b):
  if p and p*w>0:caps(b,w,i,[i],ms)
 ms.sort(key=lambda t:-len(t))
 for t in ms:
  n=b[:];ap(n,t)
  v=-qs(n,-w,-c,-a)
  if v>a:a=v
  if a>=c:break
 return a
def sr(b,w,d,a,c):
 N[0]+=1
 if N[0]>L:raise D
 if d<=0:return qs(b,w,a,c)
 k=(tuple(b),w);t=T.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1:a=max(a,t[1])
  else:c=min(c,t[1])
  if a>=c:return t[1]
 ms=moves(b,w)
 if not ms:return -10000-d
 z=7 if w>0 else 0
 ms.sort(key=lambda t:(-len(t),t[-1]//4!=z,-H[t[0]*32+t[-1]]))
 if t and t[3] in ms:ms.remove(t[3]);ms.insert(0,t[3])
 a0=a;best=-10**9;bm=None;f=2
 for j,t in enumerate(ms):
  n=b[:];ap(n,t)
  if j:v=-sr(n,-w,d-1,-a-1,-a)
  else:v=-sr(n,-w,d-1,-c,-a)
  if j and v>a:v=-sr(n,-w,d-1,-c,-a)
  if v>best:best=v;bm=t
  if v>a:a=v
  if a>=c:H[t[0]*32+t[-1]]+=d*d;break
 else:f=0
 if a>=c:f=1
 elif best<=a0:f=2
 if len(T)>250000:T.clear()
 T[k]=(d,best,f,bm)
 return best
def sqidx(s):return (int(s[1])-1)*4+(ord(s[0])-97)//2
def choose(pos,legal):
 m={'.':0,'b':1,'B':2,'w':-1,'W':-2};p,s,n=pos.split()
 b=[m[c] for c in p];w=1 if s=='b' else -1
 if len(legal)==1:return legal[0]
 rt=[([sqidx(x[i:i+2]) for i in range(0,len(x),2)],x) for x in legal]
 rt.sort(key=lambda x:-len(x[0]))
 sc=[0]*len(rt);best=rt[0][1]
 for d in range(1,14):
  N[0]=0
  try:
   a=-10**9
   for k,(t,x) in enumerate(rt):
    n=b[:];ap(n,t)
    if k:v=-sr(n,-w,d-1,-a-1,-a)
    else:v=-sr(n,-w,d-1,-10**9,10**9)
    if k and v>a:v=-sr(n,-w,d-1,-10**9,-a)
    sc[k]=v
    if v>a:a=v;best=x
   o=sorted(range(len(rt)),key=lambda k:-sc[k])
   rt=[rt[k] for k in o];sc=[sc[k] for k in o];best=rt[0][1]
  except D:break
 return best
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
