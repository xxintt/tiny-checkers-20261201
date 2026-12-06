import json,os,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
S=[-1]*128;J=[-1]*128
D=((),(0,1),(0,1,2,3),(2,3),(0,1,2,3))
M=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
K=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
V=[[0]*32 for _ in range(5)];W=[0,100,130,-100,-130]
for a in range(32):
 r=a//4;f=(a%4)*2+r%2
 for d in range(4):
  dr=1-d//2*2;df=d%2*2-1;x,y=r+dr,f+df
  if 0<=x<8 and 0<=y<8:S[a*4+d]=x*4+y//2
  x,y=r+2*dr,f+2*df
  if 0<=x<8 and 0<=y<8:J[a*4+d]=x*4+y//2
 V[1][a]=100+M[a];V[2][a]=130+K[a];V[3][a]=-(100+M[31-a]);V[4][a]=-(130+K[a])
Z=100000;Y=128
F=lambda v,p:v+p if v>Z-Y else(v-p if v<-Z+Y else v)
B=[0]*32;E=T=P=0;H={};O=[];SD=1;QU=0
def sn(a):
 r=a//4;return"abcdefgh"[(a%4)*2+r%2]+str(r+1)
def so(n):return(int(n[1])-1)*4+(ord(n[0])-97)//2
def cr(p,a):return p&1 and(a>=28 if p<2 else a<4)
def sp(t):
 global B,E,T,P,SD,QU,O
 B=[0]*32;E=T=P=0;O=[]
 for i,c in enumerate(t[:32]):
  p='.bBwW'.find(c);B[i]=p
  if p:E+=V[p][i];T+=W[p];P+=1
 SD=1-2*(t[33]=='w');QU=int(t[35:])
def jm(s,a,p,h,c,v,o):
 any=0
 for d in D[p]:
  m=S[a*4+d];l=J[a*4+d]
  if l>=0 and B[l]==0:
   w=B[m]
   if w and(w<3)!=(s==1):
    any=1;B[m]=0;B[a]=0;B[l]=p;u=v+10+3*(1-w%2)
    if cr(p,l):o.append((h+(l,),c|(1<<m),u+220))
    else:jm(s,l,p,h+(l,),c|(1<<m),u,o)
    B[m]=w;B[a]=p;B[l]=0
 if not any and c:o.append((h,c,v+200))
def gn(s):
 c=[];u=[]
 for a in range(32):
  p=B[a]
  if p and(p<3)==(s==1):
   jm(s,a,p,(a,),0,0,c)
   if not c:
    for d in D[p]:
     t=S[a*4+d]
     if t>=0 and B[t]==0:u.append(((a,t),0,100 if cr(p,t)else 0))
 return c if c else u
def mk(m):
 global E,T,P
 h,c,v=m;a=h[0];e=h[-1];p=B[a];d=-V[p][a];t=-W[p];l=[]
 while c:
  b=c&-c;f=b.bit_length()-1;w=B[f];l.append((f,w));d-=V[w][f];t-=W[w];B[f]=0;c^=b
 n=p+1 if cr(p,e)else p
 d+=V[n][e];t+=W[n];B[a]=0;B[e]=n;E+=d;T+=t;P-=len(l);O.append((a,e,p,n,l,d,t))
def un():
 a,e,p,n,l,d,t=O.pop();B[a]=p;B[e]=0
 for f,w in l:B[f]=w
 global E,T,P;E-=d;T-=t;P+=len(l)
def sr(z,al,be,pl,qu,lf,s):
 global N,X
 N+=1
 if L and N>=L:X=1;return 0
 if qu>=40:return 0
 mv=gn(s)
 if not mv:return-Z+pl
 if lf<=0:return 0
 if pl>=Y or(z<=0 and not mv[0][1]):return s*(E+int(T*(24-P)/96))
 if z<0:z=0
 k=(bytes(B),s,qu);e=H.get(k);tm=None
 if e:
  sc,dp,fl,bm=e
  if dp>=z:
   sc=F(sc,-pl)
   if fl<2 or(fl==2 and sc>=be)or(fl==3 and sc<=al):return sc
  tm=bm
 hb=(1-s)*512;k0=C[pl*2];k1=C[pl*2+1]
 def kf(m):
  if m==tm:return 1<<28
  if m[2]:return m[2]
  if m==k0 or m==k1:return 90-(m==k1)
  return min(I[hb+m[0][0]*32+m[0][-1]],89)
 mv.sort(key=kf,reverse=True)
 bs=-Z-1;bm=mv[0];a0=al
 for i,m in enumerate(mv):
  mk(m);u=qu+1
  if i>=3 and z>=3 and not m[1]:
   v=-sr(z-2,-be,-al,pl+1,u,lf-1,-s)
   if v>al:v=-sr(z-1,-be,-al,pl+1,u,lf-1,-s)
  else:v=-sr(z-1,-be,-al,pl+1,0 if m[1]else u,lf-1,-s)
  un()
  if X:return 0
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=be:
   if not m[1]:
    p=B[m[0][0]]
    if not cr(p,m[0][-1]):
     if k0!=m:C[pl*2+1]=k0;C[pl*2]=m
     I[hb+m[0][0]*32+m[0][-1]]+=z*z+1
   break
 H[k]=(F(bs,pl),z,1+(bs>=be)+2*(bs<=a0),bm)
 return bs
def rt(lg,bd,pl):
 global N,L,X,C,I
 if pl<=4:H.clear()
 bd=bd*(min(P,12)//4+2)//5
 if QU>=20 and abs(E)<100:bd//=2
 C=[None]*(Y*2);I=[0]*2048
 o=lg
 if len(o)==1:return o[0]
 bs=o[0];sc={m:0 for m in o};d=1
 while d<=64:
  L=0 if d==1 else bd;N=0;X=0;al=-Z-1
  for m in o:
   mk(m);v=-sr(d-1,-Z-1,-al,1,0 if m[1]else QU+1,400-pl-1,-SD);un()
   if X:break
   sc[m]=v
   if v>al:al=v
  if X:break
  o.sort(key=sc.get,reverse=True);bs=o[0]
  if sc[bs]>=Z-Y:break
  d+=1
 return bs
def pm(m):
 p=tuple(so(m[i:i+2])for i in range(0,len(m),2));c=0
 for a,b in zip(p,p[1:]):
  if abs(a//4-b//4)==2:
   for d in range(4):
    if J[a*4+d]==b:c|=1<<S[a*4+d]
 return(p,c,0)
def ps(p,b):
 return json.load(q.urlopen(U+p,json.dumps(b).encode()))
while 1:
 g=ps("/game",{})
 if g["status"][0]=="d":break
 while g["status"][0]=="y":
  sp(g["position"]);lg=[pm(m)for m in g["legal_moves"]]
  m=rt(lg,12000,g["plies"])
  g=ps("/move",{"game":g["game"],"move":"".join(map(sn,m[0]))})
