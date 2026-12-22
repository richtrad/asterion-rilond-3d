"""Konvent. Délky v souřadnicích plánu. Kresba určuje obrys, účel místností je návrh."""
def beam(g,p,q,w,m=oak):
 g.rod(p,q,w*.707,m,4)
def gear(g,x,y,h,r,m=br):
 for i in range(24):
  def xy(j,k=1):return (x+r*k*cos(j*pi/12),y,h+r*k*sin(j*pi/12))
  g.rod(xy(i),xy(i+1),.027+r*.04,m,6)
  if i%4==0:g.rod(xy(i),xy(i,0),.038,m,5)
def gable(g,w,d,z,rise,m=stary[1],cap=krytina[0],cut=None):
 # Dvě vrstvy krytiny, prkna, prázdná pole zřícené vazby.
 for i in (-1,1):
  y=i*d*.5
  g.shape([(x,y+v,h) for v in [-.27,.27] for x,h in [(-w/2,z),(w/2,z),(0,z+rise)]],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],m)
  for j in [-1,1]:
   beam(g,(j*w*.52,y,z-.18),(0,y,z+rise+.27),.37,pale)
   window(g,0,abs(y) if i==1 else y-.35,z+.42,1.3,2.1,dark,False,False) if i>0 and j>0 else None
  for k in range(3):
   g.box(i*(w/2-.28),0,z-.79+.255*k,.69+.145*k,d+.7,.256,[pale,base,cream][k])
 n=round(d/4.2)
 for j in range(n+1):
  y=(j/n-.5)*d
  g.l=1
  if not cut or j not in cut:
   beam(g,(-w/2,y,z-.06),(w/2,y,z-.06),.32,ced)
   beam(g,(0,y,z-.14),(0,y,z+rise-.09),.3,old)
  for i in [-1,1]:
   if cut and j in cut and i>0:continue
   beam(g,(0,y,z+rise),(i*w*.53,y,z-.49),.31,old)
   beam(g,(i*w*.088,y,z+.08),(i*w*.265,y,z+rise*.44),.23,ced)
   if j==n:continue
   g.l=0
   if cut and j+1 in cut and i>0:continue
   x=i*(w/2+.92);a=y-(.75 if not j else 0);b=y+d/n+(.75 if j==n-1 else 0)
   g.face([(x,a,z-.26),(x,b,z-.26),(0,b,z+rise+.11),(0,a,z+rise+.11)],cap)
   g.l=1
   for u in range(7):
    f=(u+.5)/7;g.box(x*f,(a+b)*.5,z+rise-(rise+.48)*f-.14,.177,b-a,.16,ced)
   g.l=2
   for u in range(5):beam(g,(0,y+d/n*u/5,z+rise-.12),(x,y+d/n*u/5,z-.53),.086,wood)
  g.l=0
 beam(g,(0,-d/2-1,z+rise+.15),(0,d/2+1,z+rise+.15),.41,cap)
def chips(g,x,y,z,w,h,m):
 # Nepravidelná mapa odkrytého jádra s odštěpenými bloky.
 l=g.l;g.l=max(1,l)
 n=27
 def px(j,r):
  a=tau*j/n
  return (x+w*r*cos(a),y,z+h*r*sin(a))
 p0=px(0,.71)
 for j in range(n):
  p1=px(j+1,U(.47,1.03)) if j+1<n else px(0,.71)
  g.face([p0,p1,(x,y-.008,z)],m);p0=p1
 g.l=2
 for j in range(9):
  xx=x+U(-w*.8,w*.8);zz=z+U(-h*.6,h*.6)
  g.box(xx,y,zz,U(.14,.66),U(.047,.094),U(.11,.29),pick([och,base,rust,stary[1]]))
 a=U(1.13,2.0);xx=x;zz=z
 for j in range(11):
  nx0=xx+U(-.19,.17);nz0=zz-h*.1
  g.face([(xx,y+.019,zz),(xx+.052,y+.019,zz),(nx0+.019,y+.016,nz0),(nx0,y+.016,nz0)],old)
  xx=nx0;zz=nz0
 g.l=l
def vine(g,x,y,z,h,n=6):
 l=g.l;g.l=1
 for b in range(n):
  xx=x+U(-1.6,1.6);yy=y+U(.018,.2);zz=z
  for j in range(N(6,13)):
   q=(xx+U(-.18,.18),yy+U(-.03,.04),zz-h*.083)
   g.rod((xx,yy,zz),q,.023,oak,4)
   xx,yy,zz=q
   for i in (-1,1):
    r=U(.066,.21);g.face([(xx,yy,zz),(xx+i*r*.74,yy+.063,zz+r*.29),(xx+i*r*1.48,yy+.072,zz-r*.61),(xx+i*r*.53,yy+.061,zz-r*.74)],pick(listi))
 g.l=l
def ruin(g,x,y,w,d,h):
 # Vylomené spáry, zborcená hrana, klín vystřídaných vrstev.
 j=0;previous=[]
 while j*.47<h:
  v=j*.47;u=-w/2;supported=[]
  while u<w/2-.09:
   l=min(U(.72,1.68),w/2-u)
   t=(u+l/2)/w+.5
   if v<h*(.63+.29*cos(t*5)+.095*cos(t*11))+U(-.64,.52):
    g.l=0
    d0=d+U(-.14,.11);m=pick(stary+[base,pale,stone]);a=U(-.025,.025)
    if not j or any(min(u+l,b)-max(u,a0)>.22*l for a0,b in previous):
     g.box(x+u+l/2,y,v,l-.017,d0,.474,m,a,j==0)
     supported.append((u,u+l))
   u+=l
  previous=supported;j+=1
 g.l=0
def fall(g,x,y,w,d,n=56):
 l=g.l;g.l=1
 for j in range(n):
  r=U(.093,.62)*(1 if j<n/3 else .48)
  xx=x+U(-w,w);yy=y+U(-d,d)
  g.turn(xx,yy,[(-.07,r),(r*.54,r*.91),(r*U(.71,1.51),r*U(.22,.67))],pick([rust,stone,base,pale,och]),N(4,6))
 g.l=l
def weed(g,x,y,z,n=32):
 l=g.l;g.l=2
 for i in range(n):
  a=U(0,tau);r=U(.19,.62);k=U(.2,.82)
  dx=cos(a)*r;dy=sin(a)*r
  g.face([(x+dx*.17-.05,y+dy*.17,z),(x+dx*.17+.06,y+dy*.17+.04,z),(x+dx,y+dy,z+k)],pick([listi[4],listi[2],listi[1],honey]))
 g.l=l
def bars(g,x,y,w,z,h):
 l=g.l;g.l=1
 for i in np.linspace(x-w/2,x+w/2,round(w/.263)):
  g.cyl(i,y,z,.037,h,black,5)
 for j in [.18,.47,.86]:g.box(x,y,z+h*j,w+.21,.097,.079,br)
 g.l=l
def debris(g,w,d):
 for i in [-1,1]:
  for j in range(7):
   v=U(-d*.41,d*.41)
   weed(g,i*(w/2-1.42),v,.03)
   fall(g,i*(w/2-1.46),v,.69,1.86,16)
def openhall(g,w,d,h,m=stary[1],n=7,damaged=False):
 g.box(0,0,-1.24,w,d,1.343,dlazba)
 # Dvůr před podélnou stranou +X. Zadní zeď s průduchy.
 for j in (-1,1):
  g.box(0,j*(d*.5-.53),-2,w,1.06,h+2,m,hit=True)
  for k in (-1,1):g.box(k*(w/2-.18),j*(d*.5-.53),-.52,1.46,1.49,h+1.12,stone)
  g.box(-w/2+.52,0,-.8 if j<0 else 6.8,1.06,d,4.78 if j<0 else h-6.8,m,j*0,hit=j<0)
 pitch=d/n
 for j in range(n):
  y=(j+.5-n/2)*pitch
  g.box(-w/2+.52,y,3.98,1.06,pitch*.68,2.82,m)
  t=g.sub(-w/2+.41,y-pitch*.5,4.04,EAST);bars(g,0,0,pitch*.36,0,2.79);g.t=t
  t=g.sub(w/2-.56,y,0,EAST)
  if damaged and j in (1,2):
   if j==1:ruin(g,0,0,pitch,1.1,5.7)
   g.t=t;continue
  arch(g,0,0,-.11,pitch,6.17,1.11,m,rust)
  for k in (-1,1):
   x=k*pitch*.448
   g.box(x,0,-.12,.76,1.56,6.44,base,hit=True)
   for z in [.08,2.96,5.89]:g.box(x,0,z,.86,1.76,.29,cream)
  g.box(0,0,6.04,pitch+.01,1.12,h-6.04,m)
  window(g,0,.57,6.58,1.11,1.89,rust,False,True)
  if j%2==0:chips(g,-1.78,.578,7.56,1.42,1.15,base);vine(g,1.31,.86,h,4.4,4)
  g.t=t
 gable(g,w,d,h,6.6,m,krytina[0] if damaged else krytina[4],(1,2) if damaged else None)
 for i in [-1,1]:
  for j in range(n+1):
   y=(j/n-.5)*d
   g.box(i*w*.24,y,-.12,.42,.42,h+.25,oak,hit=True)
   for k in (-1,1):
    beam(g,(i*w*.24,y,h-2.37),(i*w*.24,y+2*k,h-.04),.27,ced)
    beam(g,(i*w*.24,y,h-2.37),(i*w*.24+2*k,y,h-.04),.27,ced)
   g.box(i*w*.24,y,0,.67,.67,.77,stone)
  beam(g,(i*w*.24,-d*.5,h-.27),(i*w*.24,d*.5,h-.27),.45,oak)
 debris(g,w,d)
def harness(g,x,y,z):
 for j in [-1,1]:
  g.orb(x+j*.251,y,z+.37,.11,.44,.28,ced,8)
  for k in range(3):g.rod((x+j*.32,y+k*.045,z+.39),(x+j*.32,y+k*.045,z-.056),.018,oak)
  g.rod((x+j*.32,y-.09,z-.05),(x+j*.32,y+.176,z-.05),.022,br)
 g.orb(x,y,z+.55,.34,.47,.11,oak)
 for j in [-1,1]:g.orb(x,y+j*.38,z+.64,.33,.13,.166,wood)
def stalls_old():
 x,y,w,d=893,1348,25,48
 g=start('Staré stáje',x,y,w,d)
 openhall(g,w,d,10,stary[1],8,True)
 for j in range(12):
  v=j*3.71-19.96
  if j==4:continue
  g.box(-8.57,v,.11,5.89,.122,1.34,old,hit=True)
  g.box(-5.65,v,0,.21,.23,2.28,ced)
  g.l=1
  for i in range(13):g.box(-11.38+i*.461,v,.118,.433,.163,1.31,pick([ced,wood,old]))
  g.box(-8.57,v,1.38,6,.22,.11,wood)
  for i in range(8):g.cyl(-11.3+i*.69,v,1.47,.038,.49,black,5)
  g.box(-8.57,v,1.93,6,.142,.112,ced)
  if j%3!=0:
   g.box(-5.72,v+1.13,.14,.12,2.21,1.11,ced,hit=True)
   beam(g,(-5.6,v+.18,.29),(-5.6,v+2.18,1.18),.102,wood)
   for k in [.33,1.13]:g.box(-5.57,v+.42,k,.076,.71,.097,br)
  if j<11:
   g.box(-10.49,v+1.83,.1,1.22,2.97,.59,wood,hit=True)
   g.box(-10.49,v+1.83,.69,1.04,2.8,.07,old)
  g.l=0
 for v in [8,12,17,-16]:
  g.box(4.32,v,.06,.24,.22,1.06,old,hit=True)
  g.box(4.32,v,1.12,.39,1.29,.21,wood)
  harness(g,4.32,v,1.16)
 for i in range(36):
  u=U(1.1,11);v=U(-21,21)
  g.box(u,v,.113,U(.06,.13),U(.31,2.94),.09,old,U(0,pi))
 for j in (1,2):
  beam(g,(7,-9+j,7.63),(13,-15+j,.11),.32,oak)
  fall(g,11,-11+j,3,5)
 place(g,x,y,24,cat='Konvent • stáje')
def blade(g,x,y,z,h=1.6):
 g.cyl(x,y,z,.036,h*.22,ced,8)
 g.orb(x,y,z+.04,.063,.065,.069,br)
 g.box(x,y,z+h*.22,.35,.078,.051,br)
 g.turn(x,y,[(z+h*.234,.052),(z+h*.897,.042),(z+h,.004)],pat,4)
def shield(g,x,y,z,m):
 g.rod((x,y-.04,z),(x,y+.051,z),.515,old,16)
 g.rod((x,y+.046,z),(x,y+.075,z),.47,m,16)
 for i in range(12):
  a=pi*i/6
  g.orb(x+.42*cos(a),y+.08,z+.42*sin(a),.019,.025,.019,gd,5)
 for k in [-1,1]:g.rod((x+k*.242,y+.086,z-.28),(x-k*.242,y+.086,z+.28),.026,cream,5)
 g.orb(x,y+.094,z,.118,.077,.118,br,9)
def armory():
 x,y,w,d=968,1359,25,68
 g=start('Vyklizená zbrojnice',x,y,w,d,NORTH);openhall(g,w,d,11,stary[2],10)
 for j in range(7):
  for i in (-1,1):
   t=g.sub(-6.19 if i<0 else 7.42,(j-3)*9.13,.109,EAST if i<0 else WEST)
   # volné stojany, zlomená topůrka a jen několik zbylých cvičných zbraní
   g.box(0,0,0,4.86,1.04,.18,ced,hit=True)
   for u in [-2.26,0,2.26]:
    g.box(u,0,.12,.17,.22,2.32,old)
    for k in [-1,1]:beam(g,(u,.41*k,.18),(u,0,1.04),.09,wood)
   for h in [.49,1.31,2.08]:g.box(0,0,h,4.87,.14,.16,wood)
   g.l=2
   for u in range(16):
    xx=(u-7.5)*.29
    g.cyl(xx,.16,1.29,.027,.29,br,5)
    if i<0 and j in [2,3] and u in (1,3,6,7,9):blade(g,xx,.23,.17,U(1.56,1.9))
    if i>0 and j==2 and u%3==0:
     g.cyl(xx,.22,.16,.042,2.86,ced,6);g.turn(xx,.22,[(3,.063),(3.36,.003)],pat,5)
   if j in (1,4,5):
    for k in (-1,1):shield(g,k*1.19,.158,1.54,pick([red,ced,navy]))
   g.l=0;g.t=t
 for v in [-21,18]:
  g.box(0,v,.12,3,1.74,.81,base,hit=True)
  g.box(0,v,.91,3.14,1.85,.16,ced)
  g.cyl(0,v,1.05,.29,.26,br)
  g.box(0,v,1.23,.82,.39,.185,black)
  g.rod((.39,v,1.31),(.84,v,1.37),.14,br,7,.02)
  g.rod((-.74,v+.52,1.15),(-.11,v+.63,1.15),.055,oak)
  g.box(-.74,v+.52,1.06,.14,.43,.21,black)
 place(g,x,y,24,NORTH,cat='Konvent • zbrojnice')
def sack(g,x,y,z,m):
 g.turn(x,y,[(z,.255),(z+.21,.38),(z+.52,.35),(z+.78,.108),(z+.925,.187)],m,9)
 g.cyl(x,y,z+.755,.146,.056,old,9)
def pulley(g,x,y,z,h):
 g.box(x,y,z,.29,.29,h,ced,hit=True)
 g.box(x,y,z+h-.3,5.53,.28,.33,oak)
 for i in [-1,1]:
  beam(g,(x,y,z+h-2.2),(x+i*1.72,y,z+h-.35),.24,wood)
  gear(g,x+2.25*i,y+.18,z+h-.39,.37)
 g.cyl(x-2.52,y+.18,z+.46,.036,h-.81,honey,7)
 g.cyl(x+2.52,y+.18,z+1.79,.035,h-2.13,honey,7)
 g.rod((x-2.29,y+.18,z+h-.02),(x+2.29,y+.18,z+h-.02),.043,honey,5)
 gear(g,x-2.51,y+.18,z+.38,.181)
 for i in [-1,1]:beam(g,(x+2.52,y+.18,z+1.8),(x+2.52+i*.76,y+.18,z+.38),.044,honey)
 g.box(x+2.52,y+.18,z+.29,1.66,1.28,.116,wood,hit=True)
def raised(g,x,y,z,w,d,n,height,a0,b0):
 # Po každém stupni se chodí stejně v Blenderu i ve webové kolizní vrstvě.
 for i in range(n):
  v=y+(i+.5)*d/n;h=z+height*(i+1)/n
  g.box(x,v,z-.14,w,d/n+.004,h-z+.14,ced)
  g.box(x,v,h-.079,w+.04,d/n+.059,.079,honey)
  surface(a0+x,b0+v,w+.08,d/n+.012,24+h)
 for j in [-1,1]:
  u=x+j*w*.5
  g.block(u,y+d*.5,.135,d-.06)
  for i in range(0,n+1,4):g.cyl(u,y+i*d/n,z+i*height/n,.073,1.087,oak,7)
  for h in [.46,1.03]:beam(g,(u,y,z+h),(u,y+d,z+height+h),.13,wood)
def granary():
 x,y=949,1421
 g=start('Sýpky • dvojlodí a nakládací ochoz',x,y,64,54)
 g.box(0,0,-1.37,64,54,1.501,dlazba)
 for i in [-1,1]:
  g.box(i*31.4,0,-1,1.2,54,19,stary[1],hit=True)
  g.box(i*16,-26.44,7.53,32,1.12,10.47,stary[1])
  g.box(i*16,26.37,-1,32,1.26,19,stary[1],hit=True)
  for t0 in [-1,1]:g.box(i*16+t0*9.98,-26.44,-1,12.06,1.12,8.53,stary[1],hit=True)
  t=g.sub(i*16,0,0)
  t1=g.sub(0,-26.43,0,pi)
  arch(g,0,0,0,8,7.6,1.19,stary[2],base)
  for j in [-1,1]:
   g.box(j*4.4,0,-.06,1.2,1.83,8.12,base)
   g.box(j*3.1,-2,.05,.22,3.54,4.21,ced,-j*.087,hit=True)
   for k in range(4):g.box(j*3.1,-2,.62+1.03*k,.31,3.62,.16,black,-j*.087)
   for b in [6,12]:
    chips(g,j*(b+2),.59,3.32,2.1,2.45,rust)
    if b==12:vine(g,j*(b+.98),.88,17.41,12.3,9)
  g.t=t1
  for s0 in [-1,1]:
   t1=g.sub(0,s0*26.99,0,0 if s0>0 else pi)
   for j in range(7):
    u=(j-3)*4.63
    for z in [8.44,13.43]:
     window(g,u,.042,z,1.44,2.85,base,False,True)
     bars(g,u,.32,1.32,z+.17,1.97)
    if j in [0,6]:g.box(u,0,-.6,1.41,2.48,18.75,stone)
   for k in [7.6,12,17.62]:g.box(0,0,k,32.13,1.18,.29,cream)
   g.t=t1
  gable(g,32,54,18,8.1,stary[2],krytina[0 if i>0 else 4],(5,6,7,8) if i<0 else (9,10))
  g.t=t
 for v in range(-23,27,6):
  for u in (-24,-8,0,8,24):
   if v>=1 and u==0:continue
   g.box(u,v,0,.62,.62,18,old,hit=True)
   g.box(u,v,0,1.14,1.14,1.21,base,hit=True)
   for h in (6.6,12,17.7):
    g.box(u,v,h-.55,.83,.83,.3,wood)
    for k in [-1,1]:beam(g,(u,v,h-2.5),(u+2.55*k,v,h-.08),.29,ced)
  for h in ([12,17.64] if v>=7 else [6.6,12,17.64]):beam(g,(-31,v,h),(31,v,h),.41,old)
 for u in [-27.77,-11.27,11.27,27.77]:
  for j in range(4):
   v=-19+j*8.6
   if u>0 and j==2:continue
   for k in [-1,1]:
    g.box(u+1.99*k,v,.112,.12,6,1.39,ced,hit=True)
    for a0 in range(6):g.box(u+1.99*k,v,.21+.22*a0,.17,6.12,.19,pick([ced,wood]))
    g.box(u,v+k*3,.112,4.19,.17,1.34,wood,hit=True)
    for b in [-1,1]:g.box(u+b*2,v+k*3,.112,.21,.23,1.63,oak)
   for b in range(13):
    g.box(u+U(-1.5,1.5),v+U(-2.2,2.2),.134,.15,U(.42,1.73),.15,ced,U(-1.04,1.04))
 g.box(0,20.44,.115,61.73,11.5,5.15,base,hit=False)
 g.box(0,20.44,5.22,61.91,11.6,.19,wood)
 surface(x,y+20.44,61.9,11.63,29.41)
 raised(g,0,3.44,.13,4.2,11.2,32,5.28,x,y)
 for i in [-1,1]:
  g.block(16.42*i,14.75,28.54,.41)
  for u in range(3,31):g.cyl(i*u,14.75,5.32,.067,1.11,ced,6)
  g.box(i*16.42,14.75,6.39,28.59,.18,.13,oak)
  for u in range(3,30,3):g.box(u*i,14.71,.12,.27,.25,5.4,old)
  pulley(g,i*15.3,16.3,5.41,5.25)
 for u,v,h in [(-18,-4,.14),(19,7,.14),(16,21,5.42),(-21,22,5.42)]:
  g.block(u,v,3,2)
  for k in range(7):sack(g,u+(k%4-1.42)*.74,v+(k//4-.5)*.8,h,pick([stary[2],omitka[0],honey]))
 for i in range(4):keg(g,5.5+i*1.04,23,5.42)
 debris(g,63,53)
 place(g,x,y,24,cat='Konvent • sýpky')
def gateyard():
 g=start('Severní kolej • průjezd',930,1316,101,16)
 for i in [-1,1]:
  g.box(i*28,0,-.59,45,16,16.59,stary[2],hit=True)
  for u in (11,23,35,47):
   for j in [-1,1]:
    t=g.sub(i*u,8*j,0,pi if j<0 else 0)
    g.box(0,0,-.3,1.41,1.35,16.58,stone)
    for h in (1.3,6.76,11.71):
     for b in (-3,3):
      window(g,b,.04,h,1.61,2.78,base,False,True)
      if h==1.3:bars(g,b,.29,1.46,1.55,1.86)
    if u!=47:chips(g,1.49,.044,4.89,2,1.64,base)
    if i*j>0:vine(g,1.31,.41,15.92,10,8)
    g.t=t
  for h in (5.5,10.4,15.71):g.box(28*i,0,h,45.21,16.82,.31,cream)
  t=g.sub(i*28,0,0,WEST);gable(g,16,45,16,4.6,stary[2],krytina[0],(3,4) if i<0 else None);g.t=t
 for i in [-1,1]:
  t=g.sub(0,8.5*i,0,pi if i<0 else 0)
  arch(g,0,0,0,11,9.95,2.07,stary[1],rust)
  g.box(0,0,9.87,11,2.1,10.13,stary[1])
  rose(g,0,1.13,14.6,2.95,red)
  for j in [-1,1]:
   g.box(j*5.36,0,-.33,1.41,3.47,21.03,base,hit=True)
   g.box(j*5.36,0,20.63,1.69,3.7,.32,pale)
   g.turn(j*5.36,0,[(20.96,.79),(23.81,.061)],krytina[4],8)
   vine(g,j*4.79,1.81,10.53,6.58)
  g.t=t
 g.box(0,0,9.19,11,15,.64,ced)
 for i in (-1,1):
  g.box(i*5.36,0,9.76,1,16,10.31,stary[2])
  for y in range(-7,8,2):g.box(0,y,8.84,10.73,.45,.48,old)
  g.box(i*4.11,0,0,.246,7.63,5.3,old,hit=True)

  for k in range(18):g.box(i*4.11,(k-8.5)*.422,.12,.27,.401,5.17,pick([ced,wood,old]))
  for h in [.53,2.75,4.92]:
   g.box(i*4.11,0,h,.354,7.65,.21,black)
   for j in range(11):g.orb(i*3.94,(j-5)*.69,h+.11,.051,.041,.045,br,5)
 gable(g,11,19,20,5,stary[2],krytina[4])
 place(g,930,1316,24,cat='Konvent • kolej')
 # Ohradní zeď střídaná s kovanými díly a hroty
 for x,y,a,n in [(858,1309,EAST,15),(858,1309,0,2),(981,1309,0,2),(997,1309,EAST,14),(858,1459,0,14)]:
  if a==EAST:a=WEST
  g=G('Ohrada '+str((x,y,n)),950)
  for j in range(n):
   u=j*10
   if a and (j in (6,7) or x==858 and j>10):continue
   if y==1459 and j in [5,6,12]:continue
   g.box(u,0,-1.61,1.19,1.32,6.23,base,hit=True)
   g.box(u,0,4.56,1.49,1.61,.3,pale)
   g.turn(u,0,[(4.86,.75),(5.15,.42),(5.28,.15)],stone,4)
   if j%3==0:
    g.box(u+5,0,-1.45,10,.91,5.37,stary[2],hit=True)
    g.box(u+5,0,3.89,10,1.08,.22,cream)
    chips(g,u+6,.468,1.96,2.48,1.36,base)
   else:
    g.box(u+5,0,-1.31,10,.71,2.46,base,hit=True)
    g.box(u+5,0,1.12,10,.93,.21,pale)
    g.l=1
    for h in [1.49,3.31,3.87]:g.box(u+5,0,h,10,.13,.106,black)
    for k in range(26):
     v=u+.624+k*.35
     if 2<k<7 and j%2==0:continue
     g.cyl(v,0,1.29,.046,2.84,black,5)
     g.turn(v,0,[(4.04,.037),(4.17,.109),(4.4,.001)],br,5)
     if k%4==0:gear(g,v,0,3.62,.25,br)
    g.l=0
  place(g,x,y,24,a,cat='Konvent • ohrada')
def courtyard():
 g=G('Cvičiště a spadlá kolej')
 for v in (0,15,34):
  ruin(g,0,v,25,1.51,13-v*.18)
  fall(g,0,v,12,4,125)
  for i in range(7):weed(g,U(-11,11),v+U(-1,1),.14)
 for x in [-12,11]:
  for i in range(5):
   h=U(1.11,8.77);g.box(x,i*8,0,1.51,1.54,h,stary[1],hit=True)
 for j in range(5):beam(g,(11,16,6.16-j*.64),(-3+j,21+j*1.28,.14),.36,old)
 for i in (-1,1):
  for j in range(5):
   u=23.3+(i+1)*9.4;v=-42+j*9.34
   g.box(u,v,0,.34,.34,1.87,old,hit=True)
   beam(g,(u-1.2,v,1.48),(u+1.19,v,1.48),.17,ced)
   beam(g,(u,v,1.28),(u-.88,v,.08),.131,wood)
   if j in [1,3]:shield(g,u,v+.16,1.34,ced)
   weed(g,u+.17,v,.1)
 for t in range(7):
  u=U(15,54);v=U(-36,11)
  fall(g,u,v,1,1.9,11);weed(g,u,v,.12)
 place(g,893,1381,24,cat='Konvent • ruiny')
 foot.append([893,1398,25,35,0,'Zřícená kolej'])
 # Zbytky tábořiště pod pilíři.
 g=G('Přístřešek v sutinách',380)
 for i in [-1,1]:
  g.face([(-3,0,2.85),(3,0,2.58),(2.14,i*2,.24),(-2.68,i*2.35,.04)],platno[7 if i<0 else 8])
  g.cyl(i*3,0,0,.078,2.91,wood)
 g.block(0,0,5.4,3.4)
 for j in range(11):g.orb(1.8+.59*cos(.571*j),3.7+.59*sin(.571*j),.16,.259,.173,.217,base,6)
 for j in range(6):beam(g,(1.6,3.86,.42),(1.8+.41*cos(j),3.75+.41*sin(j),.13),.088,dark)
 pot(g,2.8,4.54,.05,.34,och);pot(g,3.2,4.1,.05,.26,stary[1])
 place(g,894,1388,24,cat='Konvent • ruiny')
 for x,y in [(912,1361),(945,1334),(913,1390),(942,1372),(911,1419),(874,1422),(995,1402),(991,1329),(873,1357),(872,1391)]:
  tree(x,y,0,U(.81,1.28))
 paint(932,1359,39,66,hlina)
def konvent():
 mark(23,930,1374,'Opuštěné koleje, poškozené stáje, cvičiště, zbrojnice a sýpka. Vnitřní členění je návrh.','průjezd, dvory, stáje, zbrojnice a sýpka s ochozem')
 state=random.getstate()
 gateyard();stalls_old();armory();granary();courtyard()
 random.setstate(state)

