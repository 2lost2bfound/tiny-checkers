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
BUD=100000

def post(path,body):
 r=urllib.request.Request(ENV_URL+path,json.dumps(body).encode(),{'content-type':'application/json'})
 try:
  with urllib.request.urlopen(r) as f:return json.load(f)
 except urllib.error.HTTPError as e:sys.exit(f'{path}: HTTP {e.code} {e.read().decode(errors="replace")}')

def gen(b,t):
 o=[];bb=list(b)
 def r(i,p,path):
  any=0
  for d in (range(4) if abs(p)==2 else (2,3) if p>0 else (0,1)):
   j=N[i][d]
   if j<0:continue
   z=N[j][d]
   if z<0 or bb[z] or bb[j]*p>=0:continue
   any=1;q=path+(z,)
   if abs(p)==1 and z//4==(7 if p>0 else 0):o.append(q)
   else:
    e=bb[j];bb[i]=0;bb[j]=0;bb[z]=p
    r(z,p,q)
    bb[z]=0;bb[i]=p;bb[j]=e
  if not any and len(path)>1:o.append(path)
  return any
 for i,p in enumerate(b):
  if p*t>0:r(i,p,(i,))
 if o:return o
 for i,p in enumerate(b):
  if p*t>0:
   for d in (range(4) if abs(p)==2 else (2,3) if p>0 else (0,1)):
    z=N[i][d]
    if z>=0 and not b[z]:o.append((i,z))
 return o

def play(b,m):
 c=list(b);p=c[m[0]]
 for a,z in zip(m,m[1:]):
  j=M[a][z]
  if j>=0:c[j]=0
  c[a]=0;c[z]=p
 p=c[m[-1]]
 if abs(p)==1 and m[-1]//4==(7 if p>0 else 0):c[m[-1]]=p*2
 return tuple(c)

def ev(b,t,no):
 s=0;n=0;m=[0,0];k=[0,0]
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i//4;f=2*(i%4)+r%2
  if abs(p)==1:
   m[p>0]+=1
   q=100+3*(r if p>0 else 7-r)+(8 if (p>0 and r==0) or (p<0 and r==7) else 0)
  else:
   k[p>0]+=1
   q=135+(6 if 1<r<6 and 1<f<6 else -8 if r in(0,7) or f in(0,7) else 0)
  s+=q if p>0 else -q
 d=(m[0]-m[1])*100+(k[0]-k[1])*135
 return (s+d*(24-n)//24+5)*t

def choose(pos,legal):
 if len(legal)==1:return legal[0]
 p=pos.split();b=tuple(C[c] for c in p[0]);t=1 if p[1]=='b' else -1;no=int(p[2])
 ms=gen(b,t)
 if not ms:return legal[0]
 l=set(legal);nm=lambda m:''.join(S[i] for i in m)
 ms=[m for m in ms if nm(m) in l]
 if not ms:return legal[0]
 if len(ms)==1:return nm(ms[0])
 T={};K=[None]*80;H=[0]*32;nodes=0;pv=None;best=ms[0]
 def order(ms,ply,first=None):
  ms=sorted(ms,key=lambda m:(M[m[0]][m[1]]<0,-len(m) if M[m[0]][m[1]]>=0 else 0,not(abs(b[m[0]])==1 and m[-1]//4==(7 if t>0 else 0)),m!=first,m!=K[ply],-H[m[-1]]))
  return ms
 def ab(b,t,d,a,be,ply,no):
  nonlocal nodes
  nodes+=1
  if nodes>BUD:raise EOFError
  if no>=40:return 0
  ms=gen(b,t)
  if not ms:return -90000+ply
  if d<=0 and M[ms[0][0]][ms[0][1]]<0:return ev(b,t,no)
  k=(b,t);tm=T.get(k);bm=None
  for m in order(ms,ply,tm):
   v=-ab(play(b,m),-t,d-1,-be,-a,ply+1,0 if M[m[0]][m[1]]>=0 else no+1)
   if v>a:
    a=v;bm=m
    if a>=be:break
  if bm:
   T[k]=bm
   if len(T)>20000:T.clear()
   if M[bm[0]][bm[1]]<0:K[ply]=bm;H[bm[-1]]+=d*d
  return a
 for d in range(1,99):
  a=-10**9;bm=None
  try:
   for m in order(ms,0,pv):
    v=-ab(play(b,m),-t,d-1,-10**9,-a,1,0 if M[m[0]][m[1]]>=0 else no+1)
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
