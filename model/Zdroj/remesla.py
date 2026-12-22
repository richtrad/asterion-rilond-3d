# Prostorové detaily podle Písků proroctví, s. 9 a 14–16.
C['sedyMramor']=[139,145,147,1]
def plastika(g,x,y,z,height,typ,mat=white):
 # Osa sochy je místní Z, přední strana +Y. Všechny rozměry jsou relativní k výšce.
 a=g.sub(x,y,z);l=g.l;g.l=1
 k=height
 def o(x,y,z,w,d,h,m=mat,n=12):g.orb(x*k,y*k,z*k,w*k,d*k,h*k,m,n)
 def r(p,q,w,d=None,m=mat):g.rod(tuple(k*b for b in p),tuple(k*b for b in q),w*k,m,9,(d or w)*k)
 def t(prof,m=mat):g.turn(0,0,[(h*k,w*k) for h,w in prof],m,20)
 t([(0,.174),(.028,.174),(.045,.157),(.05,.157)],cream)
 t([(.04,.154),(.09,.147),(.428,.109),(.527,.102),(.607,.078),(.718,.119),(.788,.13),(.834,.059),(.861,.049)])
 for j in range(24):
  b=j*tau/24
  def q(h,d,ang):return (d*cos(ang),d*sin(ang),h)
  r(q(.068,.148,b),q(.593,.077,b+.35),.014 if j%2 else .009,.006)
 o(0,.009,.901,.069,.076,.092)
 o(0,.079,.896,.013,.017,.024)
 o(0,-.029,.938,.083,.086,.061)
 for i in [-1,1]:
  o(i*.029,.079,.919,.024,.009,.006)
  o(i*.028,.081,.906,.012,.006,.005)
  if typ>=0:
   o(.061*i,-.023,.88,.036,.056,.104)
   for j in range(5):r((.049*i+.007*i*j,-.006-.012*j,.924),(.097*i,-.055+.013*j,.778),.012,.022)
  else:
   o(.056*i,-.004,.902,.026,.057,.068)
   o(0,.062,.844,.062,.057,.08)
  fore=(i*.185,.069,.59)
  hand={0:(i*.247,.172,.51),1:(i*.052,.173,.657),2:(i*.096,.132,.793)}.get(typ,(i*.116,.219,.633))
  r((i*.109,0,.769),fore,.061,.045);r(fore,hand,.047,.03);o(*hand,.032,.043,.039)
  if typ<0:
   g.box(i*.085*k,.215*k,.671*k,.172*k,.042*k,.179*k,mat,i*.19)
   g.box(i*.086*k,.24*k,.679*k,.158*k,.009*k,.154*k,cream,i*.19)
   for j in range(4):g.box(i*.086*k,.25*k,(.638+j*.025)*k,.124*k,.008*k,.003*k,base,i*.19)
 if typ==1:
  o(0,.194,.739,.064,.061,.066,gd)
 if typ==2:
  for i in range(9):r((.073*cos(i*tau/9),.073*sin(i*tau/9),.958),(.087*cos(i*tau/9),.087*sin(i*tau/9),1.045),.015,.002,gd)
 g.l=l;g.t=a
def kniznice(g):
 # Ústřední hala, postranní schodiště k uzavřeným galeriím
 l=g.l;g.l=1
 for i in [-1,1]:
  x=i*17.94
  for j in range(19):
   g.box(x,3.8-.39*j,.18,4.4,.405,.222*(j+1),cream)
   for b in [-1,1]:
    if j%2==0:g.cyl(x+2.19*b,3.8-.39*j,.41+.222*j,.059,1.08,br)
  g.block(x,.27,4.55,7.52)
  g.box(x,-4.41,4.11,4.68,2.38,.29,ced)
  for b in [-1,1]:
   g.rod((x+2.19*b,3.84,1.47),(x+2.19*b,-3.53,5.63),.092,wood)
   u=i*(6.34+b*.03)
   g.box(u,3.55*b,.17,1.09,1.09,1,base,hit=True)
   plastika(g,u,3.55*b,1.17,2.47,-1)
  for j in [-1,1]:
   for b in range(3):
    g.box(i*10.35+.3*b-.41,2.54*j,1.045,.24,.315,.054,platno[3+b],.26*b)
    g.box(i*10.35+.3*b-.41,2.54*j,1.098,.205,.28,.044,cream,.26*b)
 g.l=l
def relief():
 # Smaltované štíty, vývěsní konzoly, keramika, námořní vybavení a nástroje.
 def emblem(x,y,a,k,m,name):
  g=G('Vývěsní štít • '+name,228)
  for i in [-1,1]:
   g.rod((i*1.03,-1.84,5.71),(i*1.03,0,5.71),.076,br)
   g.rod((i*1.03,-1.84,6.53),(i*1.03,0,5.71),.041,br)
   g.cyl(i*1.03,0,4.86,.029,.87,br)
  g.box(0,0,3.31,2.93,.152,1.68,oak)
  g.box(0,0,3.39,2.72,.18,1.53,m)
  for i in [-1,1]:
   g.box(0,0,4.14+.735*i,2.75,.189,.057,gd)
   g.box(1.33*i,0,3.42,.066,.19,1.47,gd)
  if k=='fish':
   g.orb(.13,.129,4.21,.817,.102,.382,gd)
   g.orb(.588,.201,4.31,.064,.042,.063,dark,7)
   g.face([(-.41,.138,4.21),(-1.12,.138,4.69),(-1.12,.138,3.72)],gd)
  if k=='anchor':
   g.rod((0,.149,3.69),(0,.149,4.71),.064,gd)
   g.rod((-.43,.149,4.45),(.43,.149,4.45),.059,gd)
   for i in [-1,1]:
    g.rod((0,.149,3.61),(.69*i,.149,3.99),.071,gd)
    g.face([(.82*i,.15,4.25),(.41*i,.15,4.05),(.78*i,.15,3.86)],gd)
  if k=='mortar':
   g.turn(0,.148,[(3.63,.37),(3.75,.261),(3.9,.51),(4.36,.62),(4.42,.69)],cu,16)
   g.rod((0,.158,4.12),(.63,.158,4.75),.081,gd,10,.126)
  if k=='axe':
   g.rod((-.38,.154,3.53),(.29,.154,4.69),.078,wood)
   g.face([(.46,.19,4.58),(-.28,.19,4.82),(-.57,.19,4.32),(.39,.19,4.36)],white)
  if k=='book':
   for i in [-1,1]:
    g.box(.451*i,.18,3.65,.91,.125,1.046,cream,i*.127)
    for j in range(5):g.box(.46*i,.26,3.83+j*.16,.626,.063,.029,old,i*.127)
  if k=='vine':
   for j in range(4):
    for i in range(4-j):g.orb((i-1.5+j*.5)*.303,.195,4.42-j*.236,.148,.11,.14,gd,8)
   g.orb(-.18,.16,4.68,.342,.109,.106,listi[1])
  place(g,x,y,H(x,y),a,cat='Vývěsní štíty')
 for params in [(925,583.93,0,'anchor',navy,'Kir'),(1209.34,865,EAST,'fish',jade,'Rybářka'),(1064,802.62,pi,'axe',red,'U Sekery'),(484,1161.8,pi,'book',navy,'U Grimoáru'),(678.9,890,EAST,'mortar',jade,'Apatyka'),(1655.46,552.82,.29,'vine',red,'Mučanská vinárna')]:
  emblem(*params)
 g=G('Kotevní lana, úvazy a vazáky',368)
 for b in [-1,1]:
  g.cyl(b*.61,0,.01,.134,.54,br);g.cyl(b*.61,0,.52,.232,.068,dark)
  for i in range(5):ring(g,b*.61,0,.11+.063*i,.206,.068,.059,honey,12)
 for j in range(8):
  ring(g,0,1.21,.031+.007*j,.81-j*.075,.068,.087,honey,32)
 for i in range(10):g.rod((-.59,.183,.16+i*.031),(.61,-.181,.16+i*.031),.038,honey,5)
 moor=g.done()
 for x,y,a in [(781,241,0),(785,226,0),(868,230,pi),(874,206,0),(812,261,pi),(1334,1483,0),(1336,1436,0)]:
  place(moor,x,y,3,a,cat='Přístavní výstroj')
 g=G('Sušení rybářských sítí',208)
 for i in [-1,1]:g.cyl(2.42*i,0,-.26,.092,3.26,ced,8)
 def pt(i,j):return (i*.242,.24*sin(j*.42+i*.18),2.72-.16*j-.49*(1-i**2*.01))
 for i in range(-10,10):
  for j in range(11):
   for b in [0,1]:g.rod(pt(i,j+b),pt(i+1,j+1-b),.014,honey,3)
  if not i%2:g.orb(*pt(i,0),.084,.072,.113,cu)
 nets=g.done()
 for x,y,a in [(795,279,0),(797,296,0),(839,281,.14),(1315,1506,0),(1220,878,0)]:
  place(nets,x,y,H(x,y) if y<1400 else 3,a,cat='Přístavní výstroj')
 # Počítací stoly, zlato a váhy v Gildě
 g=G('Gilda • směnárenská váha',137)
 g.cyl(0,0,0,.25,.082,br)
 g.cyl(0,0,0,.039,1.21,br)
 g.rod((-.68,0,1.04),(.68,0,1.16),.037,gd,10)
 for j in [-1,1]:
  h=.436+.06*j;g.turn(.65*j,0,[(h,.08),(h+.11,.293),(h+.16,.32)],gd,12)
  for k in range(3):g.rod((j*.65,0,1.11+j*.06),(j*.65+.306*cos(k*tau/3),.306*sin(k*tau/3),h+.16),.011,br,4)
 scaleName=g.done()
 for j in [-1,1]:
  for i in [-1,0,1]:place(scaleName,860+j*14.21+6*i,544.75,7.52,cat='Gilda')
 g=G('Kotlík • drobná kašna',350);fountain(g,0,0,0,1.86);place(g,753,1169,H(753,1169),cat='Univerzita')
 for x,y in [(772,1164),(771,1155),(779,1155)]:
  g=G('Kotlík • lavice '+str(x));table(g,0,0,0);place(g,x,y,H(x,y),cat='Univerzita')
