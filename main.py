import os,sys
CACHE={}
def tables(n):
 t=CACHE.get(n)
 if t is None:
  peers=[];units=[]
  for r in range(n):
   units.append(tuple(r*n+c for c in range(n)))
   units.append(tuple(r+c*n for c in range(n)))
  for i in range(n*n):
   r,c=divmod(i,n)
   peers.append(tuple([r*n+j for j in range(n) if j!=c]+[j*n+c for j in range(n) if j!=r]))
  cu=tuple((2*(i//n),2*(i%n)+1) for i in range(n*n))
  gk=tuple(~((1<<lo)-1) for lo in range(n+1))
  lk=tuple((1<<(hi-1))-1 if hi else 0 for hi in range(n+1))
  t=(peers,tuple(units),cu,gk,lk);CACHE[n]=t
 return t

def solve(n,grid,ineq):
 peers,units,cu,gk,lk=tables(n)
 full=(1<<n)-1
 dom=[full if v==0 else 1<<(v-1) for v in grid]
 greater=[[] for _ in range(n*n)];lesser=[[] for _ in range(n*n)]
 for a,b in ineq:
  greater[a].append(b);lesser[b].append(a)
 order=list(range(n*n))
 deg=[len(greater[i])+len(lesser[i]) for i in order]
 order.sort(key=deg.__getitem__,reverse=True)
 def prop(dom,stack,init=False):
  inq=bytearray(n*n);du=bytearray(2*n)
  if init:
   for u in range(2*n):du[u]=1
  for i in stack:
   inq[i]=1;du[cu[i][0]]=1;du[cu[i][1]]=1
  while True:
   while stack:
    i=stack.pop();inq[i]=0;d=dom[i]
    if not d:return False
    if d&(d-1)==0:
     nd=~d
     for p in peers[i]:
      if dom[p]&d:
       dom[p]&=nd
       if not dom[p]:return False
       if not inq[p]:inq[p]=1;stack.append(p)
       du[cu[p][0]]=1;du[cu[p][1]]=1
    keep=gk[(d&-d).bit_length()]
    for b in greater[i]:
     if dom[b]&~keep:
      dom[b]&=keep
      if not dom[b]:return False
      if not inq[b]:inq[b]=1;stack.append(b)
      du[cu[b][0]]=1;du[cu[b][1]]=1
    keep=lk[d.bit_length()]
    for a in lesser[i]:
     if dom[a]&~keep:
      dom[a]&=keep
      if not dom[a]:return False
      if not inq[a]:inq[a]=1;stack.append(a)
      du[cu[a][0]]=1;du[cu[a][1]]=1
   changed=False
   for ui,unit in enumerate(units):
    if not du[ui]:continue
    du[ui]=0;once=0;twice=0
    for i in unit:
     d=dom[i];twice|=once&d;once|=d
    if once!=full:return False
    hs=once&~twice
    while hs:
     bit=hs&-hs;hs^=bit
     for i in unit:
      if dom[i]&bit:
       if dom[i]!=bit:
        dom[i]=bit;changed=True
        if not inq[i]:inq[i]=1;stack.append(i)
        du[cu[i][0]]=1;du[cu[i][1]]=1
       break
   if not changed and not stack:return True
 def search(dom,stack,init=False):
  if not prop(dom,stack,init):return None
  bi=-1;bc=99;bd=0
  for i in order:
   d=dom[i];c=d.bit_count()
   if 1<c<bc:bc=c;bi=i;bd=d
   if bc==2:break
  if bi<0:return dom
  while bd:
   bit=bd&-bd;bd^=bit
   nd=dom[:];nd[bi]=bit
   r=search(nd,[bi])
   if r is not None:return r
  return None
 r=search(dom,list(range(n*n)),True)
 return [d.bit_length() for d in r]

def main():
 idir=os.environ.get('MAKEFUN_INPUT_DIR','/input')
 odir=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 try:
  names=[x for x in os.listdir(idir) if x.endswith('.in')]
 except OSError:
  names=[]
 if names:
  name=names[0]
  with open(os.path.join(idir,name),'rb') as f:data=f.read()
 else:
  name=None;data=sys.stdin.buffer.read()
 a=list(map(int,data.split()));p=1
 out=[]
 for _ in range(a[0] if a else 0):
  n=a[p];k=a[p+1];p+=2
  grid=a[p:p+n*n];p+=n*n
  ineq=[]
  for _ in range(k):
   ineq.append((a[p]*n+a[p+1],a[p+2]*n+a[p+3]));p+=4
  sol=solve(n,grid,ineq)
  for r in range(n):
   out.append(' '.join(map(str,sol[r*n:(r+1)*n])))
 text='\n'.join(out)+'\n' if out else ''
 if name:
  os.makedirs(odir,exist_ok=True)
  with open(os.path.join(odir,name[:-3]+'.out'),'w') as f:f.write(text)
 else:
  sys.stdout.write(text)
main()
