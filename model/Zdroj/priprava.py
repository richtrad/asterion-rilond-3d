from pathlib import Path
import numpy as np, cv2, json, os, math, sys, csv
from scipy import ndimage
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1];os.chdir(R);cv2.setNumThreads(3)
D=json.loads(Path('tmp/model.json').read_text(encoding='utf8'))
def save(f,data):Path(f).write_text(json.dumps(data,ensure_ascii=False,indent=1,default=float),encoding='utf8')
# Zastávky se mohou měnit i bez přegenerování geometrie.
D['spots']=[]
if 'ids' in D:
 spots=D['spots'];detail={int(i):t for i,t in D['ids'].items()}
 from math import *
 def tag(i):return ('%02d • '%i+detail[i]['name']) if type(i)==int else i
 def visit(name,x,y,tx,ty,note='',pitch=3,high=0,cat=''):
  spots.append(dict(title=name,x=x,y=y,tx=tx,ty=ty,pitch=pitch,note=note,high=high,group=cat))
 exec(Path('Zdroj/zastaveni.py').read_text(encoding='utf8'))
sx,sy,step,nx,ny=D['land'];A=np.fromfile('tmp/vysky.bin','<i2').reshape(ny,nx)
def poly(x,y,w,d,a):
 return cv2.boxPoints(((x,y),(w,d),math.degrees(a)))
def polys(ps):return np.int32(np.rint(((ps-[x0,y0])*scale)))
x0=-100;y0=-300;scale=2;W=2200*scale;L=2020*scale
def pixel(x,y):return round((x-x0)*scale),round((y-y0)*scale)
grid=np.zeros((L,W),'uint8')
for b in D['coll']:cv2.fillConvexPoly(grid,polys(poly(*b)),1)
H=cv2.resize(A[(-sy+y0)//step:(-sy+y0)//step+L//step//scale+1,(-sx+x0)//step:(-sx+x0)//step+W//step//scale+1],(W+step*scale,L+step*scale),interpolation=cv2.INTER_LINEAR)[4:-4,4:-4].copy()
for x,y,w,d,z,a,r in D['walk']:cv2.fillConvexPoly(H,polys(poly(x,y,w,d,a)),round(z*100))
grid[H<72]=1
# Stop u příkrých skal a vysokých hran
for ax in [0,1]:
 dif=np.abs(np.diff(H,axis=ax,prepend=H[:1] if ax==0 else H[:,:1]))
 grid[dif>58]=1
dist=cv2.distanceTransform(1-grid,2,5)
nb,cl=cv2.connectedComponents((dist>=1.98).astype('uint8'),connectivity=4)
print('components',nb)
main=cl[pixel(548,1084)[::-1]]
assert main>0
maps=[];changes=[];others=[]
for i,p in enumerate(D['spots']):
 if p['high']:continue
 x,y=pixel(p['x'],p['y']);grp=cl[y,x]
 island=400<p['x']<547 and p['y']>1430
 if island:main0=grp
 else:main0=main
 delta=0
 if dist[y,x]<2.1 or grp!=main0:
  ny0,nx0=np.nonzero((cl[y-70:y+71,x-70:x+71]==main0)&(dist[y-70:y+71,x-70:x+71]>=2.6))
  if len(ny0):
   k=((ny0-70)**2+(nx0-70)**2).argmin()
   a,b=nx0[k]-70,ny0[k]-70;delta=math.hypot(a,b)/scale
   if delta<9 and not p['group'].startswith('Knihovna •'):
    changes.append([p['title'],(p['x'],p['y']),a/scale,b/scale])
    p['x']+=a/scale;p['y']+=b/scale;x+=a;y+=b
  if delta>=9 or cl[y,x]!=main0:others.append((i,p['title'],int(grp),delta))
 def actual(x,y):
  u=(x-sx)/step;v=(y-sy)/step;i=int(u);j=int(v);u-=i;v-=j
  a,b=A[j,i:i+2];c,e=A[j+1,i:i+2];z=(a+u*(b-a)+v*(c-a) if u+v<=1 else e+(1-u)*(c-e)+(1-v)*(b-e))/100
  for X,Y,w,d,Z,t,q in D['walk']:
   X-=x;Y-=y
   if abs(X*math.cos(t)+Y*math.sin(t))<w/2 and abs(Y*math.cos(t)-X*math.sin(t))<d/2:z=Z
  return float(z)
 p['z']=actual(p['x'],p['y'])
 maps.append([i,p['title'],p['x'],p['y'],int(cl[y,x]),round(float(dist[y,x])/scale,2),p['z']])
for p in D['spots']:
 if p['high']:p['z']=p['high']
print('main',main,'changes',changes,'others',others,flush=True)
save('Kontrola/Dostupnost.json',dict(main=int(main),changes=changes,unresolved=others,points=maps))
save('Kontrola/Mista.json',D['ids'])
save('Kontrola/Zastavky.json',D['spots'])
with open('Kontrola/Legenda.csv','w',encoding='utf-8-sig',newline='') as f:
 wr=csv.writer(f,delimiter=';');wr.writerow(['Číslo','Název','x plánu','y plánu','x modelu','y modelu','Posun v m','Přístup','Poznámka'])
 for i in range(1,48):
  data=D['ids'][str(i)];wr.writerow([i,data['name'],*(data['read'] or ['','']),*data['built'],data['offset'],data['access'],data['desc']])
print('max drift',sorted([(it['offset'],it['name']) for it in D['ids'].values() if it['read']],reverse=True)[:6])
out=np.full((L,W,3),(230,228,219),np.uint8)
out[H<72]=(130,115,48);out[cl==main]=(206,233,238);out[(cl!=main)&(cl!=0)]=(154,171,231)
for w,pts,m in D['ways']:cv2.polylines(out,[polys(np.array(pts))],False,(160,192,209),round(w*scale))
out[(H>71)&(grid==1)]=(60,66,79)
for i,n,x,y,r,_,_ in maps:
 u,v=pixel(x,y);cv2.circle(out,(u,v),8,(90,138,20) if r==main else (12,30,248),-1)
 cv2.putText(out,str(i+1),(u+6,v),0,.61,(0,0,180),2)
cv2.imwrite('Kontrola/Pesi-sit.png',cv2.resize(out,(2200,2020),interpolation=cv2.INTER_AREA))
exec(Path('Zdroj/trasy.py').read_text(encoding='utf8'))
from obchazky import dopln
dopln(D)
Path('tmp/data.json').write_text(json.dumps(D,ensure_ascii=False,default=float,separators=(',',':')),encoding='utf8')

