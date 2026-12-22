"""Porovná každé pole mřížky s výsledkem úspory rovných částí pro web."""
from pathlib import Path
import numpy as np
import os,json
R=Path(__file__).resolve().parents[1]
os.chdir(R)
def read(s):
 return json.loads(Path('tmp/'+s+'.json').read_text(encoding="utf-8"))
old=read('data');new=read('webdata')
assert old.keys()==new.keys() and all(old[key]==new[key] for key in old if key!='objects')
assert old['objects'].keys()==new['objects'].keys()
u,v=(np.memmap('tmp/'+f+'.bin',dtype=np.uint8,mode='r') for f in ('geo','web'))
def readpart(src,p):
 a,b,c,n,m=p
 return (src[a:a+12*n].view('<f4').reshape(n,3),src[b:b+4*n].view('<u4'),src[c:c+4*m].view('<u4').reshape(-1,3))
counts=dict(pocetDlazdic=0,pocetPoli=0,velkeCtverce=0,jineShodneSady=0,puvodne=0,web=0)
for k,(limit,parts,coll) in old['objects'].items():
 ls,web,ws=new['objects'][k]
 assert ls==limit and ws==coll and len(parts)==len(web)
 for p,r in zip(parts,web):
  assert bool(p)==bool(r)
  if not p:continue
  a,b,f=readpart(u,p)
  c,d,g=readpart(v,r)
  if not k.startswith('Břehy '):
   assert all(np.array_equal(aa,cc) for aa,cc in ((a,c),(b,d),(f,g))),k
   counts['jineShodneSady']+=1
   continue
  counts['pocetDlazdic']+=1
  x=np.unique(a[:,0]);z=np.unique(a[:,2]);w=len(x);h=len(z)
  assert len(a)==w*h
  # Navrátíme jednotlivým vrcholům původní čísla podle souřadnic v půdorysu.
  code=np.searchsorted(x,c[:,0])+w*np.searchsorted(z,c[:,2])
  assert np.array_equal(a[code],c) and np.array_equal(b[code],d),k
  # Oba trojúhelníky musejí přesně odpovídat oběma částem čtverce.
  for faces in [f.astype("int64"),code[g]]:
   raw=(len(faces)==len(f))
   l=len(faces)//2
   first=(faces[:,1]>faces[:,2])
   assert np.sum(first)==l,k
   left=faces[first];right=faces[~first]
   lt,lb,rt=left.T;step=rt-lt;rb=lb+step
   order=lambda q:q[q[:,0].argsort()]
   assert np.all(step>0) and np.all(lb-lt==step*w) and np.array_equal(order(right),order(np.stack([rt,lb,rb],1))),k
   if raw:assert np.all(step==1) and l==(w-1)*(h-1),k
   occ=np.zeros((h-1,w-1),dtype=np.int16)
   ids=lt[step==1]
   np.add.at(occ,(ids//w,ids%w),1)
   for i in np.flatnonzero(step>1):
    y,q=divmod(int(lt[i]),w);s=int(step[i])
    assert y+s<h and q+s<w
    orig=y*w+q+np.arange(s+1)[None,:]+w*np.arange(s+1)[:,None]
    assert np.all(a[orig,1]==a[lt[i],1]) and np.all(b[orig]==b[lt[i]]),k
    occ[y:y+s,q:q+s]+=1;counts['velkeCtverce']+=1
   assert np.all(occ==1),k
  counts['pocetPoli']+=len(f)//2;counts['puvodne']+=len(f);counts['web']+=len(g)
counts.update(zmenaVyskyMetru=0,zmenaBarvyVrcholu=0,vynechanaPole=0,prekrytaPole=0,shodaOrientace=True,shodaKoliziATras=True)
Path('Kontrola/Geometrie-web.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2),encoding='utf8')
print(counts)
