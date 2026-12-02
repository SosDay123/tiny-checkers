import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(str(e.code))
RC=[(i//4,(i%4)*2+(i//4&1))for i in range(32)]
IX={(r,f):r*4+f//2 for r in range(8)for f in range(8)if(r+f)%2==0}
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
ST=[];JP=[]
for i,(r,f)in enumerate(RC):
 st=[];jp=[]
 for d,(dr,df)in enumerate(D):
  j=IX.get((r+dr,f+df));k=IX.get((r+2*dr,f+2*df))
  if j is not None:st.append((d,j))
  if k is not None:jp.append((d,j,k))
 ST.append(st);JP.append(jp)
def dirs(p):
 return(0,1,2,3)if abs(p)==2 else(2,3)if p>0 else(0,1)
def jc(b,i,p,path,out):
 ext=0
 for d,mid,land in JP[i]:
  q=b[mid]
  if d in dirs(p)and q and q*p<0 and not b[land]:
   ext=1;b[i]=0;b[mid]=0;b[land]=p;r=RC[land][0]
   if abs(p)==1 and r in(0,7):out.append(path+[land])
   elif not jc(b,land,p,path+[land],out):out.append(path+[land])
   b[i]=p;b[mid]=q;b[land]=0
 return ext
def gen(b,s):
 caps=[]
 for i,p in enumerate(b):
  if p*s>0:jc(b,i,p,[i],caps)
 if caps:return caps
 ms=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d,t in ST[i]:
    if d in dirs(p)and not b[t]:ms.append([i,t])
 return ms
def do(b,m):
 b=b[:];p=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  ra,fa=RC[a];rc,fc=RC[c]
  if abs(ra-rc)==2:b[IX[((ra+rc)//2,(fa+fc)//2)]]=0
 r=RC[m[-1]][0]
 b[m[-1]]=p*2 if abs(p)==1 and r in(0,7)else p
 return b
def iscap(m):
 return len(m)>1 and abs(RC[m[1]][0]-RC[m[0]][0])==2
def ev(b):
 s=0
 for i,p in enumerate(b):
  if not p:continue
  r,f=RC[i];a=r if p>0 else 7-r
  if abs(p)==1:v=100+5*a+(12 if a==6 else 4 if a==5 else 0)+(5 if a==0 else 0)+(3 if 2<=f<=5 else 0)
  else:v=170+int(7-abs(r-3.5)-abs(f-3.5))
  s+=v if p>0 else -v
 return s
class TO(Exception):pass
ND=[0];BUD=9000;TT={}
def sr(b,s,dep,al,be,nc,ply):
 ND[0]+=1
 if ND[0]>BUD:raise TO
 if nc>=40:return 0
 ms=gen(b,s)
 if not ms:return -9999+ply
 cap=iscap(ms[0])
 if dep<=0 and not cap:return s*ev(b)
 a0=al;key=(tuple(b),s,dep,nc);hit=TT.get(key)
 if hit:
  v,fl,bm=hit
  if fl==0:return v
  if fl==1:al=max(al,v)
  else:be=min(be,v)
  if al>=be:return v
 else:bm=None
 a0=al;b0=be
 def key(m):
  t=0
  for a,c in zip(m,m[1:]):
   ra,fa=RC[a];rc,fc=RC[c]
   if abs(ra-rc)==2:t+=abs(b[IX[((ra+rc)//2,(fa+fc)//2)]])
  return -t
 ms.sort(key=key)
 if bm in ms:ms.remove(bm);ms.insert(0,bm)
 best=-100000;bm=None
 for m in ms:
  v=-sr(do(b,m),-s,dep-1,-be,-al,0 if cap else nc+1,ply+1)
  if v>best:best=v;bm=m
  if best>al:al=best
  if al>=be:break
 TT[key]=(best,0 if a0<best<b0 else 1 if best>=b0 else 2,bm)
 return best
def choose(pos,legal):
 global BUD
 f=pos.split();bd=[{"b":1,"B":2,"w":-1,"W":-2,".":0}[c]for c in f[0]]
 s=1 if f[1]=="b"else-1;nc=int(f[2])
 def sq(x):return IX[(int(x[1])-1,ord(x[0])-97)]
 paths=[[sq(m[i:i+2])for i in range(0,len(m),2)]for m in legal]
 if len(paths)==1:return legal[0]
 ND[0]=0;TT.clear();best=paths[0]
 BUD=5500+700*sum(1 for x in bd if x)
 for dep in range(1,40):
  try:
   bv=-100000;cur=best;al=-100000
   for m in[best]+[x for x in paths if x is not best]:
    v=-sr(do(bd,m),-s,dep-1,-100000,-al,0 if iscap(m)else nc+1,1)
    if v>bv:bv=v;cur=m
    if bv>al:al=bv
   best=cur
  except TO:break
 return"".join("abcdefgh"[RC[i][1]]+str(RC[i][0]+1)for i in best)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
print("done",file=sys.stderr)
