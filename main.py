import json,os,sys,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
R=[i//4 for i in range(32)];F=[(i%4)*2+i//4%2 for i in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 for d,(dr,df) in enumerate(D):
  r,f=R[q]+dr,F[q]+df
  if 0<=r<8 and 0<=f<8:S[q][d]=r*4+f//2
  if 0<=r+dr<8 and 0<=f+df<8:J[q][d]=(r+dr)*4+(f+df)//2
AD=(0,0,2,4,7,11,16,0);PM=[0]*32;PK=[0]*32
for q in range(32):
 r,f=R[q],F[q]
 PM[q]=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 PK[q]=3*(min(f,7-f)+min(r,7-r))-6
MATE=10**5;TT={};ND=[0];LM=[0];AB=[0];NC=4000;CR=(0xF0000000,15)
def gen(B,W,K,sd):
 us=(B,W)[sd];th=(W,B)[sd];oc=us|th
 ms=[]
 def jp(st,q,kg,oc2,th2,tk,ds):
  an=False
  for d in ds:
   l=J[q][d]
   if l<0 or oc2>>l&1:continue
   m=S[q][d]
   if not th2>>m&1:continue
   an=True;t=tk|1<<m
   if not kg and CR[sd]>>l&1:ms.append((st,l,t))
   else:jp(st,l,kg,oc2&~(1<<m),th2&~(1<<m),t,ds)
  if not an and tk:ms.append((st,q,tk))
 P=[]
 b=us
 while b:
  s=(b&-b).bit_length()-1;b&=b-1;kg=K>>s&1
  P.append(s)
 for s in P:jp(s,s,K>>s&1,oc&~(1<<s),th,0,(0,1,2,3) if K>>s&1 else (0,1) if sd==0 else (2,3))
 if ms:return ms
 for s in P:
  for d in (0,1,2,3) if K>>s&1 else (0,1) if sd==0 else (2,3):
   t=S[s][d]
   if t>=0 and not oc>>t&1:ms.append((s,t,0))
 return ms
def ev(B,W,K,sd):
 mt=ps=n=0
 for s in range(32):
  k=K>>s&1
  if B>>s&1:n+=1;mt+=100+30*k;ps+=(PM[s],PK[s])[k]
  if W>>s&1:n+=1;mt-=100+30*k;ps-=(PM[31-s],PK[31-s])[k]
 v=mt+ps+int(mt*(24-n)/96)
 return v*(1-2*sd)
def mk(B,W,K,sd,mv):
 f,t,tk=mv;u=1<<f|1<<t
 if sd:W^=u;B&=~tk
 else:B^=u;W&=~tk
 K&=~tk
 if K>>f&1:K^=u
 elif CR[sd]>>t&1:K|=1<<t
 return B,W,K
def sr(B,W,K,sd,q,dep,a,be,pl):
 ND[0]+=1
 if LM[0] and ND[0]>=LM[0]:AB[0]=1;return 0
 if q>=40:return 0
 mv=gen(B,W,K,sd)
 if not mv:return -MATE+pl
 if dep<=0 and not mv[0][2]:return ev(B,W,K,sd)
 key=(B,W,K,sd,q);e=TT.get(key);bm=None
 if e and e[0]>=dep:
  s=e[1];s+=-pl if s>99800 else pl if s<-99800 else 0
  if e[2]==1 or e[2]==2 and s>=be or e[2]==3 and s<=a:return s
  bm=e[3]
 mv.sort(key=lambda m:(m==bm,m[2].bit_count(),m[2]and 1,not K>>m[0]&1 and CR[sd]>>m[1]&1),reverse=True)
 best=-MATE-1;bst=mv[0];a0=a
 for m in mv:
  B2,W2,K2=mk(B,W,K,sd,m)
  s=-sr(B2,W2,K2,sd^1,0 if m[2] else q+1,dep-1,-be,-a,pl+1)
  if AB[0]:return 0
  if s>best:best=s;bst=m
  if s>a:a=s
  if a>=be:break
 st=best+pl if best>99800 else best-pl if best<-99800 else best
 TT[key]=(dep,st,3 if best<=a0 else 2 if best>=be else 1,bst)
 return best
def pth(frm,to,tk,B,W):
 oc=(B|W)^(1<<frm);st=[(frm,(frm,),tk,oc)]
 while st:
  sq,pa,rm,oc2=st.pop()
  if sq==to and rm==0:return pa
  for d in range(4):
   l=J[sq][d];m=S[sq][d]
   if l>=0 and not oc2>>l&1 and rm>>m&1:st.append((l,pa+(l,),rm^(1<<m),oc2^(1<<m)))
 return (frm,to)
def choose(g):
 p=g["position"].split();sd=p[1]=="w";q0=int(p[2])
 B=W=K=0
 for i,ch in enumerate(p[0]):
  k="bBwW".find(ch)
  if k>=0:
   if k<2:B|=1<<i
   else:W|=1<<i
   if k%2:K|=1<<i
 mv=gen(B,W,K,sd)
 if len(mv)==1:bm=mv[0]
 else:
  bm=mv[0]
  for d in range(1,10):
   ND[0]=0;LM[0]=NC if d>1 else 0;AB[0]=0;a=-MATE-1;ns={}
   for m in mv:
    B2,W2,K2=mk(B,W,K,sd,m)
    s=-sr(B2,W2,K2,sd^1,0 if m[2] else q0+1,d-1,-MATE-1,-a,1)
    if AB[0]:break
    ns[m]=s;a=max(a,s)
   else:
    bm=max(ns,key=ns.get)
    mv.sort(key=lambda m:-ns.get(m,0))
    continue
   break
 ms="".join(chr(97+F[s])+chr(49+R[s]) for s in pth(bm[0],bm[1],bm[2],B,W))
 L=g["legal_moves"];return ms if ms in L else L[0]
def post(p,b):
 try:return json.load(U.urlopen(U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
 except Exception as e:sys.exit(e)
w=d=l=0
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g)})
 o=g["outcome"];w+=o=="win";d+=o=="draw";l+=o=="loss"
try:open((os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")+"/e.txt","w").write(f"{w}-{d}-{l}")
except:pass
