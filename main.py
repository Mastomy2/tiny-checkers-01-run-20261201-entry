import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
NB=[]
for i in range(32):
 r=i>>2;f=((i&3)<<1)|(r&1);ds=[]
 for di,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8 and (r2+f2)%2==0:
   j=r2*4+(f2>>1);r3=r+2*dr;f3=f+2*df;k=-1
   if 0<=r3<8 and 0<=f3<8 and (r3+f3)%2==0:k=r3*4+(f3>>1)
   ds.append((di,j,k))
 NB.append(ds)
T=[0]*160
for i in range(32):
 r=i>>2;f=((i&3)<<1)|(r&1);c=3-abs(f-3)
 T[96+i]=100+6*r+c;T[32+i]=-(100+6*(7-r)+c);T[128+i]=150+c+3-abs(r-3);T[i]=-(150+c+3-abs(r-3))
def jumps(b,s,i,j,k,pth,tk,val):
 p=b[i];q=b[j];b[i]=0;b[j]=0;b[k]=p;pth=pth+(k,);tk=tk+(j,);val+=150 if abs(q)==2 else 100
 out=[]
 if not(abs(p)==1 and (k>>2)==(7 if s>0 else 0)):
  for d,j2,k2 in NB[k]:
   if abs(p)==2 or (s>0)==(d<2):
    q2=b[j2]
    if q2*s<0 and k2>=0 and b[k2]==0:out+=jumps(b,s,k,j2,k2,pth,tk,val)
 if not out:out=[(val,pth,tk)]
 b[i]=p;b[j]=q;b[k]=0
 return out
def gen(b,s,cap):
 mv=[];cq=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  kg=abs(p)==2
  for d,j,k in NB[i]:
   if not kg and (s>0)!=(d<2):continue
   q=b[j]
   if q==0:
    if not cap:mv.append((0,(i,j),()))
   elif q*s<0 and k>=0 and b[k]==0:cq+=jumps(b,s,i,j,k,(i,),(),0)
 return cq if cq or cap else mv
def apply(b,m,s):
 nb=b[:];_,pth,tk=m;p=nb[pth[0]];nb[pth[0]]=0
 for t in tk:nb[t]=0
 e=pth[-1]
 if abs(p)==1 and (e>>2)==(7 if s>0 else 0):p=s*2
 nb[e]=p
 return nb
def ev(b):return sum(T[(p+2)*32+i] for i,p in enumerate(b) if p)
NOD=0;LIM=10000;Y={}
class AB(Exception):pass
def qs(b,s,a,be,nc):
 global NOD
 NOD+=1
 if NOD>LIM:raise AB
 if nc>=40:return 0
 st=s*ev(b)
 if st>=be:return be
 if st>a:a=st
 cq=gen(b,s,1)
 if not cq:
  for i,p in enumerate(b):
   if p*s>0:
    for d,j,k in NB[i]:
     if (abs(p)==2 or (s>0)==(d<2)) and b[j]==0:return a
  return -99999
 for m in cq:
  v=-qs(apply(b,m,s),-s,-be,-a,0)
  if v>=be:return v
  if v>a:a=v
 return a
def srch(b,s,d,a,be,nc):
 global NOD
 NOD+=1
 if NOD>LIM:raise AB
 if nc>=40:return 0
 k=(tuple(b),s);e=Y.get(k);ao=a
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 if d<=0:return qs(b,s,a,be,nc)
 mv=gen(b,s,0)
 if not mv:return -99999
 if e:mv.sort(key=lambda m:(m[1]!=e[3],-m[0]))
 else:mv.sort(key=lambda m:-m[0])
 bv=-10**9;bm=None
 for m in mv:
  v=-srch(apply(b,m,s),-s,d-1,-be,-a,0 if m[2] else nc+1)
  if v>=be:
   if not e or d>e[0]:Y[k]=(d,v,1,m[1])
   return v
  if v>bv:bv=v;bm=m[1]
  if v>a:a=v
 if not e or d>e[0]:Y[k]=(d,bv,0 if bv>ao else 2,bm)
 return a
def choose(b,s,legal,nc):
 if len(legal)==1:return legal[0]
 global NOD
 NOD=0
 if len(Y)>60000:Y.clear()
 best=legal[0]
 for d in range(1,15):
  try:
   cur=None;cv=-10**9;a=-10**9
   for m in legal:
    v=-srch(apply(b,m,s),-s,d-1,-10**9,-a,0 if m[2] else nc+1)
    if v>cv:cv=v;cur=m
    if v>a:a=v
  except AB:
   break
  best=cur
  legal.sort(key=lambda m:0 if m is best else 1)
 return best
def post(p,o):
 rq=u.Request(U+p,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 with u.urlopen(rq) as r:return json.load(r)
def idx(nm):
 return (int(nm[1])-1)*4+((ord(nm[0])-97)>>1)
def nm(i):
 r=i>>2;f=((i&3)<<1)|(r&1);return F[f]+str(r+1)
def pmv(ms):
 pth=tuple(idx(ms[k:k+2]) for k in range(0,len(ms),2));tk=[]
 for a,c in zip(pth,pth[1:]):
  ra,fa=a>>2,((a&3)<<1)|((a>>2)&1);rc,fc=c>>2,((c&3)<<1)|((c>>2)&1)
  tk.append(((ra+rc)//2)*4+(((fa+fc)//2)>>1))
 return (0,pth,tuple(tk))
def main():
 global LIM
 while True:
  g=post("/game",{})
  if g.get("status")=="done":break
  if g.get("status")!="your_move":continue
  pos=g["position"];mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
  b=[mp[ch] for ch in pos[:32]];s=1 if pos.split()[1]=="b" else -1
  nc=int(pos.split()[2])
  legal=[pmv(m) for m in g["legal_moves"]]
  rt=g.get("opponent_rating",0)
  LIM=15000 if rt<700 else 30000 if rt<1000 else 45000 if rt<1250 else 60000 if rt<1400 else 75000
  m=choose(b,s,legal,nc)
  post("/move",{"game":g["game"],"move":"".join(nm(i) for i in m[1])})
main()
