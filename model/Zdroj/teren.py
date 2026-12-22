# Ručně odečtené linie, extrapolace vně kresby.
west=[(-800,755),(-85,800),(27,716),(100,625),(167,586),(290,540),(490,446),(599,392),(680,337),(728,289),(782,260),(876,238),(976,226),(1065,230),(1140,255),(1192,276),(1211,303),(1231,388),(1254,512),(1268,620),(1279,771),(1246,935),(1248,1030),(1280,1146),(1302,1245),(1322,1364),(1317,1460),(1322,1570),(1365,1760),(1310,2050),(1440,2700)]
east=[(1630,2700),(1460,2050),(1511,1770),(1456,1466),(1450,1370),(1418,1222),(1363,1063),(1356,971),(1406,784),(1401,684),(1390,593),(1368,452),(1354,379),(1362,307),(1392,242),(1446,149),(1521,13),(1636,-137),(1735,-540),(2190,-1050)]
north=[(787,-1050),(1043,-540),(1136,-205),(1169,42),(1110,81),(1050,105),(930,134),(805,140),(684,156),(547,132),(431,129),(340,148),(262,178),(177,265),(112,422),(56,535),(-99,701),(-800,655)]
islet=[(222,433),(237,393),(291,299),(325,272),(391,251),(471,245),(545,252),(531,277),(459,329),(299,404),(252,437)]
lake=[(45,1465),(122,1346),(174,1306),(235,1293),(338,1288),(390,1296),(465,1326),(586,1340),(658,1375),(806,1524),(895,1561),(986,1645),(855,1911),(490,2131),(89,1910),(-48,1621)]
lab=[(394,1488),(442,1448),(518,1450),(543,1496),(526,1544),(436,1559),(398,1538)]
rivers=[west+east+north,islet,lake,lab]
startx,starty=-424,-520;step=4;nx,ny=761,661
landinfo=[startx,starty,step,nx,ny]
Y,X=np.mgrid[starty:starty+ny*step:step,startx:startx+nx*step:step].astype('f')
def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def patch(x,y,w,d,f=20):return smooth((w+f-np.abs(X-x))/f)*smooth((d+f-np.abs(Y-y))/f)
def force(x,y,w,d,h,f):
 global A
 k=patch(x,y,w,d,f);A=A*(1-k)+h*k
def dist(poly):
 mask=np.zeros(X.shape,'u1'); cv2.fillPoly(mask,[np.rint((np.array(poly)-[startx,starty])/step).astype('i')],1)
 return step*(cv2.distanceTransform(mask,2,5)-cv2.distanceTransform(1-mask,2,5))
ds=np.maximum(np.minimum(dist(rivers[0]),-dist(islet)),np.minimum(dist(lake),-dist(lab)))
A=6.+(5+3*np.cos(.024*X+.005*Y)+1.2*np.sin(.07*X))*smooth(np.maximum.reduce([(100-X)/275,(X-1850)/296,(Y-1540)/230,(-60-Y)/330]))
force(1100,357,116,100,16,136);force(1106,524,100,55,10,75)
force(1050,1319,155,95,24,189)
force(747,1220,66,34,8,90)
force(562,1065,113,176,6,46)
force(1550,657,126,60,8,103)
force(956,-50,64,92,16,90)
force(460,1497,76,59,17,14)
# Dlouhý severní nástup na skalní ostroh. Příkop na třech ostatních stranách.
cit=[(1510,831),(1674,831),(1748,1017),(1696,1150),(1629,1171),(1466,1166),(1466,968),(1506,967)]
dc=dist(cit)
A+=44*smooth((dc+15+1.6*np.sin(X*.17)+1.4*np.sin(Y*.24))/15)*smooth((Y-690)/138)
k=patch(1593,810,46,74,46)
A=A*(1-k)+k*(8+42*smooth((Y-692)/151))
force(1590,940,83,98,50,13)
force(1570,1056,97,103,50,10)
force(1698,1010,22,32,49,12)
force(1062,889,44,28,6,39);force(1199,866,24,20,6,27)
force(1132,1228,64,80,24,66)
force(1138,1498,112,43,6,60)
force(931,1373,79,94,24,61)
force(1102,1332,102,49,24,62)
force(1144,1254,84,66,24,62)
force(935,1268,73,30,24,33)
A=A*smooth((-ds+4)/34)+2.35*(1-smooth((-ds+4)/34))
A=A*smooth((1.7-ds)/6)-3.4*smooth((ds+1)/6)
# Kamenem opevněné hrany nábřeží, vodorovné předmostí
for x,y,w,d,h in [(847,312,77,34,3),(819,381,67,13,4.1),(1248,613,21,24,6),(1406,613,19,24,6),(726,314,16,26,4),(700,132,17,27,4),(1280,1494,17,60,3)]:
 force(x,y,w,d,h,12)
for k in [(381,137,6,6,4,9),(396,260,5,5,4,7),(509,1319,8,7,2.45,12),(777,126,6,6,3,14),(900,120,6,6,3,14),(818,280,60,8,3,9),(1313,1503,8,7,3,12),(873,549,75,52,6,29),(793,1160,14,13,8,14),(1659,541,17,18,7,13),(836,414,16,19,6,7),(496,477,16,12,6,9),(750,1211,32,32,8,16)]:force(*k)
# Zapuštění konců dřevěných mol, jejich povrch navazuje na nábřeží.
for xx,yy,rr,dd,hh in [(871,271,5,21,3),(783,280,4,24,3),(810,279,3.8,24,3)]:
 weight=patch(xx,yy,rr,dd,7)
 A=A-weight*np.maximum(A-hh+.17,0)
# Pozvolný výstup na ostrov z druhého mola.
k=patch(460,1462,8,18,8);target=2.45+14.55*smooth((Y-1452)/28)
A=A*(1-k)+target*k
force(460,1447,6,6,2.45,5)
A=np.round(A,2)
Path('tmp/vysky.bin').write_bytes(np.rint(A*100).astype('<i2').tobytes())
def H(x,y):
 u=(x-startx)/step;v=(y-starty)/step
 i=floor(u);j=floor(v);u-=i;v-=j
 if not 0<=i<nx-1 or not 0<=j<ny-1:return 1.
 z,b=A[j,i:i+2];c,d=A[j+1,i:i+2]
 return float(z+u*(b-z)+v*(c-z) if u+v<=1 else d+(1-u)*(c-d)+(1-v)*(b-d))
for y0 in range(0,ny-1,70):
 for x0 in range(0,nx-1,76):
  v0=np.s_[y0:y0+71,x0:x0+77]
  m='Břehy %02d %02d'%(x0,y0)
  V=np.stack([X[v0],A[v0],Y[v0]],axis=-1).reshape(-1,3)
  L=np.arange(len(V),dtype='i').reshape(X[v0].shape);i=L[:-1,:-1].ravel();j=i+L.shape[1]
  F=np.vstack((np.stack((i,j,i+1),1),np.stack((i+1,j,j+1),1)))
  colors=np.tile(np.array(C[prach],'u1'),(len(V),1))
  # Jediný identifikátor materiálu v trojúhelníku brání smíchání kódů.
  green=(V[:,2]<110+42*np.sin(.018*V[:,0])+35*np.sin(.053*V[:,0]))&(V[:,0]<1100)&(V[:,1]>1.6)
  colors[green,:3]=np.array([146,151,78])
  colors[V[:,1]>29,:3]=np.array([171,121,79])
  colors[V[:,1]<1.4,:3]=np.array([153,117,77])
  objs[m]=[5800,[[write(V),write(colors),write(F),len(V),F.size],None,None],[]]
  place(m,0,0,0,cat='Reliéf')
# Základ vzdálené krajiny
g=G('Okraj náhorní plošiny',7300)
for i in range(184):
 a=U(-pi,pi);d=U(1740,3150);x=1000+d*cos(a);y=730+d*sin(a)
 if y<-300 and 754<x<1940:continue
 r=U(224,630);h=U(45,300)
 pick([piskovec,base,rust,och]);N(6,10)
# Vzdálená krajina s hřbety a údolími, ústí zálivu zůstává volné.
def horizon():
 v=[];f=[];n=321
 for j in range(181):
  for i in range(n):
   x=1000+(i-160)*44;y=750+(j-90)*66;d=hypot(x-1000,y-750)
   z=(.55+.18*sin(y*.006+x*.004)+.12*sin(y*.011-x*.002)+.11*sin(x*.023+y*.02)+.08*sin(x*.052+y*.054)+.07*sin(.063*y-.039*x))
   ch=abs(x-1360-130*sin(y*.005))
   h=min(1,max(0,(d-1560)/1220))*min(1,max(0,(ch-154 if y>1600 else ch-676 if y<0 else 800)/340))
   t=-4.3+h*(10+260*max(z,0)**2.3+102*max(0,sin(.003*x+.005*y)))
   if y>740 and x<0 and y<900:t-=105
   v.append((x,y,t))
   if i and j:
    k=i+j*n;f.append((k-n-1,k-n,k,k-1))
 g.shape(v,f,piskovec)
horizon()
for x,y,w,d in [(-2000,1200,3160,6300),(4110,1100,2990,6200),(0,2810,2730,1380),(2540,2850,1750,1520),(-160,-1020,2040,1020)]:
 g.box(x,y,-4,w,d,5.2,prach)
place(g,0,0,0,cat='Reliéf')
def pave():
 groups=defaultdict(list)
 # Kopírování trojúhelníků výškové sítě a ořez po skutečné hranici dlažby
 import shapely as sh
 from shapely.ops import unary_union
 for w,pts,m in ways:groups[m].append(LineString(pts).buffer(w*.5,cap_style=2,join_style=2))
 for x,y,w,d,a,m in parks:groups[m].append(hull(x,y,w,d,a))
 for idx,(m,polys) in enumerate(groups.items()):
  shape=unary_union(polys);sh.prepare(shape)
  O=G('Povrch • '+m)
  aa=np.where(sh.intersects_xy(shape.buffer(6),X[:-1,:-1]+2,Y[:-1,:-1]+2))
  for j,i in zip(*aa):
   x=float(X[j,i]);y=float(Y[j,i]);z=.036+.013*idx
   q=[(x,y),(x+step,y),(x+step,y+step),(x,y+step)]
   if shape.contains(rect(x,y,x+step,y+step)):
    vs=[(u,v,H(u,v)+z) for u,v in q];O.shape(vs,[(0,3,1),(1,3,2)],m)
   else:
    for pts in [[q[0],q[3],q[1]],[q[1],q[3],q[2]]]:
     for part in sh.get_parts(Polygon(pts).intersection(shape)):
      if part.area>.001:O.face([(u,v,H(u,v)+z) for u,v in list(part.exterior.coords)[:-1]],m)
  place(O,0,0,0,cat='Cesty')

