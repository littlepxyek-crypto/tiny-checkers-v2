import json,os,sys,urllib.request as U,urllib.error as UE
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
ST=[[]for _ in range(32)]
JP=[[]for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d,(dr,df)in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   j=r1*4+(f1-r1%2)//2;ST[i].append((d,j))
   r2,f2=r+2*dr,f+2*df
   if 0<=r2<8 and 0<=f2<8:JP[i].append((d,j,r2*4+(f2-r2%2)//2))
def jp(b,s,p,pa,cp,o):
 g=0
 for d,m,l in JP[s]:
  if abs(p)==1 and(d<2)!=(p>0):continue
  if b[m]*p<0 and b[l]==0:
   g=1;t=b[m];b[s]=0;b[m]=0;b[l]=p
   if abs(p)==1 and l//4 in(0,7):o.append((pa+[l],cp+[m]))
   else:jp(b,l,p,pa+[l],cp+[m],o)
   b[s]=p;b[m]=t;b[l]=0
 if not g and cp:o.append((pa,cp))
def mv(b,sd):
 cp,qt=[],[]
 for s in range(32):
  p=b[s]
  if p*sd<=0:continue
  jp(b,s,p,[s],[],cp)
  for d,j in ST[s]:
   if abs(p)==1 and(d<2)!=(p>0):continue
   if b[j]==0:qt.append(([s,j],[]))
 return cp,qt
def ap(b,m):
 pa,cp=m;po=b[pa[0]];sv=[b[c]for c in cp];b[pa[0]]=0
 for c in cp:b[c]=0
 p=po
 if abs(p)==1 and pa[-1]//4 in(0,7):p=2 if p>0 else-2
 b[pa[-1]]=p
 return po,sv
def un(b,m,sv):
 pa,cp=m;b[pa[0]]=sv[0];b[pa[-1]]=0
 for c,v in zip(cp,sv[1]):b[c]=v
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r,f=i//4,(i%4)*2+(i//4)%2
  if abs(p)==2:v=285+(10 if 1<f<6 and 1<r<6 else 2)
  else:
   a=r if p>0 else 7-r
   v=100+5*a+(6 if 1<f<6 else-4 if f%7==0 else 0)+(8 if a==0 else 0)
  s+=v if p>0 else-v
 return s+int(s*(24-n)/96)
TT={};ND=0;BG=24000;M=100000
def od(b,ms):return sorted(ms,key=lambda m:-sum(10*abs(b[c])+5 for c in m[1])-(4 if abs(b[m[0][0]])==1 and m[0][-1]//4 in(0,7)else 0))
def qs(b,sd,nc,a,be,pl):
 global ND;ND+=1
 if ND&1023==0 and ND>BG:raise TimeoutError
 if nc>=40:return 0
 cp,_=mv(b,sd)
 if not cp:return sd*ev(b)
 bs=-M
 for m in od(b,cp):
  sv=ap(b,m);v=-qs(b,-sd,0,-be,-a,pl+1);un(b,m,sv)
  if v>bs:
   bs=v
   if v>a:
    a=v
    if a>=be:break
 return bs
def sr(b,sd,dp,nc,a,be,pl):
 global ND;ND+=1
 if ND&1023==0 and ND>BG:raise TimeoutError
 if nc>=40:return 0
 cp,qt=mv(b,sd)
 if not cp and not qt:return-M+pl
 if dp<=0:return qs(b,sd,nc,a,be,pl)if cp else sd*ev(b)
 k=(tuple(b),sd,min(nc,39))
 e=TT.get(k);tm=None
 if e:
  d0,v0,fl,tm=e
  if d0>=dp:
   if fl==0:return v0
   if fl==1:a=max(a,v0)
   else:be=min(be,v0)
   if a>=be:return v0
 ms=cp if cp else qt
 ms=sorted(ms,key=lambda m:0 if m[0]==tm else 1)if tm else od(b,ms)
 bs=-M;bm=None;a0=a
 for i,m in enumerate(ms):
  sv=ap(b,m);n2=0 if cp else nc+1;r=dp-1
  if i:
   if not cp and dp>2 and i>2:r-=1
   v=-sr(b,-sd,r,n2,-a-1,-a,pl+1)
   if v>a:
    if r<dp-1:v=-sr(b,-sd,dp-1,n2,-a-1,-a,pl+1)
    if a<v<be:v=-sr(b,-sd,dp-1,n2,-be,-a,pl+1)
  else:v=-sr(b,-sd,r,n2,-be,-a,pl+1)
  un(b,m,sv)
  if v>bs:
   bs=v;bm=m
   if v>a:
    a=v
    if a>=be:break
 if len(TT)>3e5:TT.clear()
 TT[k]=(dp,bs,(bs>=be)+(bs<=a0)*2,bm[0]if bm else None)
 return bs
def ch(po,lg,pl):
 global ND,BG
 z=po.split();b=[0]*32;cv={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 np=0
 for i,c in enumerate(z[0]):
  b[i]=cv[c];np+=c!='.'
 sd=1 if z[1]=='b'else-1;nc=int(z[2])
 cp,qt=mv(b,sd);ms=cp if cp else qt
 bn={"".join(nm(x)for x in m[0]):m for m in ms}
 cd=[n for n in bn if n in lg]
 if not cd:return lg[0]
 if len(cd)==1:return cd[0]
 BG=(7000 if pl<120 else 4000 if pl<220 else 2500)*(2 if np<=10 else 1)
 ND=0;best=cd[0]
 try:
  for dp in range(2,40):
   cur=best;bv=-M;a=-M
   for m in od(b,[bn[c]for c in cd]):
    n="".join(nm(x)for x in m[0]);sv=ap(b,m)
    v=-sr(b,-sd,dp-1,0 if cp else nc+1,-M,-a,1);un(b,m,sv)
    if v>bv:bv=v;cur=n
    if v>a:a=v
   best=cur
   if ND>BG:break
 except TimeoutError:pass
 return best
def post(p,bo):
 q=U.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as r:return json.load(r)
 except UE.HTTPError:sys.exit(p)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"],g["plies"])})
