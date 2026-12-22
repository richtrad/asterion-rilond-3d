"""Konečná mřížka průchodnosti po přidání bariér u konkrétních detailů."""
from pathlib import Path
import math,os,json,cv2,numpy as np
R=Path(__file__).resolve().parents[1];os.chdir(R);cv2.setNumThreads(2)
D=json.loads(Path('tmp/data.json').read_text(encoding="utf-8"))
s=Path('Zdroj/priprava.py').read_text(encoding="utf-8")
exec(s[s.index("sx,sy,step,nx,ny="):s.index("maps=[];changes=[]")])
maps=[]
for i,p in enumerate(D['spots']):
 if p['high']:continue
 x,y=pixel(p['x'],p['y'])
 maps.append([i,p['title'],p['x'],p['y'],int(cl[y,x]),round(float(dist[y,x])/scale,2),p['z']])
report={'main':int(main),'kolizniPlochy':len(D['coll']),'body':maps}
print([q for q in maps if q[4]!=main],flush=True)
Path("Kontrola/Konecna-sit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf8")
exec(s[s.index("out=np.full((L,W,3)"):s.index("im=Image.open('Plan.png')")].replace('Pesi-sit.png','Konecna-sit.png'))

