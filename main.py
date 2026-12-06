import os,json,sys
import urllib.request as U
R=[i//4 for i in range(32)]
F=[(i%4)*2+R[i]%2 for i in range(32)]
D=[(a,b)for a in(-1,1)for b in(-1,1)]
A=[0,0,2,4,7,11,16,0]
M=100000
ND=[0];LM=[0];AB=[0];TT={}
class X(Exception):pass
def q(r,c):
 return r*4+c//2 if 0<=r<8 and 0<=c<8 and(r+c)%2==0 else -1
def gen(B,W,K,sd,qq=0):
 o=B if sd==0 else W
 f=W if sd==0 else B
 cp=[]
 def jp(a,e,k,s,tk,st):
  r=R[s];c=F[s];g=k>>s&1;h=0
  for dr,dc in D:
   if not g and dr!=(1,-1)[sd]:continue
   m=q(r+dr,c+dc);t=q(r+2*dr,c+2*dc)
   if m<0 or t<0 or not e>>m&1 or(a|e)>>t&1:continue
   h=1
   k2=k&~((1<<s)|(1<<m))
   if g or R[t]==7-7*sd:k2|=1<<t
   jp(a&~(1<<s)|(1<<t),e&~(1<<m),k2,t,tk|(1<<m),st)
  if not h and tk:cp.append((st,s,tk))
 for s in range(32):
  if o>>s&1:jp(o,f,K,s,0,s)
 if cp:return cp
 mv=[]
 for s in range(32):
  if not o>>s&1:continue
  for dr,dc in D:
   if not K>>s&1 and dr!=(1,-1)[sd]:continue
   t=q(R[s]+dr,F[s]+dc)
   if t>=0 and not(o|f)>>t&1:mv.append((s,t,0))
 return mv
def mk(B,W,K,sd,m):
 a,b,tk=m
 if sd==0:B=B&~(1<<a)|(1<<b);W=W&~tk
 else:W=W&~(1<<a)|(1<<b);B=B&~tk
 k=K&~(1<<a)&~tk
 if K>>a&1 or R[b]==7-7*sd:k|=1<<b
 return B,W,k
def pth(a,b,tk,B,W):
 p=[a];c=a
 while tk:
  for dr,dc in D:
   m=q(R[c]+dr,F[c]+dc)
   if m>=0 and tk>>m&1:
    c=q(R[c]+2*dr,F[c]+2*dc);p.append(c);tk&=~(1<<m);break
 if p[-1]!=b:p.append(b)
 return p
def ev(B,W,K,sd):
 t=0;m=0;n=0
 for i in range(32):
  x=B>>i&1;y=W>>i&1
  if not x and not y:continue
  n+=1;r=R[i];c=F[i];g=K>>i&1
  if g:v=130+3*(min(c,7-c)+min(r,7-r))-6;u=130
  else:
   v=100+A[r if x else 7-r];u=100
   if 1<r<6 and 1<c<6:v+=3
   if c in(0,7):v-=1
   if r==7-7*x:v+=8 if c in(2,6)else 4*(c==4)
  if x:t+=v;m+=u
  else:t-=v;m-=u
 t+=m*(24-n)//96
 return t*(1-2*sd)
def sr(B,W,K,sd,qq,d,al,be,pl):
 ND[0]+=1
 if LM[0] and ND[0]>LM[0]:raise X
 if qq>=40:return 0
 ms=gen(B,W,K,sd,qq)
 if not ms:return -M+pl
 ky=(B,W,K,sd,qq);e=TT.get(ky);tb=e[3] if e else None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:al=max(al,e[1])
  elif e[2]==2:be=min(be,e[1])
  if al>=be:return e[1]
 if d<=0:
  ms=[m for m in ms if m[2]]
  if not ms:return ev(B,W,K,sd)
 ms.sort(key=lambda m:(-bin(m[2]).count("1"),0 if m==tb else 1))
 oa=al;bs=-M-1;bm=None
 for m in ms:
  B2,W2,K2=mk(B,W,K,sd,m)
  sc=-sr(B2,W2,K2,sd^1,0 if m[2] else qq+1,d-1,-be,-al,pl+1)
  if sc>bs:bs=sc;bm=m
  if sc>al:al=sc
  if al>=be:break
 TT[ky]=(d,bs,2 if bs<=oa else 1 if bs>=be else 0,bm)
 return bs
def choose(g):
 p=g["position"].split();B=W=K=0
 for i,ch in enumerate(p[0]):
  k="bBwW".find(ch)
  if k<0:continue
  if k<2:B|=1<<i
  else:W|=1<<i
  if k%2:K|=1<<i
 sd=p[1]=="w"
 qq=int(p[2]);lg=g["legal_moves"]
 ms=gen(B,W,K,sd,qq)
 if not ms:return lg[0] if lg else ""
 bm=ms[0]
 for d in range(1,12):
  ND[0]=0;LM[0]=0 if d==1 else 12000
  try:sr(B,W,K,sd,qq,d,-M-1,M+1,0)
  except X:break
  e=TT.get((B,W,K,sd,qq))
  if e and e[3]:bm=e[3]
 s="".join(chr(97+F[x])+chr(49+R[x]) for x in pth(*bm,B,W))
 return s if s in lg else lg[0]
w=d=l=0
try:
 o=os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
 open(o+"/entry.txt","w").write("1")
except:pass
u=os.getenv("MAKEFUN_ENV_URL")
if not u:
 print("no env");sys.exit()
def po(p,b=None):
 r=U.Request(u+p,data=json.dumps(b or {}).encode(),headers={"Content-Type":"application/json"})
 return json.loads(U.urlopen(r).read())
while 1:
 try:s=po("/game")
 except:sys.exit(1)
 if s.get("status")=="done":break
 m=choose(s)
 try:po("/move",{"game":s["game"],"move":m})
 except:sys.exit(1)
