"""Trasy v půlmetrové mřížce kontroly průchodnosti. Načítá příprava."""
from skimage.graph import route_through_array
def routes():
 planned=[('Od kašny do chrámu Učence',[1,4,5]),('Ze školy za Pannou',[15,2,3]),('Knihovní uličkou',[7,9]),('Na mátový čaj',[1,24,22]),('Tržiště a Kir',[27,36,31,32]),('K přístavnímu jeřábu',[44,41,42]),('Za zemskými deskami',[79,85,86]),('Za řeku ke královskému soudu',[46,50,53]),('Do Citadely',[58,60,59,61]),('K Rybářce nad Durenem',[64,66,67]),('Rytířské náměstí',[71,70,74]),('Přes lávku ke mlýnům',[87,88]),('Po obou mostech k pevnosti',[86,85,79,27,46,50,53,58,60,59,61,63]),('Od univerzity do Konventu',[1,4,7,9,14,70,74,75]),('Od mlýnů k moři',[88,87,86,85,41,43]),('Z lázní za učenci',[65,64,78,2,1,7,11,12,25])]
 planned+=[('Severním průjezdem do stájí',[99,100,75,102,103,104,105]),('Od stojanů mezi sutiny',[105,106,107]),('Do sýpky a po schodech až ke kladce',[108,109,110,111,112,113,114]),('Zbrojnice a výstroj',[115,116,117,118,119]),('Za kovanou ohradu',[120,99,100,101,108]),('Od zahrad k vyklizeným kolejím',[122,121,99,100,75]),('Obchůzka po úpatí',[124,123,125,126]),('Otevřená loubí nad Durenem',[127,130,128,131,132]),('Od severní brány až na terasu',[60,59,61,62,129,128])]
 planned+=[('Z čítárny do východní studovny',[10,137,138,139,140]),('K západním mudrcům',[10,141,142]),('Od hostince k opevněné Depozituře',[76,143,145,144]),('Alejemi na cvičiště',[147,146,99,100,101]),('Formani a mostaři',[50,150,149]),('Mezi ochrannými věžemi ostrova',[154,155,156,26]),('Od knihovny na přívoz',[10,7,11,12,25,153]),('Za posádkou Citadely',[60,158,157,159,61,160,130]),('Mezi trhy a městskou branou',[161,162,79]),('Z Ďolíku do řemeslnické čtvrti',[68,164,163,78])]
 planned+=[('Od sedláře k ševci',[167,168,169,170]),('Za kostkami a lampami',[164,171,172,68]),('Zámostí po žních',[86,166,173,174]),('Od pergoly k loubí',[129,179,178,180,160])]
 result=[]
 for label,seq in planned:
  route=[];good=True
  for i0,i1 in zip(seq,seq[1:]):
   p=D['spots'][i0-1];q=D['spots'][i1-1];a,b=pixel(p['x'],p['y']);c,d=pixel(q['x'],q['y'])
   for pad in [90,235,520]:
    xx=max(0,min(a,c)-pad);yy=max(0,min(b,d)-pad)
    sub=np.s_[yy:max(b,d)+pad,xx:max(a,c)+pad]
    cost=1+3/np.maximum(dist[sub],.5);cost[dist[sub]<1.98]=np.inf
    try:
     path,price=route_through_array(cost,(b-yy,a-xx),(d-yy,c-xx))
     break
    except ValueError:path=None
   if path is None:
    print('bez cesty',i0,i1,flush=True);good=False;break
   pts=[(x+xx,y+yy) for y,x in path]
   # Odstranit zbytečné zatáčky bez průchodu přes hrany.
   k=0
   if not route:route.append(pts[k])
   while k<len(pts)-1:
    far=min(len(pts)-1,k+128)
    while far>k+1:
     pp=np.rint(np.linspace(pts[k],pts[far],(far-k)*2+1)).astype(int)
     x,y=pp.T
     if np.min(dist[y,x])>=min(2.46,dist[y[0],x[0]],dist[y[-1],x[-1]]) and np.abs(np.diff(H[y,x])).max()<=49:break
     far=k+max(1,int((far-k)*.774))
    route.append(pts[far]);k=far
  if good:
   pp=[[x0+x/scale,y0+y/scale] for x,y in route]
   length=round(sum(math.dist(p,q) for p,q in zip(pp,pp[1:]))*D['scale'],2)
   result.append(dict(name=label,stops=seq,length=length,xy=pp))
 D['routes']=result;save('Kontrola/Trasy.json',result)
 print('Trasy',len(result),round(sum(r['length'] for r in result),1),flush=True)
routes()
