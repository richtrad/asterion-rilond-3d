"""Ručně vedené průchody u skály, luceren, pergoly a lidí.
Zařadit po nalezení cesty, aby se neměnila poloha kamery nebo budov."""
from pathlib import Path
import math,json,numpy as np
def dopln(D):
 def way(n,i,*points):
  q=D['routes'][n-1]['xy'];q[i:i]=[list(pt)for pt in points]
 # Pohyb kolem postav a luceren, trasy i v opačném směru.
 way(3,2,(570.5,1175))
 way(14,6,(573.5,1174))
 way(14,5,(570.5,1175))
 way(10,5,(1220,861.55))
 way(13,17,(1014,604.7))
 way(22,4,(876,1299.6))
 way(35,17,(849.5,999.5))
 # Obchůzka pod srázem u paty útesu, mezi palmami po vnějším oblouku.
 # V jižním ohybu útes dosahuje vody. Oba břehové úseky se procházejí odděleně.
 w=D['routes'][22]
 D['routes'].append(dict(name='Pod jižním a východním srázem',stops=[125,126],xy=w['xy'][6:]))
 w.update(name='Podél Durenu k úpatí skály',stops=[124,123],xy=[w['xy'][0],[1393,1021],[1392.5,1032],*w['xy'][1:4],[1402,1158],[1407,1172],[1412,1186],[1415,1198],[1416,1203.5]])
 # Průchody v řadě keramických květináčů.
 way(24,9,(1475,1098),(1479.5,1099.8))
 way(24,7,(1480,1068),(1475,1069))
 way(25,10,(1479.5,1035.8),(1475,1035.8))
 way(39,5,(1479.5,1035.8),(1475,1035.8))
 for sign in (-1,1):
  for j in range(7):D['coll'].append([1477.77,1068+sign*(9+5.1*j),1.72,1.66,0])
 for x,y in [(1220.06,862.94),(849.79,1001.46)]:D['coll'].append([x,y,.26,.26,0])
 # Obvod u paty útesu podle prostorových povrchů při úrovni hlavy.
 geo=np.memmap('tmp/geo.bin',dtype=np.uint8,mode='r')
 sx,sy,delta,nx,ny=D['land']
 A=np.fromfile('tmp/vysky.bin','<i2').reshape(ny,nx)
 for name,(_,parts,_) in D['objects'].items():
  if not name.startswith('Skalisko • řez'):continue
  for part in parts:
   if not part:continue
   a,b,c,n,m=part
   v=geo[a:a+n*12].view('<f4').reshape(n,3).astype(float)
   f=geo[c:c+m*4].view('<u4').reshape(-1,3)
   X,h,Y=v.T
   u=(X-sx)/delta;i=np.floor(u).astype(int);u-=i
   t=(Y-sy)/delta;j=np.floor(t).astype(int);t-=j
   aa=A[j,i];bb=A[j,i+1];cc=A[j+1,i];dd=A[j+1,i+1]
   field=np.where(u+t<=1,aa+(bb-aa)*u+(cc-aa)*t,dd+(cc-dd)*(1-u)+(bb-dd)*(1-t))*.01
   # Nepřidávat půdorysné bariéry v horní části ani na nástupní cestě.
   hh=h-field-1.6
   mask=(hh[f].min(1)<=0)&(hh[f].max(1)>0)&(field[f].max(1)<16)&(Y[f].min(1)>882)
   for tri in f[mask]:
    pts=[]
    for a,b in zip(tri,np.roll(tri,1)):
     if (hh[a]>0)!=(hh[b]>0):
      pts.append(v[a]+(v[b]-v[a])*hh[a]/(hh[a]-hh[b]))
    p,q=pts;x,_,y=(p+q)*.5;dx,_,dy=q-p
    D['coll'].append([round(x,4),round(y,4),round(math.hypot(dx,dy)+.16,4),.62,round(math.atan2(dy,dx),6)])
 for r in D['routes']:
  pp=r['xy']
  r['length']=round(sum(math.dist(p,q)for p,q in zip(pp,pp[1:]))*D['scale'],2)
 Path('Kontrola/Trasy.json').write_text(json.dumps(D['routes'],ensure_ascii=False,indent=1),encoding='utf8')
 print('Trasy po korekci',len(D['routes']),round(sum(r['length']for r in D['routes']),2),len(D['coll']),flush=True)
if __name__=='__main__':
 p=Path('tmp/data.json');d=json.loads(Path('tmp/data-pred.json').read_text(encoding="utf-8"))
 dopln(d);p.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),encoding='utf8')
