import json,os,sys,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
X=[(i%4*2+i//4%2,i//4)for i in range(32)]
N=[]
for x,y in X:
 n=[]
 for a,c in((1,1),(1,-1),(-1,1),(-1,-1)):
  s=x+a;t=y+c;v=x+2*a;w=y+2*c
  n.append((t*4+s//2 if 0<=s<8 and 0<=t<8 else -1,w*4+v//2 if 0<=v<8 and 0<=w<8 else -1))
 N.append(n)
def J(i,p,b,pa,C,s):
 f=0
 for k,(m,l) in enumerate(N[i]):
  if abs(p)<2 and k%2!=(s<0):continue
  if m>=0 and b[m]*s<0 and l>=0 and b[l]==0:
   f=1;c=list(b);c[m]=0;c[i]=0
   if abs(p)<2 and X[l][1]==(7 if s>0 else 0):c[l]=2*s;C.append(tuple(pa+[l]))
   else:c[l]=p;J(l,p,c,pa+[l],C,s)
 if not f and len(pa)>1:C.append(tuple(pa))
def GC(b,s):
 C=[]
 for i,p in enumerate(b):
  if p*s>0:J(i,p,b,[i],C,s)
 return C
def G(b,s):
 C=GC(b,s)
 if C:return C
 M=[]
 for i,p in enumerate(b):
  if p*s>0:
   for k,(m,l) in enumerate(N[i]):
    if abs(p)<2 and k%2!=(s<0):continue
    if m>=0 and b[m]==0:M.append((i,m))
 return M
def AP(b,pa):
 c=list(b);p=c[pa[0]];c[pa[0]]=0
 for a,z in zip(pa,pa[1:]):
  if abs(X[z][1]-X[a][1])==2:
   x=(X[a][0]+X[z][0])//2;y=(X[a][1]+X[z][1])//2;c[y*4+x//2]=0
 c[pa[-1]]=2 if p>0 and X[pa[-1]][1]==7 else -2 if p<0 and X[pa[-1]][1]==0 else p
 return c
def V(b):
 t=0
 for i,p in enumerate(b):
  if p:
   x,y=X[i]
   if abs(p)<2:t+=p*(100+(y*8 if p>0 else 56-y*8)+(6 if y==(0 if p>0 else 7) else 0))
   else:t+=p*(170+12-abs(2*x-7)-abs(2*y-7))
 return t
T={};ND=[0];NL=10000
class A(Exception):pass
def O(m):return(-sum(1 for a,z in zip(m,m[1:])if abs(X[z][1]-X[a][1])==2),m)
def Q(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>NL:raise A
 if not G(b,s):return -9000+pl
 v=s*V(b)
 if v>=be:return be
 if v>a:a=v
 for m in sorted(GC(b,s),key=O):
  w=-Q(AP(b,m),-s,-be,-a,pl+1)
  if w>v:v=w
  if v>a:a=v
  if a>=be:break
 return v
def S(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>NL:raise A
 ms=G(b,s)
 if not ms:return -9000+pl
 if d<=0:return Q(b,s,a,be,pl)
 k=(bytes([v+2 for v in b]),s,d);e=T.get(k);bm=None
 if e:
  v,f,bm=e
  if f==0:return v
  if f==1:a=max(a,v)
  elif f==2:be=min(be,v)
  if a>=be:return v
 ms.sort(key=lambda m:(m!=bm,)+O(m))
 a0=a;be0=be;v=-99999;bv=ms[0]
 for m in ms:
  w=-S(AP(b,m),-s,d-1,-be,-a,pl+1)
  if w>v:v=w;bv=m
  if v>a:a=v
  if a>=be:break
 T[k]=(v,1 if v>=be0 else 2 if v<=a0 else 0,bv)
 return v
def R(b,s):
 ND[0]=0;ms=sorted(G(b,s),key=O);bm=ms[0]
 if len(ms)==1:return bm
 for d in range(1,11):
  try:
   v=-99999;cm=bm
   for m in sorted(ms,key=lambda m:(m!=bm,)+O(m)):
    w=-S(AP(b,m),-s,d-1,-99999,99999,1)
    if w>v:v=w;cm=m
   bm=cm
  except A:break
 return bm
def PS(z):
 f=z.split();return[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[c]for c in f[0]],1 if f[1]=='b' else -1
def MS(pa):return''.join('abcdefgh'[X[i][0]]+str(X[i][1]+1)for i in pa)
LG=None
while 1:
 g=P('/game',{})
 if g.get('game')!=LG:LG=g.get('game');T.clear()
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  b,s=PS(g['position']);m=MS(R(b,s))
  if m not in g['legal_moves']:m=g['legal_moves'][0]
  try:g=P('/move',{'game':g['game'],'move':m})
  except Exception:g=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
 print('game',g['game'],g.get('outcome'),g.get('reason'),file=sys.stderr)
print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
