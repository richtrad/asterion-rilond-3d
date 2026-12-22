"""Rilond. X na východ, Y na jih, Z vzhůru, jednotka původního plánu 100/107 m."""
from math import *
from pathlib import Path
import numpy as np, cv2, json, os, random, struct, time
from shapely.geometry import Polygon, LineString, Point, box as rect
from shapely import contains_xy
from shapely.affinity import rotate
from collections import defaultdict, Counter
R=Path(__file__).resolve().parents[1];os.chdir(R)
cv2.setNumThreads(3)
random.seed(845);pick=random.choice;U=random.uniform;N=random.randint
s=100/107
def run(f):exec(compile((R/'Zdroj'/f).read_text(encoding='utf8'),f,'exec'),globals())
def save(f,data):Path(f).write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'),default=float),encoding='utf8')
def rot(x,y,a):return (x*cos(a)-y*sin(a),x*sin(a)+y*cos(a))
# pigmenty s kódem pro materiál
C={}
for row in """omitka 0 e9c38b f8e1ae e2a577 cb795d cda372 f4d4a3 f2e4cc d79958 f6c992 f2d5b9 b7764e
bila 0 fff6dc
mramor 1 f7ecd2
cerny 2 242835
kov 3 e4ab41 c8803b 997554 688f89
krytina 4 93513e c26043 317678 216271 637e77
drevo 5 5a3223 825332 a47142 c29567 513428 42281f
listi 6 53723b 759342 395c35 94a749 b4b951 406541 657c40 9aa561
pramen 7 41b5be
dlazba 8 c29c78
travnik 9 97a458
desky 11 e6c69d 
sklo 12 274859
kamen 13 d4a272 e5ba85 b4865f ad7951 f2d4a4 be8965 
prach 14 d1ad77
stary 15 a87955 d3a477 c79876 b6876c
hlina 16 b99066
svetlo 17 ffaf4b
alabastr 18 ffe3a1
piskovec 19 c69a68
skala 21 9f684e b17c59 c78c5c d6a06b c89163 a7694f 7b5142 d7ac7d
spára 21 664036 8e5840 
obklad 20 14797b 204f7c 9a422d 2d8e86
platno 0 9b332c b64b30 345c7a 198587 e9aa36 ecdaaa 884060 6c8853 683c36 354c59 382d37
piskoty 0 b4784c 754832 ce9669 523224 f1bd84
kvet 0 ce4977 c44e35 edb737 9061ac f9dfca""".splitlines():
 n,k,*cs=row.split();globals()[n]=[n+str(i) for i in range(len(cs))] if len(cs)>1 else n
 for i,c in enumerate(cs):C[n+str(i) if len(cs)>1 else n]=[*bytes.fromhex(c),int(k)]
iv=bila;gd,cu,br,pat=kov; oak,ced,wood,honey,old,dark=drevo; stone,pale,base,rust,cream,och=kamen; blue,navy,red,jade=obklad; water=pramen; white=mramor;black=cerny
# One mesh per reusable component, up to three additive detail levels.
objs={};inst=defaultdict(list);coll=[];walk=[];spots=[];detail={};foot=[];ways=[];parks=[];counts=Counter()
fout=open('tmp/geo.bin','wb')
def write(arr):
 off=fout.tell();fout.write(np.ascontiguousarray(arr).tobytes());return off
class G:
 def __init__(self,name,limit=4000):
  self.name=name;self.limit=limit;self.buf=[([],[],[]) for _ in range(3)];self.l=0;self.blocks=[];self.t=(0,0,0,0);self.visits=[]
 def lvl(self,n):self.l=n
 def p(self,x,y,z):
  a,b,h,r=self.t
  return (a+x*cos(r)-y*sin(r),b+y*cos(r)+x*sin(r),h+z)
 def sub(self,x=0,y=0,z=0,a=0):
  t0=self.t;self.t=(*self.p(x,y,z),t0[3]+a);return t0
 def shape(self,vs,fs,m):
  v,f,c=self.buf[self.l];o=len(v)
  v.extend(self.p(*p) for p in vs);c.extend([C[m]]*len(vs))
  for q in fs:
   for j in range(1,len(q)-1):f.append((o+q[0],o+q[j],o+q[j+1]))
 def face(self,ps,m):self.shape(ps,[list(range(len(ps)))],m)
 def block(self,x,y,w,d,a=0):self.blocks.append([*self.p(x,y,0)[:2],w,d,a+self.t[3]])
 def box(self,x,y,z,w,d,h,m,a=0,hit=False):
  if hit:self.block(x,y,w,d,a)
  u=cos(a)*w*.5;v=sin(a)*w*.5;l=-sin(a)*d*.5;k=cos(a)*d*.5
  self.shape([(x+i*u+j*l,y+i*v+j*k,t) for t in (z,z+h) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
 def turn(self,x,y,prof,m,n=12,cap=True,b=0,e=tau):
  v=[(x+r*cos(b+i*(e-b)/n),y+r*sin(b+i*(e-b)/n),z) for z,r in prof for i in range(n+1)]
  f=[(j,j+1,j+n+2,j+n+1) for k in range(len(prof)-1) for i in range(n) for j in [k*(n+1)+i]]
  if cap:
   f+=[tuple(reversed(range(n))),tuple(range(len(v)-n-1,len(v)-1))]
  self.shape(v,f,m)
 def cyl(self,x,y,z,r,h,m,n=12,hit=False):
  self.turn(x,y,[(z,r),(z+h,r)],m,n)
  if hit:self.block(x,y,1.76*r,1.76*r)
 def orb(self,x,y,z,w,d,h,m,n=8):
  self.shape([(x+w*cos(j*pi/5)*cos(i*tau/n),y+d*cos(j*pi/5)*sin(i*tau/n),z+h*sin(j*pi/5)) for j in [-2.49,-1.5,-.5,.5,1.5,2.49] for i in range(n)],[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(5) for i in range(n)],m)
 def rod(self,p,q,r,m,n=6,r2=None):
  x,y,z=p;dx=q[0]-x;dy=q[1]-y;dz=q[2]-z;t=atan2(dy,dx);u=atan2(dz,hypot(dx,dy))
  a=(-sin(t),cos(t),0);b=(-cos(t)*sin(u),-sin(t)*sin(u),cos(u))
  vs=[tuple(pt[j]+rad*(a[j]*cos(i*tau/n)+b[j]*sin(i*tau/n)) for j in range(3)) for pt,rad in [(p,r),(q,r2 if r2!=None else r)] for i in range(n)]
  self.shape(vs,[(i,(i+1)%n,n+(i+1)%n,i+n) for i in range(n)]+[tuple(reversed(range(n))),tuple(range(n,2*n))],m)
 def done(self):
  assert self.name not in objs,self.name
  out=[]
  for v,f,c in self.buf:
   if not v:out.append(None);continue
   assert len(v)==len(c)
   if len(v)>50000:print(self.name,len(v),len(f),flush=True)
   p=np.array(v,'f'); p=p[:,[0,2,1]].copy()
   out.append([write(p),write(np.asarray(c,'u1')),write(np.asarray(f,'<u4')),len(v),len(f)*3])
  objs[self.name]=[self.limit,out,self.blocks];self.buf=None
  return self.name
def place(model,x,y,z=None,a=0,sx=1,sy=None,sz=None,cat='Ulice',solid=True):
 if isinstance(model,G):model=model.done()
 if z is None:z=H(x,y)
 sy=sx if sy is None else sy;sz=sx if sz is None else sz
 inst[model].append([x,y,z,a,sx,sy,sz,cat])
 if solid:
  for i,j,w,d,b in objs[model][2]:
   u,v=rot(i*sx,j*sy,a);coll.append([x+u,y+v,w*sx,d*sy,a+b])
 counts[cat]+=1
def hull(x,y,w,d,a=0):
 p=rect(x-w/2,y-d/2,x+w/2,y+d/2)
 return rotate(p,a,use_radians=True) if a else p
def visit(name,x,y,tx,ty,note='',pitch=3,high=0,cat=''):
 spots.append(dict(title=name,x=x,y=y,tx=tx,ty=ty,pitch=pitch,note=note,high=high,group=cat))
def surface(x,y,w,d,z,a=0,slope=0):
 walk.append([x,y,w,d,z,a,slope])
def paint(x,y,w,d,m=desky,a=0):
 parks.append([x,y,w,d,a,m])
def road(w,*points,m=dlazba):
 ways.append([w,points,m])
run('teren.py')
run('konvent.py')
run('detail.py')
run('stavby.py')
run('vybava.py')
run('ornament.py')
run('remesla.py')
run('namesti.py')
run('skala.py')
run('pevnosti.py')
run('reky.py')
run('ctvrti.py')
extras()
vrstvy()
relief()
city_detail()
ateliers()
run('zastaveni.py')
fout.close()
D=dict(scale=s,objects=objs,inst=inst,coll=coll,walk=walk,ways=ways,areas=parks,foot=foot,spots=spots,land=landinfo,river=rivers,ids=detail,palette=C)
save('tmp/model.json',D)
print('Sítě, instance, zastávky, kolize, vrcholy, trojúhelníky:',len(objs),sum(map(len,inst.values())),len(spots),len(coll),sum(k[3] for _,ll,_ in objs.values() for k in ll if k),sum(k[4]//3 for _,ll,_ in objs.values() for k in ll if k),counts,flush=True)

