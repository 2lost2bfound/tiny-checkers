import json,os,sys,urllib.error,urllib.request
ENV_URL=os.environ["MAKEFUN_ENV_URL"]
C={'.':0,'b':1,'B':2,'w':-1,'W':-2}
S=[chr(97+2*(i%4)+i//4%2)+str(i//4+1) for i in range(32)]
N=[];M=[[-1]*32 for _ in range(32)]
for i in range(32):
 r=i//4;f=2*(i%4)+r%2;n=[]
 for dr,df in ((-1,-1),(-1,1),(1,-1),(1,1)):
  rr,ff=r+dr,f+df
  n.append(rr*4+(ff-rr%2)//2 if 0<=rr<8 and 0<=ff<8 else -1)
 N.append(n)
for i in range(32):
 for d in range(4):
  j=N[i][d]
  if j>=0:
   z=N[j][d]
   if z>=0:M[i][z]=j
A=[100+3*(i//4)+(8 if i//4==0 else 0) for i in range(32)]
B=[100+3*(7-i//4)+(8 if i//4==7 else 0) for i in range(32)]
K=[135+(6 if 1<i//4<6 and 1<2*(i%4)+i//4%2<6 else -8 if i//4 in(0,7) or 2*(i%4)+i//4%2 in(0,7) else 0) for i in range(32)]
D=[(0,1),(2,3),(0,1,2,3)]
CAP=6000

def post(path,body):
 r=urllib.request.Request(ENV_URL+path,json.dumps(body).encode(),{'content-type':'application/json'})
 try:
  with urllib.request.urlopen(r) as f:return json.load(f)
 except urllib.error.HTTPError as e:sys.exit(f'{path}: HTTP {e.code} {e.read().decode(errors="replace")}')

def cap(b,i,p,ds,pr,king,path,o,q,dep,N=N):
 any=0
 for d in ds:
  j=N[i][d]
  if j<0:continue
  if q is not None and not b[j]:q.append((i,j))
  z=N[j][d]
  if z<0 or b[z] or b[j]*p>=0:continue
  any=1;path.append(z)
  if king or z//4!=pr:
   e=b[j];b[i]=0;b[j]=0;b[z]=p
   cap(b,z,p,ds,pr,king,path,o,None,dep+1)
   b[z]=0;b[i]=p;b[j]=e
  else:o.append(tuple(path))
  path.pop()
 if not any and dep:o.append(tuple(path))

def gen(b,t):
 o=[];q=[]
 for i,p in enumerate(b):
  if p*t>0:
   king=p*p==4;ds=D[2] if king else D[1] if p>0 else D[0]
   cap(b,i,p,ds,7 if p>0 else 0,king,[i],o,q,0)
 return o or q

def play(b,m):
 c=b[:];p=c[m[0]]
 for a,z in zip(m,m[1:]):
  j=M[a][z]
  if j>=0:c[j]=0
  c[a]=0;c[z]=p
 if p*p==1 and m[-1]//4==(7 if p>0 else 0):c[m[-1]]=p*2
 return c

def ev(b,t):
 s=0;mb=mw=kb=kw=0
 for i,p in enumerate(b):
  if p==1:mb+=1;s+=A[i]+(4 if i<4 else 0)
  elif p==-1:mw+=1;s-=B[i]+(4 if i>27 else 0)
  elif p==2:kb+=1;s+=K[i]
  elif p:kw+=1;s-=K[i]
 n=mb+mw+kb+kw
 d=(mb-mw)*100+(kb-kw)*135
 return (s+d*(24-n)//24+5)*t

def choose(pos,legal):
 if len(legal)==1:return legal[0]
 p=pos.split();b=[C[c] for c in p[0]];t=1 if p[1]=='b' else -1;no=int(p[2])
 ms=gen(b,t)
 if not ms:return legal[0]
 L=set(legal);nm=lambda m:''.join(S[i] for i in m)
 ms=[m for m in ms if nm(m) in L]
 if not ms:return legal[0]
 if len(ms)==1:return nm(ms[0])
 K1=[None]*64;K2=[None]*64;H=[0]*32;nodes=0;pv=None;best=ms[0];pr=7 if t>0 else 0
 def order(ms,ply,bd,pv=None):
  k1=K1[ply];k2=K2[ply]
  def rank(m):
   jump=len(m)>2 or M[m[0]][m[1]]>=0
   crown=bd[m[0]]*bd[m[0]]==1 and m[-1]//4==pr
   return (not jump,-len(m) if jump else 0,not crown,m!=pv,m!=k1,m!=k2,-H[m[-1]],m)
  ms.sort(key=rank);return ms
 def ab(b,t,d,a,be,ply,no):
  nonlocal nodes
  nodes+=1
  if nodes>CAP:raise EOFError
  if no>=40:return 0
  ms=gen(b,t)
  if not ms:return -90000+ply
  if d<=0 and ((len(ms[0])<3 and M[ms[0][0]][ms[0][1]]<0) or d<-2):return ev(b,t)
  bm=None
  if len(ms)>1:ms=order(ms,ply,b,K1[ply])
  for m in ms:
   v=-ab(play(b,m),-t,d-1,-be,-a,ply+1,no if len(m)>2 or M[m[0]][m[1]]>=0 else no+1)
   if v>a:
    a=v;bm=m
    if a>=be:break
  if bm and len(bm)<3 and M[bm[0]][bm[1]]<0:K2[ply]=K1[ply];K1[ply]=bm;H[bm[-1]]+=d*d
  return a
 for d in range(1,99):
  a=-10**9;bm=None
  try:
   if len(ms)>1:ms=order(ms,0,b,pv)
   for m in ms:
    v=-ab(play(b,m),-t,d-1,-10**9,-a,1,no if len(m)>2 or M[m[0]][m[1]]>=0 else no+1)
    if v>a:a=v;bm=m
  except EOFError:break
  if bm:best=bm;pv=bm
  if a>90000:break
 return nm(best)

while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=post('/move',{'game':g['game'],'move':choose(g['position'],g['legal_moves'])})
 print(f'game {g["game"]}: {g["outcome"]} by {g["reason"]}',file=sys.stderr)
print(f'done: {g.get("wins")} won, {g.get("draws")} drawn, {g.get("losses")} lost',file=sys.stderr)
