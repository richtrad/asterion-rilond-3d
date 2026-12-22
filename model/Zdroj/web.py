from pathlib import Path
import os,json,gzip,base64,io
from PIL import Image
R=Path(__file__).resolve().parents[1];os.chdir(R);Z=R/'Zdroj';v=Z/'vendor'
three=(v/'three.module.js').read_text(encoding="utf8").split('\nexport { ')[0]
orb=(v/'OrbitControls.js').read_text(encoding='utf8').split("from 'three';",1)[1].split('export { OrbitControls')[0]
lic=(v/'LICENSE-three.txt').read_text(encoding='utf8')
def encode(f):return base64.b64encode(f).decode()
def enc(p):return encode(gzip.compress(p,compresslevel=3,mtime=0))
def read(n):return (Z/n).read_text(encoding='utf8')
# Komprimace pouze vodorovných částí terénu, bez posunu břehů nebo svahů.
def compact():
 import numpy as np
 data=json.loads(Path('tmp/data.json').read_text(encoding="utf-8"))
 src=np.memmap('tmp/geo.bin',dtype=np.uint8,mode='r')
 before=after=0
 with open("tmp/web.bin","wb") as out:
  for name,(limit,chunks,solid) in data['objects'].items():
   for part in chunks:
    if not part:continue
    a,b,c,n,m=part
    v=src[a:a+n*12].view('<f4').reshape(n,3)
    col=src[b:b+n*4].reshape(n,4)
    f=src[c:c+m*4].view('<u4').reshape(-1,3)
    if name.startswith('Břehy '):
     before+=len(f)
     width=np.sum(v[:,2]==v[0,2]);height=n//width
     assert width*height==n
     tab=np.arange(n,dtype='i').reshape(height,width)
     # Každá celistvá plocha se stejnou barvou i výškou snese větší dlaždice.
     # V měnícím se svahu se zachovává původní triangulace i pořadí diagonál.
     z=v[:,1].reshape(height,width);pig=col.copy().view('<u4').reshape(height,width)
     marked=np.zeros((height-1,width-1),bool);extra=[]
     for s0 in [16,8,4,2]:
      vr,hc=(height-1)//s0,(width-1)//s0
      def blocks(q):
       return np.lib.stride_tricks.sliding_window_view(q,(s0+1,s0+1))[::s0,::s0]
      elev=blocks(z);p=blocks(pig)
      valid=(elev.min((2,3))==elev.max((2,3)))&(p.min((2,3))==p.max((2,3)))&~marked[:vr*s0:s0,:hc*s0:s0]
      y,x=np.nonzero(valid);i=x*s0+y*width*s0
      extra.extend([np.stack([i,i+width*s0,i+s0],1),np.stack([i+s0,i+width*s0,i+s0+width*s0],1)])
      marked[:vr*s0,:hc*s0]|=valid.repeat(s0,0).repeat(s0,1)
     f=np.vstack([f[~np.tile(marked.ravel(),2)],*extra]).astype('<u4')
     used,idx=np.unique(f.ravel(),return_inverse=True)
     f=idx.reshape(-1,3).astype('<u4')
     v=v[used].copy();col=col[used].copy();after+=len(f)
    offsets=[]
    for block in (v,col,f):
     offsets.append(out.tell());out.write(block.tobytes())
    part[:]=[*offsets,len(v),f.size]
 Path('Kontrola/Teren-web.json').write_text(json.dumps({'pred':before,'po':after,'usporeno':before-after,'tabulkyVysekBezeZmeny':True},indent=2))
 Path('tmp/webdata.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf8')
 print('Trojúhelníky terénu',before,after)
if not Path('tmp/web.bin').exists() or Path('tmp/web.bin').stat().st_mtime<max(Path(i).stat().st_mtime for i in ['tmp/geo.bin','tmp/data.json','Zdroj/web.py']):compact()
def model():
 geo=Path('tmp/web.bin');gz=Path('tmp/web.gz')
 if not gz.is_file() or gz.stat().st_mtime<geo.stat().st_mtime:gz.write_bytes(gzip.compress(geo.read_bytes(),compresslevel=4,mtime=0))
 return encode(gz.read_bytes())
light=read('svetlo.js').replace('attribute vec4 hallSize;','').replace('roomDims=hallSize;','roomDims=vec4(0.);').replace('attribute float curved;','').replace('smoothFlag=curved;','smoothFlag=0.;')
page=read('sal.html').replace('%%LIB%%','/*'+lic+'*/\n'+three+'\nconst OrbitControls=(()=>{'+orb+'\nreturn OrbitControls})();\n').replace('%%SOURCE%%',read('chuze.js').replace('%%LIGHT%%',light).replace('%%TOURS%%',read('trasy.js')).replace('%%SHORE%%',read('nabrezi.js')).replace('%%LIFE%%',read('zivot.js')))
page=page.replace('%%PLAN%%',encode(Path('tmp/Plan.png').read_bytes())).replace('%%DATA%%',enc(Path('tmp/webdata.json').read_bytes())).replace('%%HEIGHT%%',enc(Path('tmp/vysky.bin').read_bytes())).replace('%%GEO%%',model())
Path('tmp/strana.partial').write_text(page,encoding='utf8');os.replace('tmp/strana.partial','Rilond.html')
print('Rilond.html',len(page))

