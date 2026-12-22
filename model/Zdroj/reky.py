def bridge():
 g=G('Kamenný most • Duren');w=22;d=156
 g.box(0,0,-1.34,d,w,1.34,dlazba)
 for j in [-1,1]:
  g.box(0,j*10.88,-1.61,d,.79,2.25,stone,hit=True)
  g.box(0,j*10.88,.63,d,1,.29,pale)
  for i in range(-9,10):
   g.box(i*8,j*10.88,.91,1.11,1.2,.51,cream)
   if i%3==0:lamp(g,i*8,j*10.88,1.39)
  for i in [-1,1]:tower(g,i*72,j*11.74,-8.6,4.52,20,stone,2,krytina[4])
 for i in range(-3,4):
  g.cyl(i*26,0,-10,2.42,8.85,base,12)
  g.box(i*26,0,-8.77,3.8,22,7.36,stone)
  for j in [-1,1]:
   g.cyl(i*26,j*10.62,-9,2.7,7.71,stone,8)
   g.turn(i*26,j*10.62,[(-1.36,3.19),(.07,2.11)],base,8)
 for i in range(6):
  x=-65+26*i
  for k in range(18):
   def pt(k,j,b):return (x-11.82*cos(k*pi/18),j*10.93,-1.33 if b else -6.99+5.25*sin(k*pi/18))
   g.shape([pt(k+p,j,b) for j in [-1,1] for p,b in [(0,0),(1,0),(1,1),(0,1)]],[(0,1,2,3),(4,7,6,5),(0,4,5,1)],pick([pale,base,stone]))
 place(g,1324,613,6,cat='Mosty');surface(1324,613,d,21.5,6)
 gate('Západní mýtnice',1256,613,19,WEST,6,3.3,12)
 for x in [1268,1381]:place(wagon,x,618,6,WEST,cat='Vozy')
 for x in [1275,1286,1317,1348,1382]:
  for j in [-1,1]:person(x,613+j*U(3,8),z=6)
def dock(name,x,y,u,v,w,h,rails=False):
 d=hypot(u-x,v-y);a=atan2(v-y,u-x)
 g=G(name);g.box(0,0,-.52,d,w,.441,old)
 for i in range(round(d/.44)):
  dx=d/round(d/.44);g.box(i*dx-d/2+dx*.5,0,-.104,dx-.013,w+.063,.107,pick([ced,wood,honey,ced]))
 for i in [-1,1]:
  g.box(0,w*i*.41,-.81,d,.35,.39,oak)
  if rails:
   for j in [.51,1.11]:g.box(0,w*i*.465,j,d,.18,.18,ced,hit=j<1)
  for k in np.linspace(-d/2+.24,d/2-.24,round(d/4)):
   g.cyl(k,w*i*.463,-h-2,.248,h+(3.36 if rails else 2.53),oak,8,True)
   g.cyl(k,w*i*.463,1.319 if rails else .5,.29,.12,br,8)
 place(g,(x+u)/2,(y+v)/2,h,a,cat='Doky');surface((x+u)/2,(y+v)/2,d,w,h,a)
def vessel(k):
 g=G('Říční bárka' if not k else 'Plachetnice '+str(k),2900)
 length=17.7;w=4.26
 def p(i,j,r,h):
  t=i/10;return (length*t,j*(1-abs(t)**2.4)*r*w,h+.97*t*t+.48*t**8)
 for i in range(-10,10):
  for j in [-1,1]:
   for k0,(v,z,u,h,m) in enumerate([(.53,-.77,1,1.43,oak),(1,1.43,1,1.62,gd),(1,1.62,.948,2.55,ced),(.948,2.55,.97,2.73,cream)]):
    g.face([p(i,j,v,z),p(i+1,j,v,z),p(i+1,j,u,h),p(i,j,u,h)],m)
   if i%2==0:g.rod(p(i,j,.94,2.61),p(i,j,.94,3.47),.076,oak)
   g.rod(p(i,j,.94,3.47),p(i+1,j,.94,3.47),.076,wood)
  g.face([p(i,-1,.949,2.41),p(i+1,-1,.949,2.41),p(i+1,1,.949,2.41),p(i,1,.949,2.41)],wood)
 if k:
  g.box(-10,0,2.66,6.51,5.41,2.24,oak);g.box(-10,0,4.86,7,5.74,.26,wood)
  for j in [-1,1]:
   for x in range(-12,-7):g.box(x,j*2.71,3.66,.61,.09,.7,alabastr)
  g.rod((13,0,2.35),(24,0,6.3),.19,ced)
  for x,h in [(-6,19),(4,23),(11,14)]:
   g.rod((x,0,2.42),(x,0,h),.23,ced,9,.096)
   pennon(g,x,0,h,platno[k],2.45)
   for i in [-1,1]:
    for j in [-1,1]:g.rod((x,0,h-2),p(min(9,round(x/1.77)+i*3),j,.98,2.68),.044,dark,5)
   for v in [h-2,h*.65]:
    g.rod((x-2,-5.7,v),(x+2,5.7,v),.114,wood)
    def sail(u,t):return (x+u*2+2.32*sin(pi*t)*(1-.32*u*u),5.7*u,v-t*(h*.3 if k!=3 else 1.24)+.62*u*u*t)
    for i in range(-5,5):
     for j in range(5):g.face([sail(i/5,j/5),sail((i+1)/5,j/5),sail((i+1)/5,(j+1)/5),sail(i/5,(j+1)/5)],platno[k] if k==1 and i%3==0 else iv)
 else:
  for i in range(-4,5):
   for j in [-1,1]:keg(g,i*1.72,j*1.35,2.63)
 return g.done()
def waterfront():
 bridge()
 dock('Dřevěný most přes Y’b',699,132,727,312,15.4,4,True)
 dock('Molo hlavního přístavu',783,310,783,219,8,3)
 dock('Molo u celnice',871,299,871,188,9,3)
 dock('Vykládka',810,302,810,246,7,3)
 dock('Čelo mola',768,218,798,218,7,3)
 dock('Severní sklady',777,127,777,184,9,3)
 dock('Zemské desky • překladiště',900,120,900,165,8,3)
 dock('Mlýnská lávka',396,259,381,138,4,4,True)
 dock('Přístaviště kolejí',509,1319,510,1366,5.6,2.45)
 dock('Říční molo',1284,1503,1341,1503,9,3)
 dock('Říční přístav pod Konventem',1337,1505,1332,1415,11,3)
 for i,x in enumerate([780,840,903]):
  estate('Doky • sklad '+str(i),x,346,48,21,8,pi,stary[i],ced,3)
  estate('Zámostí • sýpka '+str(i),x,89,51,28,10,0,pale,red,3)
 paint(839,300,146,50,dlazba)
 mark(24,1273,1445,'Říční bárky pod Depoziturou.','molo')
 for j in range(3):estate('Sklad u Durenu '+str(j),1260+j*6,1436+34*j,24,17,7,EAST,stary[1],ced,3)
 boats=[vessel(j) for j in range(4)]
 for x,y,a,k,r in [(850,209,0,2,1.4),(831,246,0,3,1.05),(949,171,.32,1,1.3),(988,200,0,2,1.06),(747,188,pi/2,3,1.1),(803,185,-.15,0,.68),(912,192,pi/2,0,.7),(1051,170,0,2,1.42),(1277,46,-1.2,1,1.64),(1271,368,1.32,2,1.18),(1362,1436,1.4,0,.86),(1352,1497,1.58,0,.52),(1317,1250,.91,0,.58),(647,278,-.34,0,.69),(521,1362,1.15,0,.39),(492,1420,.69,0,.56),(563,356,-.64,0,.64)]:
  place(boats[k],x,y,0,a,r,cat='Lodě')
 for x,y in [(785,275),(873,241),(808,277),(1336,1466),(899,155)]:
  g=G('Jeřáb '+str(x));g.cyl(0,0,0,.44,8.71,ced,10,True)
  g.rod((-2,0,4),(7,0,8),.266,wood);g.rod((0,0,8.65),(7,0,8),.067,dark)
  g.rod((6,0,7.64),(6,0,3.65),.058,oak,6)
  g.box(6,0,2.5,1.74,1.49,1.36,wood)
  for j in [-1,1]:g.box(6+j*.61,0,2.45,.136,1.54,1.44,oak)
  place(g,x,y,3)
 for j in range(8):
  g=G('Zásoby '+str(j),580)
  for i in range(5):keg(g,0,i*1.24,0,.49)
  g.block(0,2.5,1,6)
  g.box(1.43,1,.01,1.51,2,1.66,wood,hit=True)
  for i in range(4):g.box(1.43,1,.37*i+.16,1.61,2.05,.08,oak)
  place(g,783+16*j,298,3)
 for _ in range(25):person(U(790,907),U(290,318))
 for i,x,y in [(1,278,401),(2,358,350),(3,410,270)]:
  estate('Mlýn '+str(i),x,y,27,15,10,-.47 if i<3 else 0,pale,ced,3)
  g=G('Kolo mlýna '+str(i))
  for j in range(20):
   def q(j,b):return (5*cos(j*pi/10),b,5*sin(j*pi/10))
   g.rod(q(j,-1.6),q(j,1.6),.32,wood,5)
   for b in [-1.4,1.4]:
    g.rod(q(j,b),q(j+1,b),.21,oak);g.rod((0,b,0),q(j,b),.113,ced)
  g.rod((0,-23,0),(0,2,0),.44,oak)
  place(g,x+(12 if i<3 else 0),y+(24 if i<3 else -22),4.4,-.47 if i<3 else pi,cat='Mlýny')
 estate('Úřad zemských desek',657,77,51,31,11,0,cream,red,1)
 for i in range(5):
  a=tau*i/5;bastion('Ochrana Laboratoře '+str(i),465+50*cos(a),1499+39*sin(a),3.2,10,0)
 estate('Laboratoř',466,1497,44,31,15,0,base,navy,4)
waterfront()

