import json,os,sys,urllib.request as I
E=os.environ["MAKEFUN_ENV_URL"]
P={'.':0,'b':1,'B':2,'w':-1,'W':-2}
T=range(32)
S=[chr(97+2*(i%4)+i//4%2)+str(i//4+1)for i in T]
def q(r,f):return r*4+(f-r%2>>1)if 0<=r<8 and 0<=f<8 else -1
Q=[[[]for _ in T]for _ in range(3)];J=[[[]for _ in T]for _ in range(3)];M=[[-1]*32 for _ in T]
for i in T:
 r=i>>2;f=2*(i&3)+(r&1)
 for d,(x,y) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
  j=q(r+x,f+y);z=q(r+2*x,f+2*y)
  if j>=0:Q[2][i].append((i,j));Q[d>1][i].append((i,j))
  if z>=0:M[i][z]=j;J[2][i].append((j,z));J[d>1][i].append((j,z))
A=[100+4*(i>>2)+(8 if i<4 else 0)for i in T]
B=[100+4*(7-(i>>2))+(8 if i>27 else 0)for i in T]
K=[135+(6 if 1<i>>2<6 and 1<2*(i&3)+(i>>2&1)<6 else -14 if i>>2 in(0,7)or 2*(i&3)+(i>>2&1)in(0,7)else 0)for i in T]
R=[[(i*5+q)*2654435761&0xffffffffffffffff for q in range(5)]for i in T]
L=12000
def F(p,b):
 r=I.Request(E+p,json.dumps(b).encode(),{'content-type':'application/json'})
 try:return json.load(I.urlopen(r))
 except I.HTTPError as e:sys.exit(e)
def cp(b,i,p,j,pr,k,q,o,d):
 x=0
 for y,z in j[i]:
  if b[y]*p<0 and not b[z]:
   x=1;q.append(z);e=b[y];b[i]=0;b[y]=0;b[z]=p
   if k or z>>2!=pr:cp(b,z,p,j,pr,k,q,o,d+1)
   else:o.append(tuple(q))
   b[z]=0;b[y]=e;b[i]=p;q.pop()
 if d and not x:o.append(tuple(q))
def G(b,t,c=0):
 o=[];q=[]
 for i,p in enumerate(b):
  if p*t>0:
   k=p*p>1;j=2 if k else p>0
   if not c:
    for m in Q[j][i]:
     if not b[m[1]]:q.append(m)
   cp(b,i,p,J[j],7*(p>0),k,[i],o,0)
 return o or q
def h(b,t):
 for i,p in enumerate(b):
  if p*t>0:
   for m in Q[2 if p*p>1 else p>0][i]:
    if not b[m[1]]:return 1
 return 0
def V(b,t):
 s=0;mb=mw=kb=kw=0
 for i,p in enumerate(b):
  if p==1:mb+=1;s+=A[i]+(4 if i<4 else 0)
  elif p==-1:mw+=1;s-=B[i]+(4 if i>27 else 0)
  elif p==2:kb+=1;s+=K[i]
  elif p:kw+=1;s-=K[i]
 n=mb+mw+kb+kw;d=(mb-mw)*100+(kb-kw)*135
 return (s+d*(24-n)//24+5)*t
def X(b,m,k):
 p=b[m[0]];b[m[0]]=0;k^=R[m[0]][p+2];u=[]
 for a,z in zip(m,m[1:]):
  j=M[a][z]
  if j>=0:q=b[j];u.append((j,q));b[j]=0;k^=R[j][q+2]
 z=m[-1];q=p
 if p*p<2 and z>>2==7*(p>0):q=p+p
 b[z]=q;k^=R[z][q+2]
 return p,u,k
def Y2(b,m,p,u):
 b[m[-1]]=0;b[m[0]]=p
 for j,v in u:b[j]=v
def w(m):return len(m)>2 or M[m[0]][m[1]]>=0
def C(s,l):
 if len(l)<2:return l[0]
 p=s.split();b=[P[c]for c in p[0]];t=1-2*(p[1]=='w');no=int(p[2])
 ms=G(b,t)
 if not ms:return l[0]
 q=set(l);N=lambda m:''.join(S[i]for i in m)
 ms=[m for m in ms if N(m)in q]
 if not ms:return l[0]
 if len(ms)<2:return N(ms[0])
 Y=[None]*64;H=[0]*32;n=0;W=None;z=ms[0];pr=7*(t>0);D={}
 k=t
 for i,p in enumerate(b):
  if p:k^=R[i][p+2]
 def O(ms,y,b,x):
  k1=Y[y]
  def r(m):
   v=0
   if w(m):
    for a,z in zip(m,m[1:]):v+=abs(b[M[a][z]])
   return (m!=x,1-w(m),-v,m!=k1,-H[m[-1]],m)
  ms.sort(key=r);return ms
 def s(b,t,d,a,be,y,no,k):
  nonlocal n
  n+=1
  if n>L:raise EOFError
  if no>=40:return 0
  e=D.get(k)
  if e and e[0]>=d:
   if e[3]==0:return e[1]
   if e[3]==1 and e[1]>=be:return e[1]
   if e[3]==2 and e[1]<=a:return e[1]
  if d<=0:
   if d<-2:
    if not G(b,t):return -90000+y
    return V(b,t)
   ms=G(b,t,1)
   if not ms:
    if h(b,t):return V(b,t)
    return -90000+y
  else:
   ms=G(b,t)
   if not ms:return -90000+y
  x=e[2]if e else W
  if len(ms)>1:ms=O(ms,y,b,x)
  q=None;a0=a
  for m in ms:
   p,u,k2=X(b,m,k)
   v=-s(b,-t,d-1,-be,-a,y+1,no if w(m)else no+1,k2)
   Y2(b,m,p,u)
   if v>a:
    a=v;q=m
    if a>=be:break
  if q and not w(q):Y[y]=q;H[q[-1]]+=d*d
  D[k]=(d,a,q,(a>=be)+2*(a<=a0))
  return a
 for d in range(1,64):
  a=-10**9;q=None
  try:
   ms=O(ms,0,b,W)
   for m in ms:
    p,u,k2=X(b,m,k)
    v=-s(b,-t,d-1,-10**9,-a,1,no if w(m)else no+1,k2)
    Y2(b,m,p,u)
    if v>a:a=v;q=m
  except EOFError:break
  if q:z=q;W=q
 return N(z)
while True:
 g=F('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=F('/move',{'game':g['game'],'move':C(g['position'],g['legal_moves'])})
 print(f'game {g["game"]}: {g["outcome"]} by {g["reason"]}',file=sys.stderr)
print(f'done: {g.get("wins")} won, {g.get("draws")} drawn, {g.get("losses")} lost',file=sys.stderr)
