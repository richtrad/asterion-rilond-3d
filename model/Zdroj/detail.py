"""Moduly drobných stavebních a lidských detailů."""
def fit_house(g,style,k,h,n,m,plain,poor,rich,tr):
 r=random.getstate();l=g.l;g.l=1
 if not plain and k%3!=1:
  u=4.2 if k%2 else -4.18
  v=2.76 if k%4 else -2.94
  h1=h+.2+(2.65 if style in ('Kolej','Statek') or k==5 else 0)
  bottom=h-.2
  g.box(u,v,bottom,.81,.82,h1-bottom+1.11,stary[k%4] if poor else m)
  g.box(u,v,h1+1.01,1.08,1.12,.19,base)
  for i in [-1,1]:
   g.cyl(u+.215*i,v,h1+1.19,.176,.6,rust,8)
   g.cyl(u+.215*i,v,h1+1.68,.22,.11,och,8)
   g.cyl(u+.215*i,v,h1+1.79,.139,.014,dark,8)
 if rich:
  for i in (-1,1):
   g.box(i*4.09,7.27,3.54,2.24,1.08,.14,ced)
   for b in (-1,1):g.box(i*4.09+b*.86,7.6,3.64,.13,.14,2.18,cream)
   g.box(i*4.09,7.31,5.83,2.17,1.04,.18,ced)
   for j in range(10):g.box(i*4.09+(j-4.5)*.177,7.67,3.66,.064,.09,2.17,old)
 if poor or style in ['Ďolík','Řemeslo','Měšťan']:
  for j in (-1,1):
   chips(g,j*2.35,7.019,U(1.11,2.15),1.11,U(.56,1.09),base)
   if poor and k%2==0:
    g.l=1;g.box(4.01*j,7.055,1.43,1.27,.155,1.19,dark)
    for i in range(6):g.box(4.01*j+(i-2.5)*.18,7.167,1.39,.102,.127,1.19,ced)
    beam(g,(4.01*j-.62,7.28,1.41),(4.01*j+.62,7.28,2.64),.122,wood)
   if k%3!=2 and not poor and n>1:
    for side in (-1,1):
     u=j*3.624+side*.91
     g.box(u,7.24,4.41,.56,.14,1.39,ced if k%2 else tr,.24*side)
     g.l=2
     for z in [4.67,5.57]:g.box(u,7.33,z,.56,.12,.08,wood,.24*side)
     g.l=1
 g.l=2
 if not plain:
  # dvoukřídlé dveře, panty a pravoúhlý nadsvětlík
  for i in [-1,1]:
   for z in [.48,1.69]:
    g.box(.756*i,7.324,z,.47,.031,.084,black)
    for j in [-1,1]:g.box((.758+j*.131)*i,7.349,z+.022,.044,.022,.043,br)
   for k0 in range(3):g.box(i*(.23+.186*k0),7.298,.71,.023,.036,.87,wood)
   if rich:
    for j in range(6):g.box(i*1.35,7.09,.2+j*.45,.366,.41,.437,cream if j%2 else stone)
  g.box(0,7.29,-.16,2.55,.65,.31,base)
  g.box(0,7.64,-.096,2.95,.41,.17,stone)
  if k%3==0:
   for j in range(4):g.box(-1.28+j*.69,7.41,2.98,.081,1.31,.119,ced)
   g.box(0,7.41,3.1,3.33,1.57,.097,wood)
  if k%4==0 and not rich:
   # hliněné nádoby a lehké rohože svinuté před zdí
   for j in range(3):
    x=2+j*.51
    g.turn(x,7.51,[(.1,.153),(.31,.305),(.51,.28),(.67,.14),(.76,.19)],pick([och,rust,base]),7)
    g.cyl(x,7.51,.76,.13,.013,dark,7)
  if style in ['Bída','Ďolík','Řemeslo'] and k%2==0:
   a=-4.5
   for j in range(11):
    b=a+.84
    def ln(u):return 3.13+.036*u*u
    g.rod((a,7.65,ln(a)),(b,7.65,ln(b)),.024,ced,4)
    if 1<j<10 and j%4:
     v=U(.56,1.26)
     g.face([(a+.074,7.65,ln(a)),(b-.074,7.65,ln(b)),(b-.063,7.86,ln(b)-v),(a+.089,7.91,ln(a)-v)],pick(platno[1:]))
    a=b
   for i in [-1,1]:beam(g,(4.56*i,6.99,3.73),(4.56*i,7.79,3.91),.082,oak)
 random.setstate(r);g.l=l
def figure(g,c,skin,c2,k):
 # Švy oděvu, záhyby, opasek, měšec, střapec a vnitřní stín tváře.
 l=g.l;g.l=2
 g.box(0,.202,.946,.086,.031,.079,br)
 g.orb(.189,.112,.874,.071,.061,.092,ced,6)
 g.cyl(.191,.116,.926,.048,.019,br,6)
 g.turn(0,0,[(1.36,.231),(1.39,.227),(1.46,.162)],c2,9)
 g.turn(0,0,[(.201 if k else .572,.292),(.235 if k else .597,.284)],c2,9)
 for i in [-1,1]:
  g.orb(i*.152,0,1.601,.029,.035,.057,skin,6)
  g.rod((.024*i,.155,1.658),(.097*i,.131,1.666),.008,dark,4)
  g.rod((.034*i,.158,1.626),(.083*i,.143,1.622),.007,oak,4)
  d=(i*.21,.289 if k or i>0 else .109,1.129 if k else .898)
  for j in range(4):
   p=(d[0]-.041*i,d[1]+(j-1.5)*.021,d[2])
   g.rod(p,(p[0]-.029*i,p[1]+.018,p[2]-.054),.013,skin,4,.008)
  a=(i*.192,0,1.349);b=(i*.295,.041,1.106)
  g.rod(tuple(a[u]*.19+b[u]*.81 for u in range(3)),b,.092,c2,7,.089)
 g.rod((-.042,.142,1.529),(.041,.142,1.529),.009,rust,5)
 g.turn(0,0,[(1.67,.185),(1.696,.209),(1.72,.217)],c,12)
 if k:g.rod((-.15,-.078,1.73),(-.21,-.062,1.249),.098,c2,6,.067)
 else:g.turn(0,.082,[(1.414,.036),(1.498,.111),(1.557,.104)],old,8)
 g.l=l
def horse(g,m,load=False):
 # Místní +Y dopředu. Kopyta, holeně, klouby, hříva a uzda.
 g.orb(0,-.093,1.35,.446,1.03,.451,m,12)
 g.orb(0,.51,1.37,.417,.49,.517,m,11)
 g.orb(0,-.74,1.38,.442,.56,.51,m,11)
 g.rod((0,.49,1.44),(0,1.05,2.03),.425,m,10,.218)
 g.orb(0,1.14,2.04,.214,.319,.223,m,10)
 g.rod((0,1.17,2.06),(0,1.59,1.65),.221,m,9,.145)
 g.orb(0,1.61,1.65,.161,.171,.143,old,10)
 for i in (-1,1):
  g.rod((.124*i,1.05,2.13),(.157*i,.98,2.44),.078,m,6,.021)
  g.orb(.195*i,1.25,2.063,.033,.059,.046,black)
  g.orb(.109*i,1.719,1.69,.035,.056,.039,black)
  for a,b in [(1,.67),(-1,-.8)]:
   v=b+.116*i*a
   leg=[(.25*i,b,1.36),(.264*i,v+.056,1.05),(.263*i,v-.176*(a<0),.64),(.258*i,v+.036*i,.221),(.26*i,v+.113,.117)]
   for j,r in enumerate([.19,.127,.072,.077]):g.rod(leg[j],leg[j+1],r,m,8,[.136,.069,.061,.082][j])
   g.orb(*leg[2],.085,.087,.093,m)
   g.turn(leg[-1][0],leg[-1][1],[(0,.106),(.12,.088)],dark,9)
  for a,b in [((.229*i,1.019,2.17),(.174*i,1.586,1.73)),((.17*i,1.58,1.72),(.41*i,.28,1.44)),((.418*i,.28,1.44),(.38*i,-.041,1.82))]:g.rod(a,b,.023,ced,5)
  g.orb(.182*i,1.577,1.721,.036,.039,.037,br)
  if load:
   g.box(i*.509,-.2,1.223,.395,.97,.586,wood)
   for v in [-.51,.14]:g.box(i*.509,v,1.206,.426,.089,.641,oak)
 g.rod((-.183,1.57,1.73),(.183,1.57,1.73),.023,br)
 for j in range(9):g.rod((0,.251+j*.085,1.91+j*.041),(-.144,.063+j*.093,1.53+j*.047),.111,dark,6,.027)
 g.rod((0,-1.23,1.63),(0,-1.51,.88),.098,old,9,.12);g.rod((0,-1.51,.89),(.074,-1.66,.25),.126,old,7,.076)
 g.orb(0,-.131,1.78,.53,.626,.17,platno[0]);harness(g,0,-.124,1.372)
 g.block(0,.12,1.12,2.84)
def soldiers():
 g=G('Čestná stráž',460)
 human(g,0,0,.066)
 g.l=1
 g.turn(0,0,[(.92,.201),(1.09,.199),(1.33,.267),(1.409,.197)],pat,10)
 for i in [-1,1]:g.orb(i*.172,.012,1.39,.136,.174,.101,br)
 g.turn(0,0,[(1.668,.218),(1.761,.218),(1.859,.156),(1.947,.033)],pat,12)
 g.cyl(0,0,1.681,.224,.036,gd)
 g.cyl(-.338,.175,0,.038,2.83,old,6)
 g.turn(-.338,.175,[(2.82,.076),(3.17,.003)],br,5)
 g.rod((.272,.24,.89),(.272,.322,.89),.37,red,14)
 g.rod((.272,.32,.89),(.272,.357,.89),.13,br,12)
 name=g.done()
 for x,y,a in [(1586,848,pi),(1600,848,pi),(1605,994,pi),(1617,994,pi),(1494,1061,WEST),(1494,1067,WEST),(1250,607,WEST),(1250,619,WEST),(1889,721,.9),(1704,281,0)]:
  place(name,x,y,H(x,y)+.048,a,cat='Posádka')
 for j in range(5):
  g=G('Kůň • '+str(j),480);horse(g,[oak,old,stary[1],ced,cream][j],j<2)
  name=g.done()
  for i,(x,y,a) in enumerate([(1642,877,pi),(1647,885,pi),(1641,899,.52),(1655,909,.31),(1569,912,EAST),(1573,912,EAST),(1578,915,0),(1581,913,0),(1292,618,1.59),(1303,608,1.57),(1365,619,-1.39),(1397,609,-1.54),(806,664,-1.53),(821,661,EAST),(848,663,WEST),(652,546,.15),(653,554,-.11),(655,567,pi),(655,585,pi),(720,591,2),(898,297,1.41),(817,312,.16),(876,317,pi),(1006,942,0),(1119,1285,.81)]):
   if i%5==j:place(name,x,y,6 if y in [618,608,619,609] else H(x,y)+.08,a,cat='Koně')
def city_detail():
 random.seed(812)
 soldiers()
 addition()

def study():
 # Severní trakt knihovny, místní +y k jihu. 6 + 4,40 nad hladinou plánu.
 g=G('Knihovna • čtenářské galerie')
 for i in [-1,1]:
  x=i*15.54
  # schody s pásem pochozích stupnic
  for j in range(24):
   y=-3.13+.24*j;z=.18+(j+1)*4.22/24
   g.box(x,y,.18,4.27,.241,z-.18,stone)
   g.box(x,y,z-.069,4.32,.256,.068,cream)
   surface(x+601,y+1164,4.32,.253,6+z)
  for b in [-1,1]:
   u=x+2.13*b;g.block(u,-.37,.117,5.75)
   for j in range(0,24,2):g.cyl(u,-3.13+.24*j,.29+(j+1)*4.22/24,.062,1.08,br)
   g.rod((u,-3.246,1.45),(u,2.528,5.55),.099,ced,8)
  for v in [-1,1]:
   x0=i*(6.34+v*.03)
   g.box(x0,3.55*v,.17,1.09,1.09,1,base,hit=True)
   plastika(g,x0,3.55*v,1.17,2.47,-1)
   for b in range(3):
    g.box(i*10.35+.3*b-.41,2.54*v,1.045,.24,.315,.054,platno[3+b],.26*b)
    g.box(i*10.35+.3*b-.41,2.54*v,1.098,.205,.28,.044,cream,.26*b)
  g.box(15.71*i,4.16,.11,10.96,3.37,4.29,ced)
  surface(601+15.71*i,1168.16,10.96,3.39,10.4)
  for u,w0 in [(11.84,3),(19.39,3.11)]:
   t=g.sub(i*u,2.61,4.4);parapet(g,0,0,w0,0);g.t=t
  g.block(10.24*i,4.14,.28,3.45)
  for j in [-1,1]:
   v=4.5;u=19.32*i
   g.cyl(u+.34*j,v,4.38,.073,1.03,ced)
  g.box(u,v,5.36,1.22,.921,.114,ced,hit=True);pot(g,u-.32,v,5.48,.142,navy)
  for k in range(4):g.box(u+.22,v,5.48+k*.066,.5,.381,.066,platno[k+2],.062*k)
  if i<0:
   g.box(x,5.89,4.4,8.52,.23,5.93,stone,hit=True)

   t=g.sub(x,5.89,4.4,pi);window(g,0,0,.62,2.43,3.92,cream);g.t=t
 # schodiště nezasahuje do hlavního půdorysu čítárny
 place(g,601,1164,6,cat='Knihovna • schody')
 g=G('Knihovna • studovna v patře')
 x,y=618,1179
 g.box(0,0,-1.27,11,16,5.67,base)
 g.box(0,0,10.74,11.55,16.41,.7,iv)
 surface(x,y,10.9,16.4,10.60)
 for i in [-1,1]:
  g.box(i*5.13,0,4.39,.76,16,6.51,iv,hit=True)
  for j in range(4):
   u=-5.85+j*3.91
   t=g.sub(i*5.46,u,4.4,-i*WEST);window(g,0,0,.99,1.86,3.58,navy);g.t=t
   t=g.sub(i*4.74,u,4.4,i*WEST);window(g,0,0,1.07,1.93,3.43,navy)
   g.box(0,.224,1.09,1.81,.065,2.63,alabastr)
   bars(g,0,.29,1.86,1.09,2.66);g.t=t
   g.box(i*3.27,u,4.4,1.43,2.49,.117,red)
   g.box(i*3.46,u,5.27,1.11,2.43,.107,ced,hit=True)
   for k in [-1,1]:
    g.box(i*3.42,u+k*.91,4.4,.861,.164,.88,oak)
    g.box(i*3.43,u+.168*k,5.389,.41,.333,.048,cream,k*.136)
    for m in range(5):g.box(i*3.43+(m-2)*.059,u+.163*k,5.441,.014,.24,.006,ced)
   pot(g,i*3.59,u+.71,5.38,.129,br)
   g.rod((i*3.59,u+.71,5.47),(i*3.53,u+.78,5.96),.012,white)
   stool(g,i*2.39,u,4.411)
   if j<3:g.box(i*3.54,u+1.83,4.4,2.19,.079,1.84,wood)
   g.box(0,u+1.66,10.39,10.31,.27,.39,ced)
  g.box(3.43*i,-7.51,4.38,3.96,.97,6.5,iv,hit=True)
  g.box(i*4.115,-8.51,.01,2.72,1.27,4.38,base)
 g.box(0,7.67,4.38,10,.81,6.5,cream,hit=True)
 t=g.sub(0,7.14,4.4,pi)
 for u in [-2.16,2.16]:shelf(g,u,0,0)
 g.t=t
 for h in [4.42,10.2]:g.box(0,0,h,11.18,16.28,.157,navy)
 g.box(0,0,4.578,9.55,15.92,.021,desky)
 g.box(0,0,4.608,3.35,15.68,.016,red)
 g.box(0,-8.58,4.25,4.49,1.5,.179,ced)
 surface(618,1170.31,4.49,1.79,10.422)
 arch(g,0,-7.54,4.41,3,4.73,.92,iv,navy)
 g.box(0,-7.66,9.12,3,.83,1.69,iv)
 place(g,x,y,6,cat='Knihovna • studovna')
def relief_depozitura():
 g=G('Depozitura • strážní brána a poškozené schodiště')
 # Čelo jižního traktu v ose budovy, samostatné věžice, dochované římsy.
 for j in [-1,1]:
  t=g.sub(12*j,0,0,pi)
  g.box(0,0,-1.21,6.21,5.21,23.93,base,hit=True)
  for h in [1.71,7.42,12.66,19.18,22.58]:
   g.box(0,0,h,6.63,5.64,.36,cream)
  for h in [2.41,8.4,14.4]:
   for i in [-1,1]:window(g,i*1.387,2.61,h,1.59,3.13,stary[3],False,True)
  chips(g,1,2.628,5.42,1.18,2.62,och)
  vine(g,j*1.93,2.92,16.91,12.6,11)
  g.turn(0,0,[(22.77,4.69),(23.46,4.41),(31.24,.17)],krytina[4],4,True,pi/4,2.25*pi)
  g.t=t
  for k in range(5):
   u=j*(18+11.64*k)
   g.box(u,0,-1.22,1.55,5.76,8.32,base,hit=True)
   for m in range(3):g.box(u,m*.56,6.81+m*.91,1.67,5.1-m*.92,.93,stone)
   g.box(u,1.97,9.47,1.57,2.62,11.42,stary[0])
   if k%2==1:
    vine(g,u,-2.81,8.66,5.62,8);weed(g,u,-2.96,.11)
   if k%2==0:
    fall(g,u-2,-2.61,3,2)
  for u in [4.6,6.52]:
   pillar(g,u*j,-3.39,.04,10.81,.592,base)
   g.box(j*u,-3.4,10.55,1.61,1.71,.54,cream)
 t=g.sub(0,-3.35,0,pi)
 arch(g,0,0,.11,9.21,10.57,1.19,stary[1],red)
 g.box(0,0,10.31,19.32,1.65,.53,base)
 for j in range(13):g.box((j-6)*1.41,.35,10.85,.88,1.07,.91,pale)
 g.t=t
 for j in [-1,1]:g.box(j*7.52,-2.85,.11,3.27,1.98,10.31,stary[3],hit=True)
 place(g,1097,1311,24,cat='Konvent • Depozitura')
 # pravidelné lemy původního parku s porušenou zdí
 g=G('Noliasovy zahrady • aleje a zavlažovací nádrž')
 for j in [-1,1]:
  for i in [-1,1]:
   u=i*26;v=j*12
   for k in [-1,1]:
    g.box(u,v+k*6.92,-.42,37,.444,.84,base,hit=True)
    g.box(u+k*18.5,v,-.42,.37,13.97,.882,stone,hit=True)
   for k in range(6):
    x=u-14.91+k*5.96
    if not (i<0 and j<0) and H(946+x,1265+v)>23.8:tree(946+x,1265+v,1 if k%3 else 0,U(.85,1.47))
    weed(g,x-1,v-.84,.04,41)
   for k in range(3):
    g.box(u+6*k-6,v-j*8.15,.09,3.44,.81,.45,stone,hit=True)
    g.box(u+6*k-6,v-j*8.15,.5,3.67,.9,.14,cream)
 for i in range(8):
  a=i*pi/4
  t=g.sub(0,0,0,a);g.box(0,3.85,-.283,3.29,.523,.976,base)
  g.box(0,3.85,.642,3.36,.63,.156,cream);g.t=t
 g.cyl(0,0,.09,3.93,.11,hlina,8,hit=True)
 g.turn(0,0,[(.17,1.36),(.44,1.17),(.61,1.23),(.86,.85),(1.71,.78),(1.97,.82)],stary[2],8)
 for k in range(12):weed(g,2.49*cos(k*.55),2.43*sin(k*.55),.21)
 place(g,946,1265,24,cat='Konvent • zahrady')

def ferry():
 dock('Přístaviště Laboratoře',460,1427,460,1452,5.89,2.45)
 g=G('Přívoz • akademická pramice')
 # Ponor a obšívka trupu, dvoustranná pramice se sluneční clonou.
 for i in [-1,1]:
  def edge(j,h):return (i*(1.751-.0095*j*j)*(.778+.202*h),j*.55,h+.14*(j/10)**4)
  for j in range(-10,10):
   for k in range(8):
    z0=-.63+k*.264
    g.face([edge(j,z0),edge(j+1,z0),edge(j+1,z0+.266),edge(j,z0+.266)],ced if k%2 else wood)
   for z0,m,w in [(1.52,ced,.079),(1.21,jade,.147),(.53,old,.082)]:beam(g,edge(j,z0),edge(j+1,z0),w,m)
  for j in range(-10,11,2):beam(g,edge(j,1),edge(j,1.52),.097,old)
  for j in [-1,1]:
   g.cyl(i*1.41,j*2.88,.89,.079,2.72,ced)
   for h in [1.32,2.96,3.54]:g.cyl(i*1.41,j*2.88,h,.12,.14,honey)
  beam(g,(i*1.41,-3.18,3.53),(i*1.41,3.18,3.53),.14,ced)
  for j in range(9):
   v=(j-4)*.68
   g.face([(0,v-.34,4.14),(0,v+.34,4.14),(1.75*i,v+.34,3.46),(1.75*i,v-.34,3.46)],platno[3] if j%2 else platno[5])
   g.box(i*1.73,v,3.23,.038,.677,.24,platno[3] if j%2 else platno[5])
  g.box(0,i*5.5,-.4,1.59,.138,2.09,old)
  g.box(i*1.11,0,1.226,.54,4.45,.144,ced)
  for j in [-1,1]:g.box(i*1.11,j*1.94,.97,.45,.16,.28,old)
 for j in range(-14,15):g.box(0,j*.377,.816,3.38-.0088*j*j,.37,.143,pick([ced,wood,honey]))
 g.rod((-1.4,-5.43,1.14),(.91,-4.41,3.5),.059,ced)
 g.box(-.61,-4.23,1,.76,1.06,.64,wood)
 human(g,.63,-3.91,.956)
 for j in range(4):g.box(.71,-4.41,1.18,.38,.84,.107,platno[j+1])
 place(g,510,1373,0,cat='Přívoz')
 # Stráž u nástupní cesty. 
 for i in [-1,1]:
  light(460+3.33*i,1453);light(509+1.94*i,1357,2.45)
  for j in range(6):
   y=1453+j*4.77
   g=G('Ostrov • okraj cesty '+str((i,j)),850)
   g.box(0,0,-1.62,1.28,1.28,2.71,stone,hit=True)
   g.box(0,0,1.01,1.42,1.42,.24,cream)
   place(g,460+i*4.88,y,cat='Laboratoř')
def addition():
 relief_depozitura();ferry()
 # Zavětrování lešení při opravě obezdívky Kamenného mostu
 g=G('Most • poškozené spáry a tesařské lešení')
 for i in range(9):
  x=i*2.89
  for j in [-1,1]:
   y=j*1.39
   g.cyl(x,y,-7.8,.134,10.43,ced,8)
   for h in [-4.6,-1.9,.61,1.62]:
    for k in range(4):g.cyl(x,y,h+.044*k,.165,.035,honey,8)
   if i<8:
    if i%2:beam(g,(x,y,-4.79),(x+2.89,y,1.83),.133,old)
    else:beam(g,(x,y,1.83),(x+2.89,y,-4.79),.133,old)
  for h in [-4.7,-2.14,.42]:g.box(x,0,h,.18,3.74,.19,ced)
 for h in [-4.52,-1.94,.63]:
  for j in range(8):g.box(11.57,j*.35-1.23,h,24.51,.324,.14,pick([wood,ced,honey]))
 for v in [-1.4,1.4]:g.box(11.57,v,1.74,24.1,.16,.14,old)
 for j in range(13):g.box(U(2,6),U(-.746,.74),.77,.67,.316,.257,pick(kamen),U(-.7,.7))
 place(g,1313,626.91,6,cat='Mosty')
 for j in range(7):
  x=1311+4.19*j
  g=G('Most • opravená spára '+str(j),320)
  for i in range(4):g.box(U(-1.3,1.15),U(-.42,.39),.006,.508,.334,.021,pick(kamen[:3]),.03)
  place(g,x,622,6,cat='Mosty')
 # Dvojice kolejí v prašných cestách
 for j,(w,pts,m) in enumerate(ways):
  if m!=hlina or w<6:continue
  path=LineString(pts);g=G('Koleje • cesta %03d'%j,1160);last=None
  for v in np.arange(0,path.length,1.52):
   p=path.interpolate(v);q=path.interpolate(v+.29);a=atan2(q.y-p.y,q.x-p.x)
   xx=p.x;yy=p.y
   if H(xx,yy)<3 or N(0,33)==0:last=None;continue
   vv=[]
   for b in (-1,1):
    for e in (-1,1):
     d0=b*1.14+e*.124+.345*sin(v*.046);x=xx-d0*sin(a);y=yy+d0*cos(a)
     vv.append((x,y,H(x,y)+.118))
   if last:
    for k in [0,2]:g.face([vv[k],vv[k+1],last[k+1],last[k]],stary[0])
   last=vv
  place(g,0,0,0,cat='Cesty')
 # Stín pod stromy, torza dlažby a stopy po výstroji na cvičišti.
 for i,(x,y) in enumerate([(923,1353),(937,1337),(952,1376),(912,1374),(942,1384),(890,1406),(954,1311),(911,1400)]):
  g=G('Spáry v dlažbě • '+str(i),430)
  for j in range(24):
   u=U(-4,4);v=U(-3,3)
   g.box(u,v,.018,U(.32,.68),U(.31,.52),U(.061,.116),pick([stone,base,pale]),U(-.23,.23))
   if j%3==0:weed(g,u,v,.091,18)
  place(g,x,y,24,cat='Konvent • ruiny')
 # Detail řemesel a náklad
 for i in range(6):
  g=G('Zásilka • '+str(i),620)
  g.l=1
  for k in range(3):
   u=k*1.31
   if k==1 and i%2==0:
    keg(g,u,0,0);continue
   if k==2:sack(g,u,0,.03,omitka[0]);sack(g,u+.63,.46,.03,stary[2]);continue
   g.box(u,0,0,1.14,1.33,1.04,ced)
   for j in [-1,1]:
    for h in [.036,.893]:g.box(u,.655*j,h,1.21,.108,.13,wood)
    beam(g,(u-.48,.682*j,.04),(u+.48,.682*j,1.04),.11,honey)
    for b in [-1,1]:g.box(u+b*.538,.63*j,.012,.146,.146,1.06,wood)
   for b in range(6):g.box(u,.214*b-.53,1.035,1.15,.202,.081,pick([wood,ced]))
  name=g.done()
  for x,y,a in [[790+i*21,323,.112],[755+i*26,283,0],[1278+i*2,1421+i*14,1.42],[783+i*19,111,.027],[653,445+i*17,1.58],[799+20*i,680,.1]]:
   place(name,x,y,H(x,y)+.073,a,cat='Náklady')

def bench(k):
 g=G('Dílna • '+['sedlář','dílna mečíře','barvíř','obuvník','vetesník','kostky','obilní trh','švec u trhu'][k],510)
 for i in [-1,1]:
  for j in [-1,1]:
   u=i*2.83;v=1.38*j
   g.cyl(u,v,-.45,.082,3.98,ced,7,True)
   g.cyl(u,v,3.15,.146,.11,br,7)
   beam(g,(u,v,2.4),(i*2.14,v,3.21),.115,old)
  beam(g,(-3.17,i*1.38,3.24),(3.17,i*1.38,3.24),.146,ced)
  beam(g,(2.86*i,-1.84,3.31),(2.86*i,1.84,3.31),.115,ced)
  for j in range(13):
   def p(a,b):return ((a-6.5)*.49,i*b,4.16-.48*b-.112*sin(b*pi/1.82))
   m=platno[[0,9,3,7,6,8,2,1][k]] if j%3 else platno[5]
   for b in range(4):g.face([p(j,b*.465),p(j+1,b*.465),p(j+1,(b+1)*.465),p(j,(b+1)*.465)],m)
   g.face([p(j,1.86),p(j+1,1.86),((j-5.73)*.49,1.86*i,3.06),((j-6)*.49,1.86*i,2.97),((j-6.32)*.49,1.86*i,3.06)],m)
  g.box(i*2.81,0,.03,.13,.15,4.13,ced,hit=True)
 beam(g,(-3.24,0,4.13),(3.24,0,4.13),.154,oak)
 g.l=1
 g.box(0,.82,.039,4.88,1.03,.79,ced,hit=True)
 for j in range(5):g.box(0,1.344,j*.167,4.91,.094,.141,wood)
 g.box(0,.82,.83,5.08,1.21,.13,honey)
 human(g,-.73,-.22,.11,k%2)
 g.l=2
 for j in range(5):
  x=(j-2)*.94
  if k==0:
   g.box(x,.97,.94,.18,.16,.51,oak);harness(g,x,.931,1.01)
  if k==1:
   blade(g,x,.79,.96,U(1.38,1.72));blade(g,x+.21,.76,.96,1.11)
   if j in [0,2,4]:shield(g,x,1.411,.615,platno[j])
  if k==2:
   for s0 in range(4):g.box(x,.911,.97+s0*.131,.814,.95,.13,pick(platno),U(-.067,.067))
   for n in range(2):g.cyl(x+n*.31,-1.21,.093,.173,U(1.7,2.82),pick(platno),9)
  if k in [3,7]:
   for i in [-1,1]:
    u=x+i*.14
    g.orb(u,.98,1.042,.125,.212,.088,old)
    g.orb(u,1.082,1.083,.114,.117,.079,ced)
    if j%2==0:g.turn(u,.914,[(1.06,.107),(1.39,.093),(1.65,.123)],ced,7)
    else:
     for b in range(3):g.box(u,.97+b*.043,1.127,.175,.023,.023,wood)
   g.box(x,.96,.96,.71,.64,.046,ced)
  if k in [4,5]:
   if k==4:
    pot(g,x,1,.97,.32,pick([jade,cu,br,navy]));pot(g,x+.362,.642,.97,.201,pick([red,white,br]))
    g.cyl(x,-1.31,2,.016,1.59,old,5)
    g.turn(x,-1.31,[(1.49,.067),(1.71,.21),(1.96,.21),(2.04,.086)],svetlo,6)
    for h in [1.73,1.92]:g.cyl(x,-1.31,h,.228,.041,br,6)
   else:
    g.box(x,.93,.96,.86,.75,.03,platno[7],.07)
    for j0 in range(6):
     xx=x+U(-.31,.31);yy=U(.681,1.21)
     g.box(xx,yy,.997,.109,.109,.109,iv,.13)
     for b in [-1,1]:g.cyl(xx+b*.024,yy,1.106,.013,.002,dark,5)
    pot(g,x-.19,.647,.991,.151,br)
  if k==6:
   sack(g,x,.92,.968,pick([omitka[0],stary[1],honey]))
   for a in range(8):g.orb(x+U(-.27,.28),1.32,.99,.049,.043,.039,och,5)
 if k in [1,2,6]:
  # kupecká váha s miskami
  g.cyl(1.84,1.12,.976,.034,1.53,br)
  beam(g,(1.05,1.12,2.39),(2.51,1.12,2.49),.066,br)
  for j in [-1,1]:
   x=1.84+j*.63
   g.turn(x,1.12,[(1.91,.058),(2.01,.26)],gd,12)
   for i in range(3):g.rod((x,1.12,2.44+j*.04),(x+.26*cos(i*tau/3),1.12+.26*sin(i*tau/3),2),.011,br,4)
 return g.done()
def ateliers():
 state=random.getstate();random.seed(779)
 stock=[bench(i) for i in range(8)]
 for i,(x,y,a,k) in enumerate([(796,996.6,0,0),(807,996,0,1),(819,996.5,0,2),(837,997,0,3),(1101,1024,0,4),(1113,1025,0,5),(1123,1026,0,4),(709,11,WEST,6),(709,1,WEST,6),(636,525,EAST,7),(460,1131,0,2),(448,1131,0,4)]):
  place(stock[k],x,y,H(x,y)+.033,a,cat='Pouliční dílny')
  for j in [-1,1]:
   u,v=rot(j*1.64,2.57,a);person(x+u,y+v,a+pi+.39*j)
 # Náklad na venkově a proutěné rohože ve stínu přístřešku.
 g=G('Výmlat obilí',680)
 for j in range(6):
  for i in range(4):
   u=i*1.61;v=j*1.38
   g.rod((u,v,.56),(u+1.23,v,.56),.496,honey,10)
   for n in [.23,.96]:g.rod((u+n,v,.56),(u+n+.05,v,.56),.503,ced,10)
   g.l=2
   for n in range(13):g.rod((u,v,.56),(u+U(1.51,1.66),v+U(-.56,.56),.61+U(-.56,.56)),.023,omitka[0],4)
   g.l=0
 g.block(3,3.5,6.42,8.46)
 place(g,716,2,cat='Zámostí')
 # Cesta u ostrovního mola
 for j in range(6):
  y=1453+j*4.77
  for i in [-1,1]:
   x=460+4.88*i
   g=G('Laboratoř • svah '+str((i,j)),1450)
   if j<5:
    dx=H(x,y+4.77)-H(x,y)
    for h in [.56,1.06]:g.rod((0,0,h),(0,4.77,h+dx),.088,ced)
   if j%2==1:
    g.turn(0,0,[(1.25,.48),(1.73,.19),(1.77,.51)],pat,8)
    g.orb(0,0,2.05,.268,.268,.39,alabastr)
   place(g,x,y,cat='Laboratoř')
 for j in range(21):
  for i in [-1,1]:
   x=460+i*U(9,12);y=1453+j*2.35;g=G('Šalvěj '+str((i,j)),580)
   weed(g,0,0,.06,47)
   g.orb(0,0,.33,.79,.86,.61,pick(listi))
   place(g,x,y,cat='Laboratoř')
 g=G('Terasa • říční mozaika')
 for j in (-1,1):
  u=j*33
  for r,m in [(5.8,red),(5.43,cream),(4.96,jade),(4.47,navy),(3.79,white),(3.13,jade),(2.64,red),(1.69,navy),(1.12,red)]:
   ring(g,u,-6.5,.165,r,.211,.024,m,40)
  for b in range(12):
   a=b*pi/6
   g.box(u+3.46*cos(a),-6.5+3.46*sin(a),.177,.847,.847,.022,jade if b%2 else blue,a+pi/4)
 place(g,1477,1068,50,WEST,cat='Citadela • palác')
 random.setstate(state)

