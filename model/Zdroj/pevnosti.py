def wall(x,y,u,v,h=8,d=3.4,m=stone,mer=True,cat='Opevnění'):
 dist=hypot(u-x,v-y);a=atan2(v-y,u-x)
 nn=max(1,ceil(dist/5));g=G('Zeď %s %s – %s %s'%(x,y,u,v))
 g.block(0,0,dist,d)
 for j in range(nn):
  t=(j+.5)/nn;z=H(x+(u-x)*t,y+(v-y)*t);dx=dist/nn
  g.box(dist*(t-.5),0,z-4,dx+.018,d,h+4,m)
  g.box(dist*(t-.5),0,z+h-.48,dx+.023,d+.43,.5,pale)
  if mer:
   for b in [-1,1]:
    g.box(dist*(t-.5)+b*dx*.25,0,z+h,dx*.253,d+.07,.99,m)
 place(g,(x+u)/2,(y+v)/2,0,a,cat=cat)
def fence(x,y,u,v):
 d=hypot(u-x,v-y);g=G('Kované mříže %s %s–%s %s'%(x,y,u,v),500)
 g.block(0,0,d,.29)
 g.box(0,0,-1,d,.46,1.49,base)
 for h in [.66,1.93]:g.box(0,0,h,d,.113,.089,dark)
 for j in np.linspace(-d/2,d/2,int(d/.31)):
  g.box(j,0,.49,.055,.067,1.75,br)
  g.turn(j,0,[(2.13,.067),(2.38,.001)],dark,4)
 place(g,(x+u)/2,(y+v)/2,H(x,y),atan2(v-y,u-x),cat='Zdi')
def gate(name,x,y,w,a=0,z=None,r=4.23,h=14):
 g=G(name)
 arch(g,0,0,-.55,w,10.48,5,stone,red)
 g.box(0,0,9.78,w,5,h-9.78,stone)
 for i in [-1,1]:
  tower(g,i*(w*.5+r*.56),0,0,r,h+3,pale,2,krytina[4])
  for j in [-1,1]:
   g.box(i*w*.416,j*3.79,-.56,.36,2.88,5.67,ced)
   for k in range(4):g.box(i*w*.416,j*3.79,k*1.41,.4,2.89,.17,dark)
 for xx in np.linspace(-w*.4,w*.4,5):g.box(xx,0,h,w*.121,5.16,.96,pale)
 place(g,x,y,z,a,cat='Brány')
def walls(points,h,d,m=stone):
 for p,q in zip(points,points[1:]):wall(*p,*q,h,d,m)
def bastion(name,x,y,r,h,kind=2):
 g=G(name);tower(g,0,0,0,r,h,stone,kind,krytina[4]);place(g,x,y,cat='Opevnění')
def fortress():
 # klasické obvodové hradby obou měst, otevřený přístup z nábřeží
 walls([(695,300),(686,434),(685,573),(685,590)],7.4,3.8)
 gate('Pouštní brána',685,606,15,WEST)
 walls([(685,622),(685,680),(731,707),(731,750),(721,802),(829,831),(983,835)],7.4,3.8)
 gate('Konventní brána',1000,835,16)
 walls([(1016,835),(1094,835),(1196,815),(1264,763)],7.4,3.8)
 for x,y in [(695,300),(686,434),(685,680),(721,802),(829,831),(1094,835),(1196,815),(1264,763)]:bastion('Bašta '+str((x,y)),x,y,4.81,10.6,0)
 walls([(1372,356),(1489,290),(1624,258),(1691,269)],5.4,3)
 gate('Bílá brána',1706,272,14,.18,h=11)
 walls([(1720,275),(1794,289),(1878,428),(1913,598),(1892,705)],5.4,3)
 gate('Jižní brána',1881,722,16,-1.03,h=11)
 walls([(1870,738),(1796,881),(1695,834)],5.4,3)
 for x,y in [(1489,290),(1794,289),(1878,428),(1913,598),(1796,881)]:bastion('Staré město • '+str(x),x,y,4.6,10,0)
 mark(2,1591,919,'Nový pás s branou na severu. Výšky jsou odhad.', 'vnější nádvoří')
 walls([(1575,841),(1524,841),(1516,978),(1475,986)],11,6.83)
 walls([(1475,1151),(1626,1151),(1684,1136),(1737,1018),(1670,841),(1612,841)],11,6.83)
 gate('Citadela • severní brána',1593,841,20,0,50,7.36,18)
 for j,(x,y) in enumerate([(1524,841),(1670,841),(1737,1018),(1684,1136),(1475,1151),(1475,986)]):bastion('Citadela • hláska '+str(j),x,y,10.9,19.5)
 estate('Zbrojnice a stáje',1683,942,111,25,11,1.18,stone,red,3)
 estate('Kasárna posádky',1545,920,93,15,12,EAST,stone,red,3)
 # stará pevnost a vnitřní dvojitá hradba
 mark(1,1611,1052,'Kulatá věž v původním ohrazení.','nádvoří')
 for j,r in enumerate([49,38]):
  h=14+j*3
  walls([(1593,1052-r),(1611-r,1052-r),(1611-r,1052+r),(1611+r,1052+r),(1611+r,1052-r),(1629,1052-r)],h,4.4,pale)
  gate('Vnitřní brána '+str(j),1611,1052-r,17,0,50,4.8,h+1)
 for i in [-1,1]:
  for j in [-1,1]:
   bastion('Starý donjon '+str((i,j)),1611+i*48,1052+j*48,8.14,25,2)
 g=G('Hlavní věž citadely')
 tower(g,0,0,0,24,39,stone,0)
 g.block(0,0,43,43);palace(g,0,0,39.6,22,22,8,pale,red,False,True,10)
 pennon(g,0,0,57,platno[0],8)
 place(g,1611,1052,50,cat='Citadela')
 mark(3,1507,1097,'Dvě křídla paláce a loubí otevřená nad Duren.','západní loubí')
 estate('Palác • říční křídlo',1514,1064,134,32,20,WEST,cream,red,3)
 estate('Palác • jižní křídlo',1567,1128,134,28,21,pi,cream,navy,3)
 for i,x,y in [(0,1512,1004),(1,1601,1129)]:bastion('Střecha paláce '+str(i),x,y,11.31,30)
 riverside()
 paint(1597,924,79,156,dlazba)
 for j in range(8):
  person(1564+j*4,869,0); person(1644,939+j*6,pi/2)
  place(wagon,1651,886+j*9,50,.17,cat='Vozy')
 for x in (1578,1608):
  for y in range(712,909,24):light(x,y)
 # Konvent
 estate(22,1097,1344,183,55,21,pi,stary[1],red,4,'Po odchodu řádu bez stálé posádky.')
 estate(21,1175,1228,76,21,11,0,stary[2],navy,3)
 hall(19,1063,1210,24,30,11,0,'justice',pale,red)
 hall(20,1160,1275,29,30,12,WEST,'justice',cream,navy)
 hall('Pod Zelanem',1057,1282,23,19,7,EAST,'inn',stary[1],red)
 paint(1118,1263,170,99,dlazba)
 gate('Průchod na Rytířské náměstí',1110,1182,14,0,H(1110,1182),4,11)
 for a,b in [(1037,1094),(1127,1227)]:wall(a,1182,b,1182,5,3)
 wall(1037,1182,1037,1310,5,3)
 wall(1227,1182,1227,1300,5,3)
 g=G('Studna řádu');fountain(g,0,0,0,3.41);place(g,1110,1260,24)
 konvent()
 garden(946,1265,118,52,54)
 garden(919,1214,149,47,37)
def oldtown():
 estate(4,1458,644,74,45,17,WEST,cream,navy,1)
 estate(5,1522,505,88,31,16,0,cream,red,2)
 hall(6,1659,541,23,21,9,.29,'inn',pale,navy)
 hall(7,1841,692,30,22,7,.51,'inn',omitka[2],red)
 estate('Stará kasárna',1501,394,58,28,11,.05,pale,red,3)
 paint(1598,560,125,52,desky,.18)
 estate(9,1091,311,42,68,16,0,pale,blue,1)
 estate(10,1001,287,49,46,16,0,cream,navy,2)
 estate('Kartografický archiv',1005,354,62,18,11,pi,pale,red)
 estate(11,1002,506,135,32,17,WEST,iv,gd,1)
 estate('Almendorský konzulát',1008,411,51,30,13,0,cream,jade,2)
 estate(12,1156,554,129,29,13,0,pale,navy,1)
 g=start(8,1159,322,50,50,0,'Prstence mosazného přístroje jsou návrh modelu.')
 tower(g,0,0,0,23,21,cream,0,navy)
 copula(g,0,0,21,17,krytina[3],False)
 for j in range(3):
  def pt(i):return (10*cos(i*pi/20),10*sin(i*pi/20)*cos(j*.85),50+10*sin(i*pi/20)*sin(j*.85))
  for i in range(40):g.rod(pt(i),pt(i+1),.29,gd)
 g.orb(0,0,50,2.52,2.52,2.52,gd,16)
 place(g,1159,322,cat='Přístav')
 hall(13,836,415,22,27,9,0,'temple',iv,blue,'Nečitelné či chybějící číslo. Poloha podle slovního popisu u doků.')
 hall(16,1055,893,42,45,11,NORTH,'bath',iv,jade,'Bílé omítky podle Stínové dýky s. 9.',extra=decor)
 garden(1112,888,53,64,61)
 hall(17,1198,865,30,19,7,EAST,'fish',cream,navy,'Terasa otočená k Citadele.')
 paint(1226,864,23,32,desky)
 g=G('Rybářka • vyhlídka')
 for j in [-1,1]:
  for i in [0,1,2]:table(g,i*5,7*j,0)
  g.cyl(4,7*j,.01,.067,3.2,ced)
  g.turn(4,7*j,[(2.67,3),(3.25,.25)],platno[3],12)
 place(g,1220,865,6)
 hall(18,1170,970,31,21,9,WEST,'game',omitka[3],navy)
 hall(34,606,505,24,21,7,EAST,'inn',stary[0],blue,'Možná hospoda U Dřevěného mostu, legenda uvádí jen Hospoda.')
 hall(35,496,477,26,19,7,SOUTH,'inn',stary[3],navy)
 estate(36,574,696,32,69,11,EAST,stary[1],red,2)
 estate('Strážnice',619,683,24,28,9,SOUTH,stone,red,0)
 g=G('Pranýř');g.box(0,0,-.2,5.1,3.3,.52,ced,hit=True)
 for j in [-1,1]:g.box(j*1.21,0,.32,.19,.26,2,oak)
 g.box(0,0,1.53,3.23,.29,.43,wood)
 for i in [-1,0,1]:g.rod((i*.74,-.17,1.72),(i*.74,.17,1.72),.16 if i==0 else .094,dark,12)
 place(g,624,733,6)
 estate('Chudobinec',481,735,41,20,7,EAST,stary[3],red)
def rest():
 x=354;y=844;a=-.39;paint(x,y,171,78,travnik,a)
 g=G('Krchov • kameny')
 for i in range(-10,11):
  for j in [-3,-2,-1,1,2,3]:
   if i>5 and j<0:continue
   u=i*7.37;v=j*9;g.box(u,v,-.15,1.18,2.35,.49,pick(stary))
   g.box(u,v-.95,.28,.84,.27,U(.6,1.42),pale)
   if i%2==0:g.box(u,v-.95,1.14,1.32,.27,.15,pale)
 place(g,x,y,6,a,cat='Hřbitov')
 for j in [-1,1]:
  for i in range(-7,8):
   xx,yy=rot(i*10,j*35,a);tree(x+xx,y+yy,1,.71)
 hall('Kaple Mauril',398,805,21,16,7,a,'temple',stary[1],pat)
univ();center();fortress();oldtown();rest()

