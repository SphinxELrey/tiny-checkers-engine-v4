import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL","")
F="abcdefgh"
A=[""]*32;S=[-1]*128;J=[-1]*128
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;A[i]=F[f]+str(r+1)
 for d in range(4):
  a=d//2*2-1;b=d%2*2-1;k=i*4+d;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[k]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[k]=x*4+y//2
D={1:(2,3),-1:(0,1),2:range(4),-2:range(4)}
def V(r,f):return 100+5*r+8*(r==0)+4*(2<=f<=5)*(3<=r<=4)-3*(f in(0,7))
def K(r,f):return 300+6*(2<=f<=5)*(2<=r<=5)
def ev(b):
 s=m=n=0;Bm=[];Wm=[]
 for q,p in enumerate(b):
  if p:
   r=q//4;f=(q%4)*2+r%2
   v=V(r,f)if p==1 else K(r,f)if p==2 else-V(7-r,f)if p==-1 else-K(7-r,f)
   s+=v;n+=1;a=(100,300)[abs(p)>1];m+=(a,-a)[p<0]
   if p==1:Bm.append((r,f))
   elif p==-1:Wm.append((r,f))
 if m:s+=m*(24-n)//64
 for A,C,k in((Bm,Wm,40),(Wm,Bm,-40)):
  for r,f in A:
   if r>4 if k>0 else r<3:
    for u,g in C:
     if(u-r)*k>0 and abs(g-f)<2:break
    else:s+=k
 return s
def C(b,q,p):
 o=[];t=[q];c=[]
 def d(s):
  a=0
  for e in D[p]:
   x=S[s*4+e];y=J[s*4+e]
   if x<0 or y<0 or b[y]:continue
   if not(z:=b[x])or(z>0)==(p>0):continue
   a=1;b[x]=0;b[s]=0;b[y]=p;t.append(y);c.append((x,z))
   if(p==1)*(y>27)+(p==-1)*(y<4):o.append((tuple(t),tuple(c)))
   else:d(y)
   t.pop();c.pop();b[x]=z;b[s]=p;b[y]=0
  if not a and len(t)>1:o.append((tuple(t),tuple(c)))
 d(q);return o
def G(b,w):
 o=[]
 for q,p in enumerate(b):
  if p and(p>0)==(w>0):
   for e in D[p]:
    x=S[q*4+e];y=J[q*4+e]
    if x>=0<=y and not b[y] and(z:=b[x])and(z>0)!=(p>0):o.extend(C(b,q,p));break
 return o
def M(b,w):
 o=G(b,w)
 if o:return o
 q=[]
 for s,p in enumerate(b):
  if p and(p>0)==(w>0):
   for e in D[p]:
    if(t:=S[s*4+e])>=0 and not b[t]:q.append(((s,t),()))
 return q
def k(b,m):
 t,c=m;p=b[t[0]];b[t[0]]=0
 for q,_ in c:b[q]=0
 n=p+(p==1 and t[-1]>27)-(p==-1 and t[-1]<4)
 b[t[-1]]=n;return(n,n!=p,c)
def u(b,m,z):
 t,c=m;n,r,_=z;b[t[-1]]=0
 for q,p in c:b[q]=p
 b[t[0]]=n//2 if r else n
T={};L={};N=[0];B=10000
class X(Exception):pass
def q(b,w,a,e,p):
 N[0]+=1
 if N[0]>B:raise X
 s=w*ev(b)
 if s>=e:return e
 if s>a:a=s
 if p>24:return a
 o=G(b,w)
 if not o:return a
 o.sort(key=lambda m:-len(m[1]))
 for m in o:
  z=k(b,m);v=-q(b,-w,-e,-a,p+1);u(b,m,z);a=max(a,v)
  if a>=e:return e
 return a
def s(b,w,d,a,e,p):
 N[0]+=1
 if N[0]>B:raise X
 if d<=0:return q(b,w,a,e,p)
 y=(tuple(b),w);t=T.get(y);m=None
 if t:
  v,f,m=t[1],t[2],t[3]
  if t[0]>=d and(f==0 or(f==1 and v>=e)or(f==2 and v<=a)):return v
 o=M(b,w)
 if not o:return -100000+p
 if d<=2 and not o[0][1]:
  f=w*ev(b)+(260 if d==2 else 180)
  if f<=a:return f
 z={x[0] for x in L.get(p,())};t2=m if m is not None else()
 o.sort(key=lambda x:(x[0]!=t2,not x[1],-len(x[1]),x[0] not in z))
 g=-10**9;h=None;c=a
 for i,x in enumerate(o):
  z2=k(b,x);r=d-1-(i>3 and not x[1] and d>3);v=-s(b,-w,r,-e,-a,p+1)
  if r<d-1 and v>a:v=-s(b,-w,d-1,-e,-a,p+1)
  u(b,x,z2)
  if v>g:g=v;h=x
  if g>a:a=g
  if a>=e:
   if not x[1]:
    l=L.setdefault(p,[])
    if x not in l:l.insert(0,x);del l[2:]
   break
 f=2 if g<=c else(1 if g>=e else 0)
 T[y]=(d,g,f,h[0] if h else None)
 return g
def H(b,w):
 o=M(b,w)
 if not o:return None
 if len(o)==1:return "".join(A[x] for x in o[0][0])
 z=o[0];d=1
 while d<=14:
  N[0]=0
  try:
   r=[];a=-10**9
   for x in o:
    z2=k(b,x);v=-s(b,-w,d-1,-10**9,-a,1);u(b,x,z2);r.append((v,x))
    if v>a:a=v
   r.sort(key=lambda t:-t[0]);o=[y for _,y in r];z=o[0];d+=1
  except X:break
 return "".join(A[x] for x in z[0])
def P(p,y):
 q=R.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:return json.load(R.urlopen(q))
 except:return{"_e":1}
C2={".":0,"b":1,"B":2,"w":-1,"W":-2}
def main():
 while 1:
  g=P("/game",{})
  if g.get("status")=="done":break
  if "_e" in g:sys.exit(1)
  while g.get("status")=="your_move":
   f=g["position"].split();b=[C2[c] for c in f[0]];w=1-(f[1]=="w")*2
   v=H(b,w)
   if v not in g["legal_moves"]:v=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":v})
   if "_e" in g:sys.exit(1)
if __name__=="__main__":main()
