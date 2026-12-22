# Dodatečné truhlářské a štukatérské prvky a vybavení míst
def rose(g,x,y,z,r,m):
 for i in range(24):
  def pt(j,k):return (x+r*k*cos(j*pi/12),y,z+r*k*sin(j*pi/12))
  g.face([pt(i,1.08),pt(i+1,1.08),pt(i+1,.92),pt(i,.92)],m)
  g.face([pt(i,.92),pt(i+1,.92),(x,y,z)],sklo if i%2 else blue)
  g.rod(pt(i,1.05),pt(i+1,1.05),.048,gd,5)
  g.rod(pt(i,.9),pt(i+5,.9),.041,gd if i%2 else cream,5)
  if i%2==0:g.rod(pt(i,.84),pt(i+12,.84),.035,iv,5)
def finery(g,w,d,h,k,m,tr):
 if k in ['through','tea']:return
 oldl=g.l;g.l=1
 state=random.getstate()
 holy=k in ['temple','scholar','justice','forge','bath']
 yy=d/2+.065
 for j in [-1,1]:
  for i in range(max(1,round((w/2-3.98)/4))):
   n=max(1,round((w/2-3.98)/4));x=j*(4.03+(w*.5-4.03)*(i+.5)/n)
   window(g,x,yy,1.65,min(2.07,(w*.5-4)/n*.67),min(h*.49,4),cream if not holy else tr,False,True)
   if holy and h>10:window(g,x,yy,7.83,1.84,h*.25,cream,False,True)
   g.box(x,yy+.044,0,abs(w/2-4)/n,.159,.96,tr)
   g.box(x,yy+.074,.96,abs(w/2-4)/n,.24,.14,cream)
  for level,r in [(0,.46),(1,.346)]:
   x=j*(3.74+.59*level)
   pillar(g,x,yy+.32,.1,min(h-.16,7.12),r,pale,False)
  for side in (-1,1):
   t=g.sub(side*w*.5,0,0,-side*WEST)
   for i in range(max(2,round(d/5))):
    n=max(2,round(d/5));x0=d*((i+.5)/n-.5)
    if j>0:window(g,x0,0,2.1,2.38,h*.51,cream,False,True)
    if j<0:g.box(x0,0,0,d/n,.28,1.04,tr)
   g.t=t
 if h>9:
  r=min(2.82,(h-7)*.38)
  rose(g,0,yy+.12,7+(h-7)*.52,r,tr)
  if holy:
   rose(g,0,-d*.5+1.19,h*.66,h*.167,tr)
   for i in [-1,1]:
    g.box(i*w*.221,-d*.5+1.106,1.6,.47,.29,h-2,pale)
    g.box(i*w*.221,-d*.5+1.246,3.8,1.63,.118,h*.51,tr)
    for z in np.arange(4.33,h*.5+3.4,1.163):g.box(i*w*.221,-d*.5+1.333,z,.713,.129,.71,gd,pi/4)
    for j in [-1,1]:
     y=-d*.291+j*1.41
     g.cyl(i*3.13,y,.15,.273,1.67,br,8)
     g.turn(i*3.13,y,[(1.72,.17),(1.98,.51),(2.14,.42)],gd,8)
     for b in [-1,0,1]:
      g.cyl(i*3.13+b*.246,y,2.14,.079,.394,iv)
      g.orb(i*3.13+b*.246,y,2.61,.043,.043,.11,svetlo,6)
 if h>6:
  g.box(0,yy,h-.64,w+.131,.56,.27,cream)
  for i in np.arange(-w*.5+.34,w*.5,.92):g.box(i,yy,h-.98,.4,.46,.38,pale)
 for i in [-1,1]:
  g.box(i*.42*w,yy+.34,1.04,.26,.38,h-1.11,pale)
 if k in ['inn','game','garden','fish']:
  for i in [-1,1]:
   for j in range(2):
    shelf(g,i*(2.45+j*4.38),-d*.5+1,1,3.92,3.33,True) if w>17 or not j else None
   for j in [-1,1]:
    for k0 in [-1,0,1]:
     y=j*.224*d+k0*.17*d
     g.box(i*w*.343,y,.18,.38,.38,h-.18,ced)
     g.box(i*w*.343,y,h-.9,.53,.53,.46,wood)
   for j in range(5):stool(g,i*(j+1)*w*.047,-d*.308+1.27,.17,.67)
  g.box(0,0,.199,3.6,d*.48,.023,red)
  for j in range(5):
   x=U(-w*.2,w*.2);human(g,x,-d*.308+U(1.43,2.28),.19,j%2)
 if k=='scholar':
  for i in [-1,1]:
   for j in range(5):
    u=-d*.14+j*d*.1125
    g.box(i*w*.194,u+.26,.74,w*.168,.12,.43,wood)
    for v in [-1,1]:g.box(i*w*.194+v*w*.081,u,.61,.09,.67,.26,wood)
 random.setstate(state);g.l=oldl
def extras():
 # Vzrostlé zahrady a zastínění vydlážděných veřejných ploch
 for x in [532,609]:
  for y in [988,1012,1038,1097,1122]:
   tree(x,y,0,U(.79,1.26))
   g=G('Lavice • '+str((x,y)),450)
   ring(g,0,0,.04,1.85,.66,.42,pale,12);ring(g,0,0,.46,1.93,.84,.113,ced,12)
   g.block(0,0,2.98,2.98)
   place(g,x,y,H(x,y),cat='Lavice')
 for x,y in [(531,1001),(606,1090),(529,1063),(579,1115),(549,987),(582,1005),(585,1104),(591,1096)]:
  for i in range(5):person(x+U(-3.4,3.4),y+U(-3.4,3.4))
 for j in range(8):
  a=j*pi/4;light(558+16.8*cos(a),1058+16.8*sin(a))
  g=G('Mozaika • '+str(j))
  ring(g,0,0,.115,14.4,.51,.027,blue,14,a,a+pi/4)
  ring(g,0,0,.119,14.56,.23,.022,gd,14,a,a+pi/4)
  ring(g,0,0,.114,8.32,.42,.019,red,14,a,a+pi/4)
  for i in range(5):
   k0=a+pi/4*i/5
   g.box(11.12*cos(k0),11.12*sin(k0),.117,1.12,1.12,.025,blue if i%2 else red,k0+pi/4)
  place(g,558,1058,6,cat='Univerzita')
 for x,y,t in [(524,1088,0),(523,1101,.12),(525,1029,.17),(613,1002,pi/2),(598,1116,-.36),(610,1113,.13)]:
  stall(x,y,t,0)
 # knižní stoly a pergolové kryty
 for j in range(4):
  x=615;y=1019+j*6
  g=G('Knižní antikvariát '+str(j),320)
  g.box(0,0,.01,4.78,1.38,.84,ced,hit=True)
  for i in [-1,1]:
   g.cyl(i*2.35,0,0,.084,3.62,oak,7)
   g.face([(2.61,0,3.62),(-2.61,0,3.62),(-2.61,1.5*i,3.05),(2.61,1.5*i,3.05)],pick(platno[:6]))
  for k in range(28):
   u=U(-2,2);v0=U(-.45,.42)
   g.box(u,v0,.85,.39,.45,U(.051,.23),pick(platno),U(-.45,.45))
  place(g,x,y,6,pi/2,cat='Tržiště')
 # Stromy, křoviny a traviny v zářezech podél vody
 for line in [lake,islet,north,west,east]:
  line=LineString(line)
  for d in np.arange(0,line.length,4):
   p=line.interpolate(d);x=p.x+U(-23,23);y=p.y+U(-23,23)
   if x<0 or x>1849 or y<-259 or y>1687 or 676<x<980 and y<365 or 1250<x<1411 and 555<y<662:continue
   if .91<H(x,y)<3.11 and N(0,2)!=0:tree(x,y,pick([0,2,2,1]),U(.31,1.03))
 for j in range(470):
  x=U(20,1840);y=U(-335,1560)
  if (y<-20 or x>1400 and y>1240 or x<208 and y>840 or x>170 and x<467 and 871<y<951) and H(x,y)>2:tree(x,y,pick([2,0,0,2]),U(.57,1.45))
 for j in range(19):
  x=U(288,418);y=U(986,1120)
  tree(x,y,0,U(.86,1.42))
 # dosadba v blocích jen mimo zdi
 import shapely as sh
 t0=sh.STRtree([hull(*b[:5]) for b in coll])
 for j in range(1253):
  x=U(158,1832);y=U(321,1310)
  if 506<x<787 and 850<y<1164 or 711<x<979 and 451<y<721 or H(x,y)<3.3 or x>1400 and y>796:continue
  if t0.query(rect(x-2.45,y-2.45,x+2.45,y+2.45)).size:continue
  if any(LineString(pts).distance(Point(x,y))<w*.62+1 for w,pts,_ in ways):continue
  tree(x,y,pick([0,1,2,2,0]),U(.6,1.17))

