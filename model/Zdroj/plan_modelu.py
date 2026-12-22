"""Odvozený navigační plán. Pouze geometrie vlastního modelu, bez obrazové přílohy."""
import os,math,json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
def render(src,path):
 D=json.loads((src/'tmp/data.json').read_text(encoding="utf-8"))
 sx,sy,step,nx,ny=D['land'];scale=2
 import cv2
 cv2.setNumThreads(2)
 z=np.fromfile(src/'tmp/vysky.bin',dtype='<i2').reshape(ny,nx).astype(np.float32)/100
 yy,xx=np.gradient(z,step)
 light=1/np.sqrt(1+xx*xx+yy*yy)*(.86+.52*xx+.35*yy)
 tone=np.clip((light-.86)*.51-.00079*z+.038, -.3,.11)
 base=np.where((z<.42)[:,:,None],[97,165,171],[232,215,179])
 color=np.clip((1+tone[:,:,None])*base,0,255).astype('uint8')
 canvas=Image.fromarray(color).transform((2200*scale,1606*scale),Image.Transform.AFFINE,(1/step/scale,0,-sx/step,0,1/step/scale,-sy/step),Image.Resampling.BICUBIC)
 dr=ImageDraw.Draw(canvas,'RGBA')
 def poly(x,y,w,d,a):
  ca=math.cos(a);sa=math.sin(a)
  return [((x+ca*i*w-sa*j*d)*scale,(y+sa*i*w+ca*j*d)*scale)for i,j in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]]
 for x,y,w,d,a,m in D['areas']:
  c={'travnik':'#a2ac72','pramen':'#63a9ae','hlina':'#ceb487'}.get(m,'#f1e4c2')
  dr.polygon(poly(x,y,w,d,a),fill=c)
 for w,pts,m in D['ways']:
  ps=[(x*scale,y*scale) for x,y in pts]
  dr.line(ps,'#b0976b',max(2,round(scale*w+2)),joint='curve')
  dr.line(ps,'#609da0' if m=='pramen' else '#fff1cf',max(1,round(scale*w)),joint='curve')
 for x,y,w,d,z,a,_ in D['walk']:
  dr.polygon(poly(x,y,w,d,a),'#d0a578')
 for x,y,w,d,a,label in D['foot']:
  old=label in ['Měšťan','Vila','Kupec','Řemeslo','Kolej','Ďolík','Statek','Bída','Diaspora']
  dr.polygon(poly(x+1.5,y+2,w,d,a),'#754e3444')
  dr.polygon(poly(x,y,w,d,a),('#dbd9bc' if label=='Diaspora' else '#bc8965') if old else '#b76846',outline='#955f46')
 for x,y,w,d,a in D['coll']:
  if min(w,d)>.3 and max(w,d)>1.5:dr.polygon(poly(x,y,w,d,a),'#66453186')
 def title(x,y,t,k,ink='#143a40',bg='#fcf1d4',rot=0):
  font=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',k*scale)
  w=int(font.getlength(t))+42;h=k*scale*2
  layer=Image.new('RGBA',(w,h),(0,0,0,0))
  ImageDraw.Draw(layer).text((w//2,h//2),t,font=font,fill=ink,stroke_width=5,stroke_fill=bg,anchor='mm')
  if rot:layer=layer.rotate(rot,expand=True,resample=Image.Resampling.BICUBIC)
  canvas.paste(layer,(round(x*scale-layer.width/2),round(y*scale-layer.height/2)),layer)
 for x,y,name,k in [(697,62,'Zámostí',29),(350,658,'Předměstí',28),(883,564,'Radnice',22),(1141,397,'Přístav',24),(1640,395,'Starý Rilond',32),(848,960,'Řemeslníci',22),(1118,920,'Ďolík',26),(1130,1227,'Rytířské nám.',21),(928,1464,'Konvent',29),(1617,974,'Citadela',32),(533,1065,'Univerzita',24),(355,1009,'Diaspora',23),(142,1441,'Umělé jezero',26)]:
  title(x,y,name,k)
 title(1330,920,'D U R E N',25,'#f7f2d5','#367980',-87)
 title(431,423,'Y ’ B',23,'#f7f2d5','#367980',24)
 title(1540,104,'Z Á L I V',26,'#f7f2d5','#367980')
 for a,b in [(1926,1434)]:
  title(a+103,b-50,'0       100      200 m',18)
  for i in [0,1]:
   dr.rectangle(((a+i*107)*scale,(b-22)*scale,(a+(i+1)*107)*scale,(b-11)*scale),fill=('#13383b' if i==0 else '#fff7de'),outline='#173837',width=3)
  title(a+102,b-230,'S',28)
  dr.polygon([((a+x)*scale,(b+y)*scale) for x,y in [(102,-202),(134,-92),(102,-126),(70,-92)]],fill='#163a40')
  dr.polygon([((a+x)*scale,(b+y)*scale) for x,y in [(102,-195),(129,-101),(102,-130)]],fill='#faf0ce')
 title(2018,1505,'R I L O N D    /    845',23)
 canvas=canvas.resize((2200,1606),Image.Resampling.LANCZOS)
 canvas.quantize(colors=184).save(path,optimize=True)
 print('Plán webu',path.stat().st_size)
if __name__=='__main__':
 import sys
 render(Path(sys.argv[1]),Path(sys.argv[2]))
