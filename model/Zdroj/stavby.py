# Průčelí směřují v místních osách k +Y. Všechny podpěry a obruby jsou prostorové.
SOUTH=0;WEST=pi/2;NORTH=pi;EAST=-pi/2
def ring(g,x,y,z,r,w,h,m,n=24,a=0,b=tau):
 g.turn(x,y,[(z,r-w),(z,r),(z+h,r),(z+h,r-w),(z,r-w)],m,n,False,a,b)
def copula(g,x,y,z,r,m=jade,onion=True,drum=True):
 if drum:
  g.cyl(x,y,z,r*.91,r*.31,pale,24)
  g.cyl(x,y,z+r*.18,r*.96,r*.115,navy,24)
  g.cyl(x,y,z+r*.3,r,.13*r,cream,24);z+=.42*r
 prof=[(0,.92),(.12,1.02),(.31,1.05),(.48,1),(.67,.87),(.85,.65),(1.05,.34),(1.2,.15),(1.37,.028)] if onion else [(sin(i*pi/16),max(.01,cos(i*pi/16))) for i in range(9)]
 g.turn(x,y,[(z+h*r,k*r) for h,k in prof],m,32,drum)
 h=z+prof[-1][0]*r;g.turn(x,y,[(h-r*.09,r*.12),(h,r*.063),(h+r*.31,.018)],gd,10)
 l=g.l;g.l=max(1,l)
 g.orb(x,y,h+.12*r,.062*r,.062*r,.09*r,gd)
 for j in range(16):
  a=j*pi/8
  g.turn(x,y,[(z+k*r,v*r+.024*r) for k,v in prof],gd if j%2==0 else pat,1,False,a,a+.022)
 g.l=l
def pennon(g,x,y,z,m=red,h=4):
 g.cyl(x,y,z,.074,h,br,7);g.orb(x,y,z+h,.125,.125,.144,gd)
 for j in range(6):
  def pt(i,b):return (x+i*h*.11,y+.17*sin(i*1.6),z+h*(.97-.018*i-b*(.3-i*.019)))
  g.face([pt(j,0),pt(j+1,0),pt(j+1,1),pt(j,1)],m)
def roof(g,x,y,z,w,d,h,m):
 p=[(x+i*w*.514,y+j*d*.514,z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 r=max(.001,(w-d)/2);q=max(.001,(d-w)/2)
 p.extend([(x-r,y-q,z+h),(x+r,y-q,z+h)])
 g.shape(p,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(0,3,2,1)],m)
 g.box(x,y,z-.21,w*1.04,d*1.04,.26,oak)
def pillar(g,x,y,z,h,r,m=white,hit=True):
 g.turn(x,y,[(z,r*1.52),(z+.18*h,r*1.35),(z+.2*h,r),(z+.73*h,r*.82),(z+.78*h,r*1.25),(z+h,r*1.32)],m,10)
 if hit:g.block(x,y,2*r,2*r)
 l=g.l;g.l=max(l,1)
 for w,k in [(.15,1.48),(.225,1.12),(.72,1.06),(.79,1.44)]:
  g.cyl(x,y,z+h*w,k*r,.032*h,gd if w<.17 or w>.78 else blue,10)
 g.box(x,y,z+h*.88,r*3.1,r*3.1,.111*h,cream);g.l=l
def arch(g,x,y,z,w,h,d,m,trim=blue,hit=True,n=16):
 # profil maurského oblouku a pás zdobených klenáků
 r=w*.442;b=z+h*.57;u=h*.36
 pts=[(x-r*.88,z-.09),(x-r*.88,b-.38*u)]+[(x-r*cos(i*pi/n),b+u*(sin(i*pi/n)**1.37)) for i in range(n+1)]+[(x+.88*r,b-.38*u),(x+.88*r,z-.09)]
 for i,((x0,h0),(x1,h1)) in enumerate(zip(pts,pts[1:])):
  side=-1 if i<(n+3)/2 else 1
  X=x+w*side*.5
  def v(t,zz,vv):return (t,y+vv*d*.5,zz)
  hi=z+h
  if i<2 or i>n+1:
   u0,u1=X,X;v0,v1=h0,h1
  else:u0,u1=x0,x1;v0=v1=hi
  f=[v(x0,h0,-1),v(x1,h1,-1),v(u1,v1,-1),v(u0,v0,-1)]
  g.shape(f+[(a,Y+d,c) for a,Y,c in f],[(0,1,2,3),(7,6,5,4),(0,4,5,1)],m)
  if trim:
   l=g.l;g.l=max(1,l)
   def trimpt(t,j,w):return (t+(t-x)*w,y+d*.5+.035,j+max(0,j-b)*w)
   g.face([trimpt(x0,h0,0),trimpt(x1,h1,0),trimpt(x1,h1,.091),trimpt(x0,h0,.091)],trim if i%2 else cream)
   g.l=l
 for t in [-1,1]:
  g.box(x+t*w*.471,y,b-.005,w*.058,d,hi-b+.005,m)
  if hit:g.block(x+t*w*.45,y,.1*w,d)
def arcade(g,x,y,z,w,h,a=0,n=None,m=cream,trim=blue,depth=1.05):
 t=g.sub(x,y,z,a);n=n or max(1,round(w/4.7));l=w/n
 for i in range(n):arch(g,(i+.5)*l-w*.5,0,0,l,h,depth,m,trim,n=10)
 for i in range(n+1):pillar(g,i*l-w*.5,0,-.17,h*.522+.17,l*.067,white)
 g.box(0,0,h-.05,w+.27,depth+.26,.23,trim or cream)
 g.box(0,0,h+.17,w+.5,depth+.45,.15,m)
 g.t=t
def window(g,x,y,z,w,h,m,door=False,fancy=True):
 # Mříž, barevné ostění, předsazený parapet, hluboká stíněná nika
 q=dark if door else sklo
 g.box(x,y+.045,z,w*1.19,.17,h*.88,m)
 g.box(x,y+.14,z+.045,w,.13,h*.76,q)
 g.face([(x-w*.59,y+.135,z+h*.866),(x+w*.59,y+.135,z+h*.866),(x,y+.135,z+h*1.08)],m)
 g.face([(x-w*.5,y+.212,z+h*.79),(x+w*.5,y+.212,z+h*.79),(x,y+.212,z+h*.99)],q)
 g.box(x,y+.15,z-.06,w*1.31,.45,.12,cream)
 if fancy:
  g.box(x,y+.24,z+.72*h,w+.09,.08,.105,ced)
  g.box(x,y+.24,z,w*.046,.06,h*.976,wood)
  if door:
   for j in (-1,1):
    g.box(x+.242*w*j,y+.23,z+.063,w*.42,.068,h*.69,ced)
    g.box(x+.242*w*j,y+.265,z+h*.23,w*.32,.055,h*.405,oak)
    g.orb(x+.12*w*j,y+.33,z+h*.38,.084,.061,.084,gd,6)
  else:
   for i in (-1,1):g.box(x+i*w*.255,y+.24,z,w*.028,.064,h*.75,wood)
   for i in [.27,.52]:g.box(x,y+.24,z+h*i,w,.06,.044,wood)
def tower(g,x,y,z,r,h,m=stone,kind=0,cap=blue,hit=True):
 g.cyl(x,y,z-3,r,h+3,m,16)
 if hit:g.block(x,y,1.83*r,1.83*r)
 g.turn(x,y,[(z+h-2.25,r),(z+h-1,r*1.14),(z+h,r*1.14),(z+h+.18,r*1.19)],cream if kind!=2 else base,16)
 if kind==1:
  copula(g,x,y,z+h+.16,r*1.03,cap)
 elif kind==2:
  g.turn(x,y,[(z+h,r*1.28),(z+h+.27,r*1.28),(z+h+1.58*r,.1)],cap,16)
  pennon(g,x,y,z+h+1.53*r,platno[0],r*.95)
 else:
  for i in range(14):
   a=tau*i/14;g.box(x+cos(a)*r*1.06,y+sin(a)*r*1.06,z+h,r*.175,r*.265,1.25,m,a)
 l=g.l;g.l=1
 for k in (.25,.74,.9):g.cyl(x,y,z+k*h,r*1.027,.39,cap if kind==1 else pale,16)
 for i in range(8):
  a=(i*2+.5)*tau/16;t=g.sub(x,y,z,a)
  for hh in ([.36,.63,.84] if h>17 else [.61]):
   window(g,0,r*.98,hh*h-1,min(1.43,r*.31),min(3.38,h*.16),dark if kind!=1 else cream,False,False)
  g.t=t
 g.l=l
def house(k,style):
 g=G('Dům • '+style+' • %02d'%k)
 w=12;d=14; plain=style=='Diaspora'; poor=style in ['Bída','Statek'];rich=style in ['Vila','Kupec']
 m=iv if plain else pick(stary if poor else omitka[:7] if rich else omitka)
 tr=iv if plain else pick([jade,blue,navy,red]) if rich or not poor and k%2 else pick([base,ced,cream])
 n=1+(k%2 if poor or plain else 1+k%2 if rich else k%3)
 h=n*3.48+.38
 g.box(0,0,-3,w,d,h+3,m,hit=True)
 g.box(0,0,h,w+.34,d+.34,.23,cream if not poor else och)
 if (style in ['Statek','Kolej'] or k==5) and not plain:roof(g,0,0,h+.23,w,d,2.9,pick(krytina))
 else:
  for i in (-1,1):
   g.box(i*(w/2-.155),0,h+.19,.31,d,.59,m)
   g.box(0,i*(d/2-.155),h+.19,w,.31,.59,m)
  if k%3!=1:
   g.box(-2.87,-3,h+.22,4.35,6.1,2.22,m)
   g.box(-2.87,-3,h+2.42,4.6,6.28,.19,tr)
  if rich and k%3==0:copula(g,2,1,h+.25,2.54,pick(krytina[2:]))
  if not plain and k%2:
   g.box(3,-4,h+.1,1.23,1.26,1.54,base);g.box(3,-4,h+1.63,1.56,1.56,.23,cream)
 g.l=1
 for a,l,d0 in [(0,w,d),(pi,d-2,d),(pi/2,d,w),(-pi/2,d,w)]:
  t=g.sub(0,0,0,a)
  g.box(0,d0*.5,.01,l,.32,.49,base if not plain else iv)
  g.box(0,d0*.5,h-.29,l+.35,.36,.25,tr)
  for j in range(n):
   if j and not plain:g.box(0,d0*.5,j*3.48,l+.27,.31,.18,cream)
   for i in (-1,0,1):
    door=i==0 and not j and a==0
    if not door and (not j and (plain or poor or a!=0) or j and k%3==1 and i==0):continue
    g.l=1 if door or a==0 else 2
    window(g,i*l*.302,d0/2,.045 if door else j*3.48+.96,1.86 if door else 1.15,2.86 if door else 1.81,tr if not plain else iv,door,a==0)
    if i and not plain and a==0 and k%3==2:
     g.box(i*l*.302+.96,d0/2+.18,j*3.48+.97,.62,.077,1.56,ced,.18)
  g.l=1
  if rich and a==0:
   for j in [-1,1]:
    g.box(j*5.7,7,-.15,.42,.68,h,cream)
    g.box(j*5.7,7,h,.51,.69,1.06,tr)
  g.t=t
 if not plain and k%3!=0:
  g.l=1
  if n>1 and not poor:
   g.box(0,7.53,3.44,6.24,1.36,.25,ced)
   g.box(0,8.13,4.71,6.21,.17,.13,oak)
   for x in [-2.9,0,2.9]:g.box(x,8.11,3.45,.14,.14,3.12,ced)
   g.l=2
   for x in np.linspace(-3,3,19):g.box(x,8.13,3.63,.081,.084,1.13,wood)
   for x in [-2.7,-1.25,1.25,2.7]:g.rod((x,7,2.45),(x,8.02,3.43),.12,oak)
  g.l=1
  level=3.12 if n==1 or poor else 6.72
  cloth=pick(platno[:8])
  for j in range(9):
   x=j*.74-3.33;y=8.96
   g.face([(x,6.93,level+.26),(x+.75,6.93,level+.26),(x+.75,y,level-.24),(x,y,level-.24)],cloth if j%2==0 else cream)
   g.box(x+.37,y,level-.46,.74,.052,.23,cloth if j%2==0 else cream)
  if k%2==0 and not poor:
   g.l=2
   for j in range(10):g.box(-5.4+j*1.2,6.89,h+.58,.63,.37,.57,m)
 fit_house(g,style,k,h,n,m,plain,poor,rich,tr)
 return g.done()
styles=['Vila','Kupec','Bída','Statek','Kolej','Diaspora','Měšťan','Řemeslo','Ďolík']
homes={sty:[house(i,sty) for i in range(9 if sty not in ['Bída','Měšťan','Ďolík'] else 13)] for sty in styles}
def dwelling(x,y,w,d,a,style):
 name=pick(homes[style]);place(name,x,y,H(x,y)-.035,a,w/12,d/14,U(.93,1.12),'Domy • '+style)
 foot.append([x,y,w,d,a,style]);return name
def palace(g,x,y,z,w,d,h,m,trim=blue,porch=True,rich=True,pr=0):
 # Rezidence s loubím na čelní straně.
 g.box(x,y,z-4,w,d,h+4,m,hit=True)
 g.box(x,y,z+h-.81,w+.31,d+.31,.52,trim)
 g.box(x,y,z+h-.28,w+.85,d+.85,.42,cream)
 if pr:roof(g,x,y,z+h+.13,w,d,pr,pick(krytina))
 l=g.l
 for a,u,v in [(0,w,d),(pi,w,d),(pi/2,d,w),(-pi/2,d,w)]:
  t=g.sub(x,y,z,a)
  if porch and a==0:
   arcade(g,0,v/2+3.06,-.25,u,5.75,trim=trim)
   g.box(0,v/2+1.58,5.61,u+.65,4.26,.45,pale)
   g.box(0,v/2+3.24,6.04,u+.3,.55,.71,m)
  g.l=1
  g.box(0,v/2,-1,u+.11,.73,1.86,base)
  n=max(1,round(u/4))
  for j in range(n):
   xx=(j+.5-n/2)*u/n
   if rich:g.box(xx-u/n*.5,v/2,.04,.47,.74,h+.36,pale)
   for i in range(int((h-.7)/4.3)):
    door=i==0 and j==n//2 and a==0
    g.l=0 if g.name.startswith("Palác •") and i>0 else 1 if i>0 or door else 2
    window(g,xx,v/2,.08 if door else (1.38+i*4.32),2.18 if door or rich else 1.48,3.49 if door else 2.64,cream if i else trim,door,rich and a==0)
   g.l=1
   if not pr and rich:
    for k in [-1,1]:g.box(xx+k*u/n*.245,v/2,h+.13,u/n*.283,.54,.88,m)
  g.l=l;g.t=t

