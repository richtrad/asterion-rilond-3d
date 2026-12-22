"""Skalní ostroh. Líc navazuje po třech stranách na návrší Citadely.
Hornina a průběh vrstev jsou interpretací rytiny, nikoli geologickým zjištěním."""
def vrstvy():
 state=random.getstate();random.seed(743)
 # Odsazení podle os dvojic úseků, aby se v nárožích neotevřely trhliny.
 line=[(1670,813),(1674,831),(1748,1017),(1696,1150),(1629,1171),(1466,1166),(1466,968),(1506,967),(1510,831),(1512,811)]
 dirs=[]
 for i,p in enumerate(line):
  a,b=np.array(line[max(0,i-1)],float),np.array(line[min(i+1,len(line)-1)],float)
  u=p-a;v=b-p
  if i==0:u=v
  if i==len(line)-1:v=u
  u=u/np.linalg.norm(u);v=v/np.linalg.norm(v)
  nx0,ny0=(u+v)/(1+sum(u*v))
  dirs.append((ny0,-nx0))
 curve=[];d=0
 for i in range(len(line)-1):
  x,y=line[i];dx=line[i+1][0]-x;dy=line[i+1][1]-y
  l=hypot(dx,dy);n=ceil(l/1.53)
  for j in range(n):
   t=j/n;ux,uy=[a*(1-t)+b*t for a,b in zip(dirs[i],dirs[i+1])]
   curve.append((x+t*dx,y+t*dy,ux,uy,d+t*l))
  d+=l
 levels=[(-3,48),(5.2,45),(8.2,40),(11,34),(11.5,31),(13.88,30),(14.55,31),(15,30.5),(19,29.3),(19.9,27.2),(21.64,27.1),(22.44,28.8),(24.65,28.42),(25.1,26.8),(26.42,25.9),(27,27.41),(31.46,26.77),(32.09,24.21),(32.78,24.43),(33.16,25.93),(34.86,25.57),(35.27,24.74),(39.55,24.2),(40.71,21.82),(41.23,23.2),(43.32,22.94),(44.12,19.1),(44.61,18.3),(45.51,18.97),(47.96,17.92),(49.25,15.78),(49.85,10.82),(50.05,2),(49.7,-3)]
 order=[2,2,1,1,5,6,0,3,2,0,6,2,3,1,6,3,4,0,6,2,1,2,1,5,3,0,1,6,3,4,2,7,3,0]
 n=len(levels);last=None;chunks=0
 for j,(x,y,ux,uy,s0) in enumerate(curve):
  if j%48==0:g=G('Skalisko • řez %02d'%chunks,3600);chunks+=1
  t=max(0,min(1,(y-818)/52))
  pts=[];joint=abs(sin(.27*s0+.64*sin(.7*s0)))**16
  for k,(h,r) in enumerate(levels):
   depth=(3.47*sin(s0*.1)+2.12*sin(.22*s0+h*.023)+2.47*sin(.063*s0+h*.161)+1.2*sin(s0*.66+h*.069)+.77*sin(s0*1.61+h*.29)-joint*3.1)
   fault=3.47*sin(s0*.068)+3.6*sin(s0*.051+h*.067)+2.36*sin(.31*s0+h*.023)+1.44*sin(s0*1.17+h*.121)
   off=r+(depth+fault)*min(1.,max(.14,r*.06))*min(1.04,max(.12,(51-h)*.16))+U(-.68,.78)
   if h<9:off+=4*sin(.15*s0)+U(0,4)
   if h<46:off=max(off,23*(1-min(1,max(0,(h-5)/41)))+2.35*sin(.14*s0)+2.25)
   if h>=46:off=min(22.5,max(off,3))
   if ux<-.84 and 990<y<1148 and h>=39:off=min(off,6.21+(50-h)*1.06)
   if h>45 and ux<-.85 and 984<y<1151:off-=max(0,r-4)*.43
   x0=x+ux*off;y0=y+uy*off
   z=h+min(1,max(0,50.13-h)*.15)*(2.13*sin(s0*.042+h*.07)+.986*sin(s0*.126)+.47*sin(s0*.36+h*.21)+U(-.27,.27)+1.88*tanh(4*sin(s0*.073+h*.015)))
   z=6+(z-6)*t-1.6*(1-t)
   if h<7:z+=U(-1.3,1.3)
   pts.append((x0,y0,z))
  if last is not None:
   for k in range(n-1):
    m=skala[order[k]]
    if joint>.88 and levels[k][0]<46:m=pick(spára)
    if k==28 and j%4==0:m=skala[1]
    g.shape([last[k],pts[k],pts[k+1],last[k+1]],[(0,1,2),(0,2,3)] if j%2 else [(0,1,3),(3,1,2)],m)
  last=pts
  if j%48==47 or j+1==len(curve):place(g,0,0,0,cat='Citadela • skála')
  if y<879 or j%3!=0:continue
  # Záchytný pás na úpatí brání průchodu za modelované skalní čelo.
  coll.append([x+ux*34,y+uy*34,10.2,12.4,atan2(uy,ux)])
  # erodované úpatí a sutě
  b=G('Suťový kužel %03d'%j,930)
  for k in range(N(13,31)):
   rad=U(35,59);f=U(-6,6);a=x+ux*rad+uy*f;c=y+uy*rad-ux*f
   if a<1400 or H(a,c)<3:continue
   z=H(a,c);w=U(.12,.98)*(3.22 if rad<43 and k%3==0 else .87)
   if k%4==0 and w<.89:weed(b,a,c,z,14)
   b.l=0 if w>1.17 else 1 if w>.46 else 2
   m=pick(skala[:6]);p=U(.33,1.42)
   b.turn(a,c,[(z-w*.62,w*.91),(z+w*.36*p,w),(z+w*.83*p,w*.7),(z+w*p,w*.5)],m,N(4,7))
   if w>1.51:b.block(a,c,w*1.38,w*1.38)
  if any(len(arr[0]) for arr in b.buf):place(b,0,0,0,cat='Citadela • suť')
  # Skalní lavice s postupným vyklíněním
  if U(0,1)<(.19+.15*sin(s0*.069)) and not 670<s0<688:
   a,c,z=pts[8];r=U(4.01,13.67);h=U(5,17)
   b=G('Odtržená lavice %03d'%j,2560)
   rings=[];q=N(7,11);lean=U(-4,4);broad=U(.56,1.52);profile=[U(.68,1.26) for _ in range(q)]
   for k,(dh,t0) in enumerate([(-17,1.36),(-5,1.21),(-2,1.01),(h*.22,1.11),(h*.34,.93),(h*.41,.98),(h*.88,.87),(h,.71)]):
    row=[(r*profile[i]*t0*cos(2*pi*i/q)*broad+U(-.81,.81)+lean*dh/h,r*profile[i]*.76*t0*sin(2*pi*i/q)+U(-.77,.74)-.14*dh,dh+U(-1.16,1.26)) for i in range(q)]
    if rings:
     for i in range(q):b.face([rings[-1][i-1],rings[-1][i],row[i],row[i-1]],skala[[1,2,1,2,1,5,4,3][k]])
    rings.append(row)
   b.face(row,skala[7])
   place(b,a,c,z,atan2(ux,-uy),cat='Citadela • skála')
 # Souvislá pěšina pod útesem, rozvolněný břeh
 for y in range(912,1151,8):
  for j in range(2):
   x=U(1375,1413)
   if H(x,y)>1.9:tree(x,y,pick([0,2,2]),U(.31,.77))
 random.setstate(state)
def parapet(g,x,y,w,z):
 for h in [0,.87]:g.box(x,y,z+h,w,.47,.137,cream)
 for i in range(int(w/.45)):
  v=x-w/2+.24+i*.45
  g.turn(v,y,[(z+.12,.126),(z+.18,.135),(z+.26,.069),(z+.6,.116),(z+.72,.063),(z+.89,.121)],pale,7)
 for v in [x-w/2,x+w/2]:
  g.box(v,y,z,.51,.51,1.14,stone)
  g.box(v,y,z+1.12,.64,.64,.1,cream)
 g.block(x,y,w,.45)
def riverside():
 # X na jih, Y k řece. Jihozápadní palác otevřený nad skálou.
 g=start('Palác • vyhlídková terasa',1477,1068,146,35,WEST)
 g.box(0,0,-1.69,146,35,1.85,desky)
 g.sub(0,6,0)
 g.box(0,11.42,-.57,146,.664,.58,stone)
 for i in range(20):
  u=(i-9.5)*7.3
  parapet(g,u,11.18,7.3,.16)
  g.box(u,11.86,-1.92,7.28,.36,.25,cream)
  g.box(u,11.84,-1.67,7.28,.33,.32,blue)
  g.box(u,11.87,-1.35,7.28,.37,.14,gd)
  g.box(u,11.94,-1.18,7.28,.46,.39,pale)
  # klenuté vyložení na konzolách
  for h in range(6):g.box(u-3.65,10+h*.35,-5.24+h*.58,1.19+h*.18,1.38+h*.1,.59,base if h%2 else stone)
  g.l=1
  for j in range(15):
   x=u+(j-7)*.481
   g.box(x,9.86,.163,.334,.334,.017,blue if j%2 else red,pi/4)
  g.l=0
 g.sub(0,-6,0)
 for i in [-1,1]:
  for j in [-1,1]:
   t=g.sub(i*45,3.54,0)
   if j>0:
    for m in (-1,1):
     for n in (-1,1):pillar(g,m*4.3,n*3.1,.16,5.25,.33,white)
    for k in np.arange(-5,5.16,.47):g.box(k,0,5.61,.173,7.7,.176,ced)
    for k in [-3.1,3.1]:g.box(0,k,5.31,10.57,.29,.34,old)
    table(g,0,0,.16,True)
   g.t=t
  for k in range(7):
   v=12+i*2
   pot(g,i*(9+k*5.1),-.77,.16,.74,jade if k%2 else red)
   g.orb(i*(9+k*5.1),-.77,1.61,.91,.86,.78,listi[1])
 for u in [-65,-34,0,34,65]:
  lamp(g,u,16.7,.12)
 place(g,1477,1068,50,WEST,cat='Citadela • palác')
 surface(1477,1068,146,35,50.16,WEST)
 paint(1484,1068,22,146,desky)
 for x,y in [(1475,986),(1475,1151)]:wall(x,y-8,x,y+8,7.4,6.83)

