def pot(g,x,y,z,r,m=cu):
 g.turn(x,y,[(z,r*.63),(z+.38*r,r),(z+r,r*.91),(z+r*1.35,r*.55),(z+r*1.51,r*.71),(z+r*1.63,r*.64)],m,9)
 g.cyl(x,y,z+r*1.63,r*.535,.012,dark,9)
def stool(g,x,y,z,h=.51):
 g.cyl(x,y,z+h-.09,.34,.1,ced,9)
 for a in range(3):g.rod((x+.28*cos(a*2.094),y+.28*sin(a*2.094),z),(x+.15*cos(a*2.094),y+.15*sin(a*2.094),z+h),.044,oak)
def table(g,x,y,z,tea=False):
 g.box(x,y,z+.74,2.1,1.22,.12,pick([ced,wood,old]))
 g.block(x,y,2,1.2)
 for j in [-1,1]:
  for i in [-1,1]:
   g.box(x+i*.86,y+j*.43,z,.12,.12,.8,oak)
   if tea:stool(g,x+i*.59,y+j*1.1,z)
  if not tea:
   g.box(x,y+j*1.03,z+.39,2.21,.38,.12,wood)
   for i in [-1,1]:g.box(x+.74*i,y+j*1.03,z,.221,.32,.4,oak)
  g.cyl(x+j*.48,y,z+.86,.239,.045,white,12)
  g.turn(x+j*.42,y+j*.32,[(z+.86,.064),(z+1.06,.091)],gd if tea else blue,9)
 pot(g,x,y,z+.86,.254,br if tea else cu)
def shelf(g,x,y,z,w=4,h=3.6,jars=False):
 g.box(x,y,z,w,.3,h,dark);g.block(x,y,w,.67)
 for i in [-1,1]:g.box(x+i*w*.5,y+.2,z,.17,.64,h,ced)
 for j in range(6):
  yy=y+.26;zz=z+h*j/6
  g.box(x,yy,zz,w,.62,.082,wood)
  if jars:
   for i in range(7):pot(g,x+(i-3)*w*.13,yy+.036,zz+.081,U(.19,.28),pick([cream,jade,cu,br,white,blue]))
  else:
   xx=x-w*.46
   while xx<x+w*.445:
    wid=U(.087,.21);height=U(.29,.48);m=pick(platno+[old,oak,cu])
    g.box(xx,yy+.13,zz+.084,wid-.016,.29,height,m)
    if N(0,4)==1:g.box(xx,yy+.282,zz+.17,wid,.016,.026,gd)
    xx+=wid
def fountain(g,x,y,z,r=3.6,tall=False):
 g.block(x,y,r*1.76,r*1.76)
 g.turn(x,y,[(z-.45,r),(z+.16,r),(z+.24,.94*r),(z+.59,.94*r),(z+.63,r),(z+.81,r)],cream,24)
 g.cyl(x,y,z+.813,r*.872,.02,water,28)
 g.cyl(x,y,z+.26,r*.945,.235,jade,24)
 g.cyl(x,y,z+.79,.22*r,1.23,white)
 g.turn(x,y,[(z+1.53,.2*r),(z+1.98,.49*r),(z+2.18,.5*r),(z+2.21,.43*r)],pale,24)
 g.cyl(x,y,z+2.22,.409*r,.035,water,20)
 if tall:
  g.turn(x,y,[(z+2.2,.19*r),(z+2.64,.18*r),(z+2.85,.115*r),(z+8.8,.085*r),(z+9,.16*r),(z+9.3,.088*r)],white,8)
  g.orb(x,y,z+9.58,.42,.42,.52,gd)
 for j in range(8):
  a=j*pi/4
  for i in range(7):
   def pt(k):return (x+r*(.46+.33*k/7)*cos(a),y+r*(.46+.33*k/7)*sin(a),z+2.27-1.47*(k/7)**2)
   g.rod(pt(i),pt(i+1),.044,water,5)
def lamp(g,x,y,z):
 g.cyl(x,y,z-.18,.088,3.55,dark,8)
 g.turn(x,y,[(z,.255),(z+.29,.239),(z+.51,.143),(z+.87,.093)],br,8)
 g.turn(x,y,[(z+3,.14),(z+3.27,.28),(z+3.81,.28),(z+3.93,.11)],svetlo,6)
 g.turn(x,y,[(z+3.8,.345),(z+3.95,.32),(z+4.21,.08)],br,6)
 for i in range(6):g.cyl(x+.28*cos(i*pi/3),y+.28*sin(i*pi/3),z+3.24,.023,.62,br,4)
def human(g,x,y,z,k=0,size=1,statue=None):
 t=g.sub(x,y,z);l=g.l;g.l=max(1,g.l)
 c=statue or pick(platno);c2=statue or pick(platno[:6]+[white]);skin=statue or pick(piskoty)
 for i in [-1,1]:
  g.rod((i*.106,-i*.061,.082),(i*.091,0,.91),.082,statue or dark,6,.115)
  g.orb(.106*i,.041-i*.062,.078,.11,.203,.074,statue or oak,6)
 g.turn(0,0,[(.19 if k else .56,.291),(.86,.194),(1,.159),(1.34,.234),(1.45,.177),(1.5,.083)],c,9)
 g.cyl(0,0,.948,.197,.082,statue or old)
 g.orb(0,.01,1.599,.157,.16,.205,skin)
 g.orb(0,.164,1.584,.04,.031,.048,skin,6)
 g.orb(0,-.036,1.719,.186,.181,.113,c2)
 g.turn(0,0,[(1.671,.185),(1.737,.21),(1.777,.171)],statue or c2,10)
 for i in [-1,1]:
  a=(i*.192,0,1.349);b=(i*.295,.041,1.106);d=(i*.21,.289 if k or i>0 else .109,1.129 if k else .898)
  g.rod(a,b,.119,c,7,.082);g.rod(b,d,.081,c,7,.054);g.orb(*d,.057,.063,.071,skin,6)
  g.orb(.064*i,.153,1.63,.022,.021,.015,statue or dark,5)
 if not statue:figure(g,c,skin,c2,k)
 g.t=t;g.l=l
people=[]
for j in range(19):
 g=G('Ulice • postava %02d'%j,245);human(g,0,0,0,j%2);people.append(g.done())
def person(x,y,a=None,z=None,scale=1):
 place(pick(people),x,y,H(x,y)+.067 if z is None else z,U(0,tau) if a is None else a,U(.93,1.12)*scale,cat='Obyvatelé')
def vegetation():
 trees=[]
 for j in range(12):
  g=G('Zahrada • '+('datlovník' if j<5 else 'cypřiš' if j<7 else 'koruna')+str(j),1900)
  h=U(6.6,11.3);g.block(0,0,.54,.54)
  if j<5:
   u=U(-.9,.9)
   g.rod((0,0,-1),(u,0,h),.3,ced,8,.176)
   for k in range(15):
    a=k*2.399+j;reach=U(2.44,4.36);up=U(1.33,4.08)
    t=g.sub(u,0,h,a)
    def f(i,b=0):return (reach*i,b*1.01*sin(pi*i),up*i-3.39*i*i-.23*abs(b))
    m=pick(listi)
    for i in range(5):
     k0=i/5;k1=k0+.2
     for b in [-.46,.46]:g.face([f(k0),f(k0,b),f(k1,b),f(k1)],m)
    g.l=2
    for i in range(12):
     k0=i/14.5
     for b in [-1,1]:g.face([f(k0,b*.25),f(k0+.06,b*.25),f(k0+.173,b*.79)],pick(listi))
    g.l=0;g.t=t
   g.l=1
   for i in range(27):g.cyl(u*i/27,0,h*i/27,.32-.102*i/27,.155,wood,8)
   for i in [-1,1]:g.orb(u+i*.29,0,h-.51,.21,.23,.49,cu)
  elif j<7:
   g.cyl(0,0,-.49,.175,2.3,oak,7);g.turn(0,0,[(1.25,.42),(1.97,1.09),(h*.6,.96),(h,.49),(h+1,.03)],listi[2],9)
  else:
   g.rod((0,0,-1),(0,0,3.6),.42,oak,8,.22)
   for i in range(8):
    a=i*2.399;p=(cos(a)*U(1.22,2.56),sin(a)*U(1.3,2.7),U(4.4,6.83))
    g.rod((0,0,2.6),p,.17,old,7,.054)
    g.orb(*p,2.2,2.2,U(1.55,2.32),pick(listi),7)
    g.l=1
    for l in range(6):g.orb(p[0]+U(-1.88,1.88),p[1]+U(-1.88,1.88),p[2]+U(-1.3,1.3),.95,.78,.87,pick(listi),5)
    g.l=0
  trees.append(g.done())
 return trees
trees=vegetation()
def tree(x,y,b=0,k=1):
 place(pick(trees[:5] if b==0 else trees[5:7] if b==1 else trees[7:]),x,y,H(x,y),U(0,tau),k,cat='Zeleň')
def garden(x,y,w,d,n=28):
 paint(x,y,w,d,travnik)
 g=G('Byliny • %s / %s'%(x,y),500)
 for j in range(n):
  u=U(-w/2,w/2);v=U(-d/2,d/2)
  if abs(u)<1.9 or abs(v)<1.9:continue
  if j%4==0:tree(x+u,y+v,pick([0,2,1,2]),U(.68,1.1))
  else:
   z=H(x+u,y+v);g.l=1
   g.orb(u,v,z+.42,1.48,1.22,U(.6,1.26),pick(listi),6);g.l=2
   for i in range(7):g.orb(u+U(-1,1),v+U(-.86,.86),z+U(.93,1.35),.157,.159,.138,pick(kvet),5)
 place(g,x,y,0,cat='Zeleň')
def kiosk(k):
 g=G('Tržiště • stánek '+str(k),950);m=platno[k%8]
 for i in [-1,1]:
  for j in [-1,1]:g.box(i*1.88,j*1.31,-.34,.111,.111,3.08,ced)
  g.box(0,i*1.31,2.57,4.13,.132,.126,oak)
 g.box(0,.82,-.24,3.84,.87,1.23,ced,hit=True)
 g.box(0,.85,.96,4.04,1.09,.12,wood)
 for j in range(11):
  x=-2.2+.4*j;r=m if j%2==0 else platno[5]
  for i in [-1,1]:g.face([(x,0,3.39),(x+.403,0,3.39),(x+.403,i*1.79,2.54),(x,i*1.79,2.54)],r)
  g.face([(x,1.79,2.55),(x+.405,1.79,2.55),(x+.2,1.79,2.21)],r)
 g.l=2
 for j in range(4):
  x=j*.934-1.41
  if k%4==0:
   for i in range(3):g.rod((x-.39,.61+i*.248,1.192),(x+.39,.61+i*.248,1.192),.136,pick(platno),10)
  elif k%4==1:
   pot(g,x,.87,1.08,.41,pick([cu,jade,iv,gd,blue]))
  elif k%4==2:
   g.cyl(x,.84,1.07,.399,.18,wood,10)
   mm=pick(kvet+[listi[3]])
   for i in range(18):g.orb(x+U(-.25,.25),.8+U(-.25,.25),U(1.27,1.43),.116,.104,.11,mm,5)
  else:
   for i in range(3):
    g.orb(x,.54+i*.311,1.159,.318,.118,.074,pat if k==3 else honey,6)
    if k==3:g.face([(x+.23,.54+i*.311,1.19),(x+.427,.41+i*.311,1.137),(x+.427,.67+i*.311,1.137)],sklo)
 human(g,0,-.66,.08,k%2)
 return g.done()
stalls=[kiosk(k) for k in range(12)]
def stall(x,y,a=0,k=None):place(stalls[k] if k!=None else pick(stalls),x,y,H(x,y),a,cat='Tržiště')
g=G('Večerní Lucerna',300);lamp(g,0,0,0);lampname=g.done()
def light(x,y,z=None):place(lampname,x,y,z,cat='Lampy')
def keg(g,x,y,z,r=.46):
 g.turn(x,y,[(z,r*.82),(z+.55,r),(z+1.11,r*.82)],wood,10)
 for i in [-1,1]:g.cyl(x,y,z+.53+i*.36,.967*r,.082,br,10)
def cart():
 g=G('Formanský vůz',490)
 g.box(0,0,.98,2.05,3.62,.21,ced,hit=True)
 for j in [-1,1]:
  g.box(j,.01,1.18,.112,3.63,.58,wood);g.box(.56*j,3,.94,.13,3.06,.176,oak)
  g.rod((-1.4,j, .74),(1.4,j,.74),.116,old)
  for i in [-1,1]:
   for k in range(14):
    def wp(n):return (i*1.22,j+.71*cos(n*tau/14),.74+.71*sin(n*tau/14))
    g.rod(wp(k),wp(k+1),.079,oak,5);g.rod((i*1.22,j,.74),wp(k),.035,wood,5)
 for j in [-1,0,1]:keg(g,.25*j,j,1.18)
 return g.done()
wagon=cart()

