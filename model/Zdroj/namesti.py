# Měřické body jsou nezávislé na středech modelů. Č. 13 v kresbě nerozlišeno.
src=[None,(1612,1052),(1595,919),(1506,1101),(1455,638),(1521,505),(1660,544),(1841,692),(1159,322),(1094,314),(995,282),(998,513),(1155,553),None,(1034,789),(1057,819),(1049,880),(1201,866),(1170,970),(1063,1204),(1159,1279),(1195,1232),(1097,1344),(930,1374),(1273,1445),(750,1211),(721,645),(900,652),(925,566),(928,522),(864,559),(778,549),(712,582),(953,815),(606,505),(496,477),(589,688),(534,939),(598,953),(654,934),(653,858),(697,858),(541,1173),(599,1173),(635,1076),(570,1237),(493,1172),(465,1045)]
names=['','Citadela','Nová citadela','Palác u skály','Markraběcí palác','Královský soud','Mučanská vinárna','Stará Formanka','Observatoř','Královská mořeplavecká','Admiralita','Místodržitelský palác','Námořní akademie','Kaple Poutníka','Hanzovní dům','U Sekery','Městské lázně','Rybářka','U Kočiček','Chrám Soudce','Chrám Rytíře','Řádová škola','Depozitura','Konvent','Říční přístav','Amfiteátr','Nová radnice','Cechovní krámky','Kir','Celní úřad','Gilda','Stará tržnice','Prokuristova vila','Chrám Kováře','Hospoda','U Škeble','Šatlava a strážnice','Chrámová škola','Klášter Panny','Apatyka','Chrám Panny','Špitál','Kapitula','Univerzitní knihovna','Chrám Učence','Koleje','U Grimoáru','Čajovna']
def mark(i,x,y,desc='',access='exteriér'):
 assert i not in detail
 detail[i]=dict(name=names[i],read=src[i],built=[x,y],offset=round(s*dist2(src[i],(x,y)),2) if src[i] else None,desc=desc,access=access)
def dist2(a,b):return hypot(a[0]-b[0],a[1]-b[1])
def tag(i):return ('%02d • '%i+names[i]) if isinstance(i,int) else i
def start(i,x,y,w,d,a=0,desc='',access='exteriér'):
 if isinstance(i,int):mark(i,x,y,desc,access)
 foot.append([x,y,w,d,a,tag(i)])
 return G(tag(i))
def estate(i,x,y,w,d,h,a=0,m=cream,tr=blue,kind=0,desc=''):
 g=start(i,x,y,w,d,a,desc)
 z=H(x,y);palace(g,0,0,0,w,d,h,m,tr,True,True,3.8 if kind==3 else 0)
 if kind in [1,2,4]:
  for k in [-1,1]:tower(g,k*w*.45,d*.44,0,min(w,d)*.136,h+5,m,1 if kind==1 else 0,tr)
 if kind==1:copula(g,0,0,h+.3,min(w,d)*.38,tr)
 if kind==4:tower(g,0,d*.42,0,5,h+14,stone,2,krytina[4])
 if kind:pennon(g,-w*.31,-d*.37,h+.32,platno[0],5.3)
 place(g,x,y,z,a,cat='Paláce a instituce')
def inner(g,w,d,h,kind,m,tr,back=False):
 # síň s otevřeným portálem a světlíky
 g.box(0,0,-1.62,w,d,1.77,desky)
 g.box(0,0,.151,w*.88,d*.88,.013,white)
 for i in [-1,1]:
  g.box(i*(w/2-.63),0,-2.5,1.26,d,h+2.5,m,hit=True)
  g.box(i*(w/2-1.28),0,.15,.13,d,1.06,tr)
  g.box(i*(w/2-1.32),0,1.22,.19,d,.11,gd)
  for yy in np.linspace(-d/2+3,d/2-3,max(3,round(d/5))):
   t=g.sub(i*(w/2-1.25),yy,0,i*pi/2)
   window(g,0,0,h*.36,2.1,h*.49,cream,False,True)
   g.box(0,.224,h*.39,1.82,.05,h*.341,alabastr)
   for j in [-1,0,1]:g.box(j*.49,.27,h*.39,.062,.1,h*.344,br)
   g.t=t
  t=g.sub(0,i*(d*.5-.53),0,0 if i==1 else pi)
  if i>0 or back:
   span=min(w*.64,6.6);ah=min(h-.28,6.91)
   for j in [-1,1]:
    g.box(j*(w+span)*.25,0,-2.5,(w-span)*.5,1.07,h+2.5,m,hit=True)
    pillar(g,j*span*.44,.65,-.18,ah*.59,.37)
    g.box(j*(span*.5+.17),.61,0,.51,.23,ah+.23,tr)
   arch(g,0,0,0,span,ah,1.09,m,tr)
   g.box(0,0,ah,span,1.07,h-ah,m)
   for j in [1,-1]:g.box(0,j*.593,ah+.05,span+1.04,.23,.27,tr)
  elif kind=='books':
   g.box(-4.65,0,-2,35.7,1.05,h+2,m,hit=True)
   g.box(20.64,0,-2,3.72,1.05,h+2,m,hit=True)
   g.box(15.96,0,-2,5.63,1.05,6.31,m)
   g.box(15.96,0,9.34,5.63,1.05,1.66,m)
  else:g.box(0,0,-2,w,1.05,h+2,m,hit=True)
  g.t=t
 finery(g,w,d,h,kind,m,tr)
 if kind in ['temple','bath','scholar','justice','forge']:
  r=min(w,d)*.425;cy=-d*.06
  # Klenba otevřená do lodi, věnec prosvětlený okny.
  for i in range(48):
   def rp(j,q):
    a=j*tau/48
    return (cos(a)*r*.80,sin(a)*r*.80+cy,h-.15) if q else (cos(a)/max(abs(cos(a)),abs(sin(a)))*w*.51, sin(a)/max(abs(cos(a)),abs(sin(a)))*d*.51,h-.15)
   g.face([rp(i,0),rp(i+1,0),rp(i+1,1),rp(i,1)],cream)
   if i%2==0:g.cyl(.851*r*cos(i*tau/48),cy+.851*r*sin(i*tau/48),h-.23,.347,r*.35,cream,8)
  for i in [-1,1]:
   g.box(i*w*.495,0,h-.16,.9,d+.85,.84,tr)
   g.box(0,i*d*.495,h-.16,w+.85,.89,.84,tr)
  ring(g,0,cy,h-.21,r*.99,r*.204,.5,gd,48)
  ring(g,0,cy,h+r*.27,r*.986,r*.19,.15*r,cream,48)
  copula(g,0,cy,h+.413*r,r,tr,kind!='bath',False)
  for i in [-1,1]:
   arcade(g,i*w*.327,0,0,d-2.14,h-.36,-i*WEST,max(3,round(d/6)),white,tr)
  if kind=='bath':
   for j in [-1,1]:
    g.box(0,j*d*.204,.17,w*.455,d*.279,.32,tr,hit=True)
    g.box(0,j*d*.204,.49,w*.427,d*.259,.056,water)
    for i in [-1,1]:pot(g,w*.21*i,j*d*.204,.54,.42,cu)
  else:
   g.box(0,-d*.31,.18,w*.32,3.4,.51,white,hit=True)
   g.box(0,-d*.31,.67,2.17,1.55,1.2,tr)
   p=G(g.name+' • plastika');human(p,0,0,0,1,white if kind!='scholar' else 'krytina4')
   if g.name.startswith('40') or kind=='scholar':
    p=G(g.name+' • prostor')
    if kind=='scholar':plastika(g,0,-d*.31,1.88,5.51,-1,'sedyMramor')
   # zvětšení vůči ose sochy
   for v,_,_ in p.buf:
    v[:]=[(x*2.52,y*2.52-d*.31,1.88+z*2.52) for x,y,z in v]
   for j in range(3):
    v,f,c=g.buf[j];v1,f1,c1=p.buf[j];k=len(v)
    f.extend((a+k,b+k,u+k) for a,b,u in f1);v.extend(v1);c.extend(c1)
   if g.name.startswith('40'):g.box(0,-d*.31,1.87,2.52,1.83,.143,white)
   if kind=='forge':
    g.box(0,-d*.31+1.3,1.1,3.4,.42,.71,dark);g.cyl(0,-d*.31+1.3,.62,.44,1.38,br)
   for j in np.linspace(-d*.14,d*.31,5):
    for i in [-1,1]:g.box(i*w*.194,j,.18,w*.168,.54,.54,ced,hit=True)
   g.box(0,.05,.18,2.31,d*.45,.023,red)
 else:
  g.box(0,0,h-.13,w+.39,d+.39,.51,ced if kind in ['inn','fish','game','garden'] else tr)
  g.box(0,0,h+.37,w+.7,d+.7,.3,cream)
 if kind in ['inn','tea','game','garden','fish']:
  g.l=1
  for i in [-1,1]:
   for j in np.linspace(-d*.16,d*.265,max(2,round(d/6))):
    table(g,i*w*.273,j,.18,kind=='tea')
    if kind=='game':
     for _ in range(11):g.cyl(i*w*.273+U(-.4,.4),j+U(-.51,.49),1.098,.041,.045,pick([gd,black]),7)
   for j in range(3):keg(g,i*(w*.5-2.17),-d*.5+2.4+j*1.03,.185)
  g.box(0,-d*.308,.17,w*.56,1.03,1.1,ced,hit=True)
  g.box(0,-d*.308,1.26,w*.58,1.16,.13,wood)
  for i in range(10):pot(g,U(-w*.24,w*.24),-d*.308+U(-.29,.29),1.39,U(.13,.33),pick([cream,blue,cu]))
  human(g,-1,-d*.308-1.38,.19,1);human(g,1.74,-d*.308+1.09,.18,0)
  for i in range(6):g.box(-w*.45+i*w*.18,0,h-.26,.19,d,.27,ced)
  g.l=0
  roof(g,0,0,h+.69,w,d,2.46,krytina[1]) if kind!='tea' else None
 elif kind in ['books','pharmacy','museum','bank','archive','customs']:
  g.l=1
  for i in [-1,1]:
   for j in (range(2,6) if kind=="books" else range(max(1,round(w/5)-1))):
    shelf(g,4.18*(j-(max(1,round(w/5)-2))*.5),-d*.5+.91,.18 if i<0 else 3.78,jars=kind=='pharmacy')
   for j in [-1,1]:table(g,w*.23*i,j*2.54,.18)
  g.l=0
  if kind=='bank':
   for i in [-1,1]:
    g.box(i*w*.237,-d*.25,.19,w*.29,1.2,1.13,ced,hit=True)
    for j in range(66):g.cyl(i*w*.237+U(-2,2),-d*.25+U(-.46,.46),1.33,.102,U(.041,.3),gd,7)
 elif kind not in ['temple','bath','scholar','justice','forge','through']:
  for i in [-1,1]:
   for j in range(4):g.box(i*w*.23,d*.34-j*d*.17,.19,w*.29,.56,.52,ced,hit=True)
 g.l=1
 for yy in np.linspace(-d*.27,d*.3,4):
  g.cyl(0,yy,h*.69,.03,h*.31,br,6)
  g.turn(0,yy,[(h*.69-.77,.11),(h*.69-.49,.32),(h*.69-.14,.28),(h*.69,.11)],svetlo,7)
 g.l=0
def hall(i,x,y,w,d,h,a=0,kind='inn',m=cream,tr=jade,desc='',back=False,extra=None):
 g=start(i,x,y,w,d,a,desc,'přístupné přízemí')
 inner(g,w,d,h,kind,m,tr,back)
 if extra:extra(g,w,d,h)
 z=H(x,y);place(g,x,y,z,a,cat='Otevřené budovy')
 surface(x,y,w,d,z+.18,a)
def decor(g,w,d,h):
 for i in [-1,1]:tower(g,i*(w*.5-.3),d*.5-1.4,0,2.9,h+9,cream,1,blue)
def uc(g,w,d,h):
 tower(g,-w*.46,d*.43,0,3.72,h+26,pale,1,navy)
 tower(g,0,-d*.42,h+2.6,3.1,5.6,pale,1,navy,False)
 for i in [-1,1]:
  arcade(g,i*(w/2+5.9),0,0,d+1,5.75,WEST if i==-1 else EAST)
  g.box(i*(w/2+2.91),0,5.98,7.66,d+.7,.48,cream)
  arcade(g,i*(w/2+3.1),d/2,0,6.23,5.75,n=1)
def panna(g,w,d,h):
 for i in [-1,1]:tower(g,i*w*.426,d*.37,0,4.39,h+11,iv,1,jade)
 for j in [-1,0,1]:
  copula(g,j*w*.31,-d*.404,h+.68,4.73,krytina[2])
  g.cyl(j*w*.271,-d*.387,.18,1.12,1.19,white)
  human(G('rezerva'),0,0,0,1)
  plastika(g,j*w*.271,-d*.387,1.37,4.27 if not j else 3.85,j+1)
  for t in range(24):
   a=t*tau/24
   g.orb(j*w*.271+1.91*cos(a),-d*.387+1.88,4.46+1.91*sin(a),.238,.09,.246,gd if t%2 else jade,7)
 for a in range(36):
  u=cos(tau*a/36)*10.89;v=sin(tau*a/36)*10.89
  for t in range(6):
   g.orb(u+.39*cos(t*pi/3),v+.39*sin(t*pi/3),.181,.242,.226,.018,red if a%2 else jade,6)
  g.orb(u,v,.185,.217,.217,.016,gd,7)
 for j in range(16):
  a=tau*j/16
  if abs(cos(a))>.29:pillar(g,w*.412*cos(a),d*.412*sin(a),.18,h-.27,.43,cream)
 for i in [-1,1]:
  for j in range(6):
   a=tau*j/6
   g.orb(i*6+.51*cos(a),d/2+.065,6+.51*sin(a),.266,.106,.236,gd)
def amp():
 x=750;y=1211;g=start(25,x,y,59,39,0,'Půlkruh ve svahu, otevřený k jihu.','jeviště')
 for k in range(21):
  for b in range(5):
   a=pi+b*pi/5+.021
   ring(g,0,0,-3,10.5+.964*k,1.027,3.4+k*.454,cream if k%3 else pale,12,a,a+pi/5-.042)
   for j in [0,1]:ring(g,0,0,-3,10.5+.964*k-.47*j,.49,3.41+k*.454-.21*j,stone,2,a-.044,a)
  g.block(0,-11-k*.96,21+k*.7,1)
 g.cyl(0,0,-.55,9.54,.84,desky,28)
 for i in [-1,1]:pillar(g,i*9.47,1,0,6.42,.61);pennon(g,i*9.47,1,6.42,platno[0])
 place(g,x,y,H(x,y),cat='Univerzita')
def univ():
 paint(564,1055,125,179,desky)
 paint(558,1058,44,44,dlazba,pi/4)
 g=G('Kašna • Univerzitní náměstí');fountain(g,0,0,0,5,True);place(g,558,1058,H(558,1058),cat='Univerzita')
 hall(44,650,1069,27,42,16,WEST,'scholar',iv,navy,'Hlavní vstup a boční ambity na západě.',extra=uc)
 garden(693,1068,34,68,31)
 g=G('Kašna v ambitu');fountain(g,0,0,0,2.42);place(g,693,1068,H(693,1068))
 estate('Klášter Učence',721,1071,14,92,14,WEST,pale,jade,0)
 for y in [1016,1121]:estate('Křídlo Učence '+str(y),671,y,82,17,11,0 if y<1069 else pi,iv,navy)
 hall(40,596,936,35,34,13,SOUTH,'temple',iv,jade,'Podrobný plánek a slovní popis mají přednost před číslem na celkové mapě.',extra=panna)
 for i in [-1,1]:
  for j in range(5):tree(596+i*22,925+j*11,0,U(.85,1.16))
 estate(37,528,938,25,32,9,0,pale,red,0,'Dvě budovy s uličkou mezi nimi.')
 estate('Škola • druhé křídlo',557,937,20,33,9,0,cream,jade)
 estate(38,536,865,32,59,16,WEST,iv,jade,0,'Západní část komplexu severně od Špitálské.')
 estate(41,680,850,63,22,10,SOUTH,iv,blue)
 garden(600,866,83,56,74)
 hall(39,669,890,23,16,8,EAST,'pharmacy',cream,red,'Přesun na roh zahrad podle podrobného plánu.')
 for i in [-1,1]:estate('Lazaret • '+str(i),598+i*19,853,21,9,6,0,iv,blue)
 g=G('Zeď Esteliných zahrad')
 for x1,x2,y in [(515,691,828),(515,655,898)]:
  g.box((x1+x2)/2,y,0,x2-x1,.61,3.21,stone,hit=True)
 g.box(692,854,0,.56,50,3.21,stone,hit=True)
 place(g,0,0,6,cat='Univerzita')
 # Kapitula C a knihovna O
 x=542;y=1176
 g=start(42,x,y,46,41,0,'Dvě patra, křídla k parčíku. Volba úředního dne.','aula a park')
 inner(g,46,19,12,'aula',pale,red,True)
 for i in [-1,1]:palace(g,17.4*i,19,0,11,23,12,pale,red,False)
 place(g,x,1165,6,cat='Univerzita');surface(x,1165,46,19,6.18)
 garden(542,1184,20,18,8)
 x=601;y=1178;g=start(43,x,y,46,43,0,'Průjezd do dvora z Knihovní.', 'dvůr, čítárna, schody a východní studovna')
 t=g.sub(0,-14,0,pi);inner(g,45,14,11,'books',iv,navy);g.t=t
 palace(g,0,15,0,45,12,11,iv,navy,False)

 t=g.sub(-17,1,0,WEST);inner(g,16,11,11,'through',iv,navy,True);g.t=t
 for i in [-1,1]:
  for j in [-1,1]:tower(g,i*20,j*19,0,3.16,15,iv,1,navy)
 place(g,x,y,6,cat='Univerzita');surface(x,y,45,43,6.18);study()
 mark(45,570,1250,'Počet je odhad. Osmnáct menších kolejí a větší Thalionova.', 'park a průjezd')
 hall('Thalionova kolej',570,1218,46,15,9,SOUTH,'through',pale,red,'',True)
 for j in range(3):
  for i in range(6):
   xx=525+17*i+U(-1,1);yy=1242+j*24+U(-2,2)
   dwelling(xx,yy,13.4,16.3,0 if j%2 else pi,'Kolej')
   tree(xx+7.82,yy-5,2,.77)
 paint(571,1254,113,96,travnik)
 for xx in (516,632):
  fence(xx,1207,xx,1306)
 for x1,x2 in [(516,548),(592,632)]:fence(x1,1207,x2,1207)
 garden(732,1249,170,86,125);garden(727,1169,141,19,28)
 amp()
 hall('U Tří kotlíků',793,1160,19,15,7,WEST,'inn',pale,red)
 g=G('Kotle • polévka, kuskus a tadžin')
 for j in [-1,0,1]:pot(g,0,j*1.44,0,.59,dark)
 place(g,777,1164,H(777,1164));paint(777,1160,23,24,dlazba)
 # čtyři branky
 for x,y,x1,y1 in [(280,963,496,963),(280,963,280,1031),(280,1036,280,1132),(280,1132,365,1132),(370,1132,496,1132),(496,963,496,1049),(496,1055,496,1116),(496,1122,496,1132)]:
  wall(x,y,x1,y1,3.21,.69,rust,False)
 hall(47,451,1037,28,21,6,0,'tea',iv,iv,'Dvůr za brankou s výhledem ke kašně.')
 g=G('Mátový dvůr')
 for i in [-1,1]:
  arcade(g,i*12,0,0,19,4.2,i*WEST,5,iv,None)
  for j in [-1,0,1]:table(g,9*i,j*5,0,True)
 fountain(g,0,0,0,2.3);place(g,451,1059,6,cat='Diaspora')
 for i in range(8):
  for j in range(6):
   if i in (3,6) or j in (2,4) or (i>4 and j<4):continue
   dwelling(295+i*26,980+j*27,18,19,pi if j%2 else 0,'Diaspora')
 for x in [316,368,418]:tree(x,1046,0)
 hall(46,484,1174,25,21,8,NORTH,'garden',stone,red,'Průjezd do zahrady, pergola a sudy.',True)
 g=G('Réva • pergola')
 for i in [-1,1]:
  for j in [-1,0,1]:
   g.box(i*8,j*6,0,.23,.23,3.51,ced,hit=True);table(g,i*4.8,5*j,0)
 for j in range(12):
  g.box(0,j*1.22-7.12,3.4,17.2,.18,.16,oak)
  for k in range(9):g.orb(k*2-8,j*1.22-7,3.56,1.48,U(.7,1.24),.32,pick(listi),5)
 for j in range(6):keg(g,-7.2+j*1.2,7.41,0)
 place(g,484,1196,6,cat='Univerzita')
def center():
 paint(857,655,231,124,desky)
 paint(776,536,94,105,dlazba)
 estate(26,720,646,62,37,15,EAST,pale,navy,4)
 estate('Nová kasárna',775,766,94,22,12,pi,stone,red,2)
 estate('Kasárenský dvůr',739,734,20,45,10,EAST,stone,red,0)
 g=G('Kašna • radniční');fountain(g,0,0,0,4.47,True);place(g,791,647,6)
 hall(30,860,554,60,37,14,0,'bank',pale,gd,'Banka s bohatou zlacenou výzdobou.',extra=decor)
 estate('Gilda • zadní křídlo',867,509,40,17,11,pi,cream,gd)
 hall(28,925,565,33,34,8,0,'inn',omitka[3],navy)
 hall(29,926,519,32,35,9,pi,'customs',pale,blue)
 estate(32,704,566,24,26,10,EAST,cream,jade,1)
 hall(33,950,801,29,39,12,EAST,'forge',stone,red)
 estate(14,1031,793,55,22,14,WEST,cream,red,2)
 hall(15,1064,814,21,19,6,pi,'inn',pale,jade)
 garden(1064,787,24,29,19)
 mark(31,778,548,'Obvod podle plánu, mezi řadami jsou průchody.','tržiště')
 for j in range(10):
  for i in [-1,1]:
   stall(775+i*31,494+9*j,-i*EAST)
   if j not in (4,5):stall(748+j*6,535+i*45,pi if i>0 else 0)
 for x in [771,781]:
  for y in range(508,573,8):stall(x,y,WEST if x<780 else EAST)
 mark(27,892,664,'Připojeno jižní a východní podloubí podle plánku.','podloubí')
 for j in range(4):
  for i in range(5):
   x=847+24*i;y=626+19*j
   g=G('Krámky %d•%d'%(i,j))
   g.box(0,0,-1,15,8,5.7,pick(omitka),hit=True)
   arcade(g,0,7,0,15,4.3,n=3,trim=pick([jade,navy,red]))
   g.box(0,1.64,4.6,15.56,13.44,.43,cream)
   for k in [-1,0,1]:window(g,k*4.74,4,0,2.22,3.36,ced,True)
   place(g,x,y,6,pi if j%2==0 else 0,cat='Krámky')
   foot.append([x,y,15,9,0,'Krámky'])
 for i in range(6):stall(821+i*17,710,NORTH)
 for i in range(10):stall(965,620+i*9,WEST)
 for x in [777,810,916,954]:
  for y in [603,696]:light(x,y)
 for i in range(44):
  x=U(753,824);y=U(601,688)
  if hypot(x-791,y-647)>5:person(x,y)
 for x in [820,885,942]:place(wagon,x,601,6,pi/2,cat='Vozy')

