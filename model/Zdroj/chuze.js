(async function(){
'use strict'
const $=q=>document.getElementById(q),canvas=$('scene'),V=(x,y,z)=>new Vector3(x,y,z),rad=Math.PI/180
%%LIGHT%%
const getData=async id=>{const el=$(id),s=el.textContent;el.remove();return puff(s)}
const [buf,meta,heights]=await Promise.all(['geo','layout','height'].map(getData))
const D=JSON.parse(new TextDecoder().decode(meta)), A=new Int16Array(heights), S=D.spots
const [sx,sy,step,nx,ny]=D.land
$('status').textContent='Připravuji ulice, stíny a odrazy…'
const plane=new PlaneGeometry(12900,12900);plane.rotateX(-Math.PI/2);plane.translate(940,0,710)
const water=new Mesh(plane,ripple);water.frustumCulled=false;water.renderOrder=1;town.add(water)
const batches=[],m4=new Matrix4(),yAxis=V(0,1,0),one=V(1,1,1),quat=new Quaternion()
for(const [name,list] of Object.entries(D.inst)){
 const [limit,parts]=D.objects[name]
 const placements=list.map(([x,y,z,a,w,d,h])=>new Matrix4().compose(V(x,z,y),new Quaternion().setFromAxisAngle(yAxis,-a),V(w,h,d)))
 for(let l=0;l<3;l++){
  if(!parts[l])continue
  let [op,oc,of,count,tri]=parts[l],g=new BufferGeometry()
  g.setAttribute('position',new BufferAttribute(new Float32Array(buf,op,count*3),3))
  g.setAttribute('pigment',new BufferAttribute(new Uint8Array(buf,oc,count*4),4,true))
  g.setIndex(new BufferAttribute(new Uint32Array(buf,of,tri),1))
  g.computeBoundingSphere();g.computeVertexNormals()
  let mesh=placements.length===1?new Mesh(g,surface):new InstancedMesh(g,surface,placements.length)
  if(placements.length===1){mesh.matrix.copy(placements[0]);mesh.matrixAutoUpdate=false}
  else mesh.frustumCulled=false
  mesh.castShadow=!name.startsWith('Břehy')&&!name.startsWith('Povrch')
  mesh.receiveShadow=true;mesh.name=name;town.add(mesh)
  const b=placements.map(a=>[a,g.boundingSphere.clone().applyMatrix4(a)])
  batches.push({mesh,b,limit,l})
 }
}
%%SHORE%%
// Kontaktní stín pod zdivem. Změkčená maska je odvozená z průmětu půdorysů.
const shade=document.createElement('canvas')
shade.width=shade.height=3072
const ctxShade=shade.getContext('2d')
ctxShade.fillStyle='#fff';ctxShade.fillRect(0,0,3072,3072)
ctxShade.scale(1.5,1.5);ctxShade.translate(24,300)
ctxShade.fillStyle='#282828'
for(const [x,y,w,d,a] of D.coll){
 if(w*d<.11)continue
 ctxShade.save();ctxShade.translate(x,y);ctxShade.rotate(a);ctxShade.fillRect(-w/2,-d/2,w,d);ctxShade.restore()
}
ctxShade.setTransform(1,0,0,1,0,0)
const bufShade=document.createElement('canvas')
bufShade.width=bufShade.height=3072
const sc=bufShade.getContext('2d')
sc.fillStyle='#fff';sc.fillRect(0,0,3072,3072);sc.filter='blur(3.2px)';sc.drawImage(shade,0,0)
sc.filter='blur(0.65px)';sc.globalAlpha=.52;sc.drawImage(shade,0,0)
const contact=new CanvasTexture(bufShade);contact.flipY=false
shade.width=1
const grid=new Map()
function prep([x,y,w,d,a],z){return {x,y,w:w*.5,d:d*.5,c:Math.cos(a),s:Math.sin(a),z}}
function put(r){
 let t=Math.hypot(r.w,r.d)+1
 for(let x=Math.floor((r.x-t)/24);x<=Math.floor((r.x+t)/24);x++)for(let y=Math.floor((r.y-t)/24);y<=Math.floor((r.y+t)/24);y++){let key=x*512+y;if(!grid.has(key))grid.set(key,[]);grid.get(key).push(r)}
}
for(const b of D.coll)put(prep(b,null))
for(const [x,y,w,d,z,a] of D.walk)put(prep([x,y,w,d,a],z))
function land(x,y){
 let u=(x-sx)/step,v=(y-sy)/step,i=Math.floor(u),j=Math.floor(v)
 if(i<0||i>nx-2||j<0||j>ny-2)return -4
 let k=j*nx+i,z=A[k],b=A[k+1],c=A[k+nx],d=A[k+nx+1];u-=i;v-=j
 return (u+v<=1?z+u*(b-z)+v*(c-z):d+(1-u)*(c-d)+(1-v)*(b-d))*.01
}
function floorAt(x,y,solid=true){
 let z=land(x,y),cell=grid.get(Math.floor(x/24)*512+Math.floor(y/24))
 if(cell)for(const r of cell){
  let dx=x-r.x,dy=y-r.y,p=r.z===null?.33:0
  if(Math.abs(dx*r.c+dy*r.s)<r.w+p&&Math.abs(dy*r.c-dx*r.s)<r.d+p){
   if(r.z!==null)z=r.z
   else if(solid)return null
  }
 }
 return z>=.72?z:null
}
let pos=V(0,0,0),yaw=0,pitch=0,flying=false,orbit=false,idx=0,quality=high?2:lite?0:1,frames=0,lastSec=0,fps=0,lastReflect=-1,lens=0,refresh=true
const eye=1.69/D.scale,held=new Set(),fr=new Frustum(),cpos=V(),shifts={x:0,y:0}
function walk(dx,dy){
 let n=Math.ceil(Math.hypot(dx,dy)/.22);dx/=n;dy/=n
 function attempt(dx,dy){
  const z=floorAt(pos.x+dx,pos.z+dy)
  if(z==null||Math.abs(pos.y-z)>.42)return false
  pos.x+=dx;pos.z+=dy;pos.y=z;return true
 }
 for(let j=0;j<n;j++)if(!attempt(dx,dy)){if(dx)attempt(dx,0);if(dy)attempt(0,dy)}
}
function look(){
 cam.position.set(pos.x,pos.y+eye,pos.z)
 cam.rotation.set(pitch,-yaw,0,'YXZ')
}
function mode(air){
 flying=air;control.enabled=air;orbit=false
 cam.near=air?.7:.072;cam.far=13800;cam.fov=air?49:66;cam.updateProjectionMatrix()
 $('mode').innerHTML=air?'<b>F</b>Chůze':'<b>F</b>Nadhled';refresh=true
 if(air){control.target.copy(pos);cam.position.copy(pos).add(V(-Math.sin(yaw)*132,146,Math.cos(yaw)*132));control.update()}
 else look()
}
function fly(){if(crossing)landBoat();stopRoute();mode(!flying)}
function jump(i,link=true){
 crossing=null;
 stopRoute()
 i=(i+S.length)%S.length
 const p=S[i];held.clear();idx=i
 if(!p.high){
  pos.set(p.x,floorAt(p.x,p.y,false),p.y)
  yaw=Math.atan2(p.tx-p.x,p.y-p.ty);pitch=p.pitch*rad;mode(false)
 }else{
  mode(true);cam.position.set(p.x,p.high,p.y)
  control.target.set(p.tx,p.high+Math.tan(p.pitch*rad)*Math.hypot(p.tx-p.x,p.ty-p.y),p.ty);control.update()
 }
 $('target').value=i;$('where').textContent=p.title;$('district').textContent=p.group+'   /   '+String(i+1).padStart(2,'0')
 $('note').textContent=p.note
 if(link)history.replaceState(null,'','#m'+(i+1))
 $('atlas').hidden=$('help').hidden=true;refresh=true
}
let opt
S.forEach((p,i)=>{
 if(!opt||opt.label!==p.group){opt=document.createElement('optgroup');opt.label=p.group;$('target').append(opt)}
 opt.append(new Option(p.title,i))
})
$('target').onchange=e=>{jump(+e.target.value);e.target.blur()}
$('prev').onclick=()=>jump(idx-1);$('next').onclick=()=>jump(idx+1);$('mode').onclick=fly
function daytime(){
 dark.value=+evening;sunAxis.set(-.79,evening?.27:.84,evening?-.46:.34).normalize()
 sun.color.setHex(evening?0xffaa61:0xffe7c7);sun.intensity=evening?1.67:1.14
 ambi.color.setHex(evening?0xb7bdff:0xd8eaff);ambi.intensity=evening?.37:.43
 town.fog.color.setHex(evening?0xe5a075:0xd5e3de)
 $('day').innerHTML=evening?'<b>L</b>Poledne':'<b>L</b>Podvečer';refresh=true
}
$('day').onclick=()=>{evening=!evening;daytime()}
let walkingScale=1,stayUntil=0,baseRatio=1
function resize(){
 cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix()
 renderer.setPixelRatio(baseRatio=Math.min(devicePixelRatio,[1,1.35,1.85][quality])*(quality===0&&innerWidth>1580?Math.max(.66,1580/innerWidth):1));renderer.setSize(innerWidth,innerHeight,false);walkingScale=1
 $('quality').innerHTML='<b>K</b>'+['Úsporná','Vyvážená','Jemná'][quality]
 let size=[2048,3072,4096][quality]
 if(sun.shadow.mapSize.x!==size){sun.shadow.mapSize.setScalar(size);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}
 refresh=true
 if(!$('atlas').hidden)plot()
}
$('quality').onclick=()=>{quality=(quality+1)%3;resize()}
window.onresize=resize
function cull(camera,pass,sh=false){
 camera.updateMatrixWorld();fr.setFromProjectionMatrix(m4.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse))
 const maxDist=flying?Math.max(2600,cam.position.distanceTo(control.target)+2400):[1620,2350,3100][quality]
 for(let {mesh,b,l,limit} of batches){
  let n=0,dist=Math.min(limit===4000?maxDist:limit,l===2?[50,111,182][quality]:l===1?[139,258,423][quality]:maxDist)
  if(pass&&l>0)dist*=quality===0?.34:.56
  if(quality===0&&pass&&l===0&&limit<4000)dist=Math.min(dist,680)
  if(quality===0&&!pass&&l===0&&limit===1900)dist=Math.min(dist,flying?1200:559)
  for(const [a,sp] of b){
   let d=sp.center.distanceTo(camera.position)-sp.radius
   if((d<dist&&fr.intersectsSphere(sp))||(sh&&mesh.castShadow&&d<dist&&sp.center.distanceTo(shadowPos)<sp.radius+lens*1.53)){
    if(b.length>1)mesh.setMatrixAt(n,a)
    n++
   }
  }
  mesh.visible=n>0
  if(b.length>1){mesh.count=n;if(n)mesh.instanceMatrix.needsUpdate=true}
 }
}
function draw(time){
 if(!flying)look()
 town.fog.density=flying?Math.max(.00016,Math.min(.00059,.34/cam.position.distanceTo(control.target))):.00081
 ripple.uniforms.mist.value=town.fog.density
 const ctr=flying?control.target:pos
 const extent=flying?Math.max(145,Math.min(1490,cam.position.distanceTo(ctr)*.88)):[96,135,180][quality]
 if(refresh||ctr.distanceTo(shadowPos)>extent*.24||Math.abs(extent-lens)>lens*.22){
  shadowPos.copy(ctr);lens=extent
  sun.position.copy(shadowPos).addScaledVector(sunAxis,extent*2.7+185);sun.target.position.copy(shadowPos)
  Object.assign(sun.shadow.camera,{left:-extent,right:extent,bottom:-extent,top:extent,near:1,far:extent*6+464})
  sun.shadow.camera.updateProjectionMatrix();renderer.shadowMap.needsUpdate=true
 }
 const doShadow=renderer.shadowMap.needsUpdate
 current(time*.001);streetLife.update(time*.001);if(audioState)audioState.update()
 const nearWater=flying||pos.x>1194&&pos.x<1490||pos.z<385||pos.x<675&&(pos.z>1216||pos.z<550)||pos.z>1320||pos.y>18
 if((refresh||time-lastReflect>[670,181,74][quality])&&nearWater){
  const pt=cam.getWorldDirection(V()).add(cam.position)
  reflectCam.position.copy(cam.position);reflectCam.position.y*=-1;pt.y*=-1
  reflectCam.fov=cam.fov;reflectCam.aspect=cam.aspect;reflectCam.near=cam.near;reflectCam.updateProjectionMatrix()
  reflectCam.lookAt(pt);reflectCam.updateMatrixWorld();refMat.multiplyMatrices(reflectCam.projectionMatrix,reflectCam.matrixWorldInverse)
  renderer.shadowMap.needsUpdate=false;water.visible=false;sky.position.copy(reflectCam.position);cull(reflectCam,true)
  renderer.setRenderTarget(targetR);renderer.render(town,reflectCam);renderer.setRenderTarget(null);water.visible=true
  renderer.shadowMap.needsUpdate=doShadow;lastReflect=time
 }
 sky.position.copy(cam.position);clock.value=time*.001;cull(cam,false,doShadow);renderer.render(town,cam);refresh=false
}
const map=$('map'),ctx=map.getContext('2d')
let zoom=1,center=[997,749],factor,ox,oy,original=false,bounds=true
const shades=['#106d72','#b35322','#744163','#284d6b','#748335','#704334','#913e26','#3c6382','#986a22','#56703c','#954658','#424e58','#b8672c'],groups=[...new Set(S.map(p=>p.group))]
function plot(){
 const ratio=Math.min(2,devicePixelRatio),w=Math.max(280,Math.min(1400,innerWidth-32)),h=Math.max(150,innerHeight-(innerWidth>810?130:217))
 map.width=w*ratio;map.height=h*ratio;map.style.width=w+'px';map.style.height=h+'px';ctx.scale(ratio,ratio)
 factor=Math.min(w/2240,h/1930)*zoom;ox=w*.5-factor*center[0];oy=h*.5-factor*center[1]
 ctx.save();ctx.translate(ox,oy);ctx.scale(factor,factor);ctx.fillStyle='#efe2c4';ctx.fillRect(-6000,-5000,12600,10000)
 function path(pts){ctx.beginPath();for(let [x,y] of pts)ctx.lineTo(x,y)}
 if(original)ctx.drawImage($('print'),0,0,2200,1606)
 else{
  D.river.forEach((pts,i)=>{path(pts);ctx.fillStyle=i%2?'#efe2c4':'#79abb0';ctx.fill()})
  for(const [x,y,w,d,a,m] of D.areas){
   ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.fillStyle=m==='travnik'?'#abb98b':'#f9efce';ctx.fillRect(-w/2,-d/2,w,d);ctx.restore()
  }
  for(const [w,pts] of D.ways){path(pts);ctx.strokeStyle='#fffbec';ctx.lineWidth=w;ctx.stroke()}
  for(const [x,y,w,d,z,a] of D.walk){ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.fillStyle='#f6d292';ctx.fillRect(-w/2,-d/2,w,d);ctx.restore()}
 }
 if(bounds)for(const [x,y,w,d,a] of D.coll){ctx.save();ctx.translate(x,y);ctx.rotate(a);ctx.fillStyle=original?'#00767b60':'#836a52cc';ctx.fillRect(-w/2,-d/2,w,d);ctx.restore()}
 if(!original){
  ctx.textAlign='center';ctx.font='italic 29px Georgia'
  for(const [x,y,t] of [[307,598,'Chudinská čtvrť'],[854,85,'Zámostí'],[887,434,'Přístav'],[1709,361,'Starý Rilond'],[1583,1185,'Citadela'],[321,1004,'Diaspora'],[571,1103,'Univerzita'],[1140,1017,'Ďolík'],[1001,1449,'Konvent'],[850,937,'Řemeslnická čtvrť'],[323,1456,'Umělé jezero'],[1274,166,'Záliv'],[1301,1044,'Duren'],[567,261,'Y’b']]){
   ctx.lineWidth=5;ctx.strokeStyle='#f8eed3';ctx.strokeText(t,x,y);ctx.fillStyle='#372822';ctx.fillText(t,x,y)
  }
 }
 if(active){path(active.xy);ctx.lineWidth=4/factor;ctx.strokeStyle='#c23215';ctx.stroke()}
 ctx.restore()
 for(let p of S){
  if(p.high)continue
  let x=ox+p.x*factor,y=oy+p.y*factor
  ctx.beginPath();ctx.arc(x,y,zoom>1.8?6:4,0,7);ctx.fillStyle=shades[groups.indexOf(p.group)];ctx.fill()
  ctx.strokeStyle='#fff0c7';ctx.lineWidth=1.2;ctx.stroke()
  if(zoom>=14&&x>2&&x<w-4&&y>5&&y<h-4){
   const num=S.indexOf(p)+1;ctx.font='bold 11px Segoe UI';ctx.textAlign='left';ctx.lineWidth=3.5;ctx.strokeText(num,x+7,y-5);ctx.fillStyle='#153835';ctx.fillText(num,x+7,y-5)
  }
 }
 ctx.translate(ox+pos.x*factor,oy+pos.z*factor);ctx.rotate(yaw)
 path([[0,-15],[-8,10],[0,6],[8,10],[0,-15]]);ctx.fillStyle='#ab2616';ctx.fill();ctx.strokeStyle='white';ctx.lineWidth=2;ctx.stroke()
}
function toggleMap(){
 $('atlas').hidden=!$('atlas').hidden;held.clear()
 if(!$('atlas').hidden){document.exitPointerLock();$('help').hidden=true;plot()}
}
$('plan').onclick=$('closemap').onclick=toggleMap
$('local').onclick=()=>{
 if(zoom>1){center=[997,749];zoom=1}
 else{center=[pos.x,pos.z];zoom=innerWidth<680?17:23}
 plot()
}
$('oldmap').onclick=()=>{original=!original;$('oldmap').classList.toggle('on',original);plot()}
$('bounds').onclick=()=>{bounds=!bounds;$('bounds').classList.toggle('on',bounds);plot()}
$('bounds').classList.add('on')
function zoomAt(k,u=map.clientWidth*.5,v=map.clientHeight*.5){
 let p=Math.min(42,Math.max(1,zoom*k));if(p<1.015)p=1;let r=1-zoom/p
 center[0]+=(u-map.clientWidth*.5)*r/factor;center[1]+=(v-map.clientHeight*.5)*r/factor
 zoom=p;if(zoom===1)center=[997,749];plot()
}
$('zoomin').onclick=()=>zoomAt(1.65);$('zoomout').onclick=()=>zoomAt(1/1.65)
map.onwheel=e=>{e.preventDefault();zoomAt(e.deltaY<0?1.27:1/1.27,e.offsetX,e.offsetY)}
let drag=null
function mapSelect(e,move){
 let x=(e.offsetX-ox)/factor,y=(e.offsetY-oy)/factor
 let p=null,q=13/factor
 S.forEach((t,i)=>{let d=Math.hypot(t.x-x,t.y-y);if(!t.high&&d<q){p=i;q=d}})
 $('hint').textContent=p!=null?S[p].title+'  ·  kliknutím vstoupíte na místo':floorAt(x,y)==null?'Zvolte průchozí místo nebo barevný bod.':'Přejít do ulice   ·   '+Math.round(x)+' / '+Math.round(y)
 if(!move)return
 if(p!=null)jump(p)
 else if(floorAt(x,y)!=null){
  crossing=null;stopRoute();pos.set(x,floorAt(x,y),y);pitch=0;mode(false);toggleMap();$('where').textContent='Volná chůze';$('note').textContent='';$('district').textContent='Rilond'
 }
}
map.onpointerdown=e=>{map.setPointerCapture(e.pointerId);drag=[e.offsetX,e.offsetY,false]}
map.onpointermove=e=>{
 if(drag){let u=e.offsetX-drag[0],v=e.offsetY-drag[1];if(drag[2]||Math.hypot(u,v)>4){center[0]-=u/factor;center[1]-=v/factor;drag=[e.offsetX,e.offsetY,true];plot()}}
 else mapSelect(e,false)
}
map.onpointerup=e=>{if(drag&&!drag[2])mapSelect(e,true);drag=null}
function help(){$('help').hidden=!$('help').hidden;$('atlas').hidden=true;held.clear();document.exitPointerLock()}
$('ok').onclick=$('info').onclick=help
let head=null
canvas.onpointerdown=e=>{if(!flying){head=[e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId)}}
canvas.onpointerup=canvas.onpointercancel=()=>head=null
canvas.ondblclick=()=>{if(!flying)canvas.requestPointerLock()}
canvas.onpointermove=e=>{
 if(flying||!(document.pointerLockElement||head))return
 let dx=document.pointerLockElement?e.movementX:e.clientX-head[0],dy=document.pointerLockElement?e.movementY:e.clientY-head[1]
 if(head)head=[e.clientX,e.clientY];yaw+=dx*.004;pitch=Math.max(-1.43,Math.min(1.45,pitch-dy*.004))
}
for(const b of document.querySelectorAll('[data-code]')){
 b.onpointerdown=e=>{b.setPointerCapture(e.pointerId);held.add(b.dataset.code)}
 b.onpointerup=b.onpointercancel=()=>held.delete(b.dataset.code)
}
window.onkeydown=e=>{
 let k=e.code
 if(e.target.tagName==='SELECT'&&k!=='Escape')return
 if(k==='Escape'){$('atlas').hidden=$('help').hidden=true;return}
 if(!e.repeat&&k==='KeyM'){toggleMap();return}
 if(!e.repeat&&k==='KeyI'){help();return}
 if(!$('atlas').hidden||!$('help').hidden)return
 if(k.startsWith('Arrow'))e.preventDefault()
 held.add(k);if(e.repeat)return
 if(k==='KeyF')fly()
 if(k==='KeyH')document.body.classList.toggle('off')
 if(k==='KeyL')$('day').click()
 if(k==='KeyK')$('quality').click()
 if(k==='KeyV')$('fps').hidden=!$('fps').hidden
 if(k==='KeyP'){stopRoute();if(!flying)mode(true);orbit=!orbit}
 if(k==='KeyZ')$('sound').click()
 if(k==='KeyT')$('tour').click()
 if(k==='KeyR')pitch=0
 if(k==='KeyB')passage()
 if(k==='KeyO')jump(idx<98||idx+1>=S.length?98:idx+1)
 if(k==='BracketRight')jump(idx+1)
 if(k==='BracketLeft')jump(idx-1)
 if(k==='Home')jump(S.findIndex(t=>t.high))
}
window.onkeyup=e=>held.delete(e.code);window.onblur=()=>held.clear()
%%TOURS%%
%%LIFE%%
let crossing=null,mooring=0
const ferryParts=batches.filter(t=>t.mesh.name.startsWith("Přívoz •"))
for(const t of ferryParts)t.b[0][1].radius+=85
function boatAt(u,t=0){
 const x=510-50*u*u*(3-2*u),y=1373+47*u,r=Math.atan2(300*u*(1-u),47),h=.042*Math.sin(t*1.63)
 for(const {mesh,b} of ferryParts){
  b[0][0].makeRotationY(-r).setPosition(x,h,y)
  mesh.matrix.copy(b[0][0]);mesh.matrixWorldNeedsUpdate=true
 }
 return {x,y,r,h}
}
function nearPier(){
 if(flying||active)return -1
 if(Math.hypot(pos.x-510,pos.z-1360)<31)return 0
 if(Math.hypot(pos.x-460,pos.z-1434)<30||idx===25&&Math.hypot(pos.x-466,pos.z-1531)<24)return 1
 return -1
}
function offerFerry(){
 const side=nearPier()
 $('boat').hidden=!crossing&&side<0
 if(!crossing&&side>=0&&mooring!==side){mooring=side;refresh=true}
 const caption=crossing?'Zakončit plavbu':side===1?'Na Jezerní':'Na ostrov'
 if($('boat').dataset.label!==caption){$('boat').innerHTML='<b>B</b>'+caption;$('boat').dataset.label=caption}
}
function passage(){
 if(crossing){landBoat();return}
 const side=nearPier()
 if(side<0)return
 stopRoute();held.clear()
 crossing={side,t:0,turn:0};mooring=side;yaw=side?0:Math.PI;pitch=-.021
 $('where').textContent=side?'Zpět ke kolejím':'Přívoz k Laboratoři'
 $('district').textContent='Umělé jezero'
 $('note').textContent='Myší se můžete rozhlížet. Klávesou B přistanete dřív.'
 refresh=true;tickBoat(0)
}
function landBoat(){
 const side=1-crossing.side
 crossing=null;mooring=side;boatAt(side);jump(side?153:152);if(!side){yaw=0;pitch=.044}
}
function tickBoat(dt){
 const c=crossing;c.t+=dt/18
 if(c.t>=1){landBoat();return}
 let t=c.t*c.t*(3-2*c.t)
 const a=boatAt(c.side?1-t:t,performance.now()*.001)
 yaw+=a.r-c.turn;c.turn=a.r
 pos.set(a.x,.971+a.h,a.y)
}
$('boat').onclick=passage

const key=k=>+held.has(k)
function stepFrame(dt){
 offerFerry();if(crossing){tickBoat(dt);return}boatAt(mooring,performance.now()*.001)
 let u=(key('KeyW')||key('ArrowUp'))-(key('KeyS')||key('ArrowDown')),v=(key('KeyD')||key('ArrowRight'))-(key('KeyA')||key('ArrowLeft'))
 let speed=(key('ShiftLeft')||key('ShiftRight')?9:2.33)*dt/D.scale/Math.max(1,Math.hypot(u,v))
 if(active&&(u||v))stopRoute()
 if(active&&playing){gotoPoint(progress+dt*rate*2.35/D.scale);return}
 if(!flying){
  yaw+=(key('KeyE')-key('KeyQ'))*dt*1.68
  if(u||v)walk((u*Math.sin(yaw)+v*Math.cos(yaw))*speed,(-u*Math.cos(yaw)+v*Math.sin(yaw))*speed)
  if(!active&&Math.hypot(pos.x-S[idx].x,pos.z-S[idx].y)>17&&$('where').textContent!=='Volná chůze'){
   $('where').textContent='Volná chůze';$('district').textContent='Rilond';$('note').textContent='M   ·   plán města'
  }
 }else{
  if(orbit){let r=cam.position.clone().sub(control.target).applyAxisAngle(yAxis,dt*.061);cam.position.copy(control.target).add(r)}
  if(u||v){
   let f=cam.getWorldDirection(V());f.y=0;f.normalize()
   let r=f.clone().cross(yAxis).multiplyScalar(v).addScaledVector(f,u).multiplyScalar(23*speed)
   control.target.add(r);cam.position.add(r)
  }
  control.update()
 }
}
let then=performance.now()
function tick(time){
 let dt=Math.min(.09,(time-then)*.001);then=time
 if($('atlas').hidden&&$('help').hidden){
  stepFrame(dt)
  const moving=playing||crossing||orbit||head||held.has('KeyW')||held.has('KeyS')||held.has('KeyA')||held.has('KeyD')||held.has('KeyE')||held.has('KeyQ')||held.has('ArrowUp')||held.has('ArrowDown')
  if(moving)stayUntil=time+300
  const factor=quality===0&&innerWidth>960&&stayUntil>time?Math.max(.63,Math.min(.89,980/innerWidth)):1
  if(walkingScale!==factor){walkingScale=factor;renderer.setPixelRatio(baseRatio*factor)}
  draw(time);frames++
  if(time>lastSec+1000){fps=1000*frames/(time-lastSec);$('fps').textContent=fps.toFixed(1)+' fps · '+renderer.info.render.calls+' dávek';frames=0;lastSec=time}
 }
 requestAnimationFrame(tick)
}
window.onhashchange=()=>{
 const token=location.hash.match(/^#([tm])(\d+)$/),v=token?Number(token[2])-1:98
 if(token&&token[1]==='t'&&D.routes[v]){$('walks').value=String(v);startRoute()}
 else jump(S[v]?v:0,false)
}
resize();daytime();jump(0,false);onhashchange()
draw(0)
window.rilond={audit,jump,stepFrame,walk,held,draw,floorAt,spots:S,life:streetLife.state,state:()=>({plavba:!!crossing,molo:mooring,x:pos.x,y:pos.z,z:pos.y,eye:cam.position.y,yaw,pitch,flying,idx,quality,evening,gpu,fps,sound,audio:audioState?.ac.state||'',motion:anim.length,calls:renderer.info.render.calls,triangles:renderer.info.render.triangles})}
$('wait').hidden=true;requestAnimationFrame(tick)
})().catch(err=>{console.error(err);document.getElementById('status').textContent='Načtení se nezdařilo. Ověřte podporu WebGL 2. '+err.message})

