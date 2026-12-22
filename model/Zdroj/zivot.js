// Vzduch nad Konventem, nosiči a hlídky. Vše vzniká z prostorových sítí.
const streetLife=(()=>{
 const tau=Math.PI*2,parties=[],flocks=[],motes=[]
 const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(n,b))
 function tint(g,arr){
  const n=g.getAttribute('position').count,a=new Uint8Array(4*n)
  for(let i=0;i<n;++i)a.set(arr,i*4)
  g.setAttribute('pigment',new BufferAttribute(a,4,true))
  return g
 }
 function parcel(human){
  function box(x,y,z,w,h,d,m){
   let g=tint(new BoxGeometry(w,h,d),D.palette[m])
   const o=new Mesh(g,surface);o.position.set(x,y,z);human.add(o)
  }
  box(0,1.21,-.343,.497,.626,.333,'drevo2')
  for(let i of [-1,1]){
   box(.152*i,1.21,-.345,.061,.649,.359,'drevo0')
   box(.151*i,1.393,.014,.036,.133,.411,'drevo0')
   box(0,1.21+i*.218,-.35,.512,.04,.371,'kov2')
  }
 }
 for(const [j,id,phase,pack] of [[0,0,.37,0],[4,2,.63,1],[5,4,.85,1],[7,6,.29,1],[9,8,.28,0],[10,10,.5,0],[29,12,.44,1],[32,14,.34,0],[33,16,.48,1],[35,18,.59,0],[36,4,.54,0],[37,12,.34,1]]){
  const r=D.routes[j]
  if(!r)continue
  const source=batches.find(q=>q.l===1&&q.mesh.name==='Ulice • postava '+String(id).padStart(2,'0'))
  if(!source)continue
  const g=source.mesh.geometry.clone(),weights=g.attributes.position
  const original=weights.array.slice(),walker=new Mesh(g,surface)
  walker.name='Pěší • '+r.name;walker.receiveShadow=true;walker.frustumCulled=false;town.add(walker)
  if(pack)parcel(walker)
  const distances=[0]
  for(let k=1;k<r.xy.length;++k)distances.push(distances[k-1]+Math.hypot(r.xy[k][0]-r.xy[k-1][0],r.xy[k][1]-r.xy[k-1][1]))
  const total=distances.at(-1),start=Math.max(0,Math.min(total-21,total*phase-14)),len=Math.min(48,total-start)
  const sample=u=>{
   const dist=start+clamp(u,0,len)
   let k=Math.max(1,distances.findIndex(x=>x>=dist))
   const v=(dist-distances[k-1])/Math.max(.00001,distances[k]-distances[k-1])
   return [(1-v)*r.xy[k-1][0]+v*r.xy[k][0],(1-v)*r.xy[k-1][1]+v*r.xy[k][1]]
  }
  parties.push({walker,weights,original,sample,len,offset:phase*len,pace:1.28+.12*Math.sin(id),dir:1,step:0,turn:0,pack,j})
 }
 function people(dt){
  for(const p of parties){
   const {walker,weights,original,sample,len,dir}=p
   const [x0,y0]=sample(p.offset)
   const z=floorAt(x0,y0)
   if(z===null||Math.hypot(x0-cam.position.x,y0-cam.position.z)>175||Math.abs(cam.position.y-z)>95){walker.visible=false;continue}
   walker.visible=true
   let [ax,ay]=sample(p.offset-.68),[bx,by]=sample(p.offset+.68)
   let angle=Math.atan2(dir*(bx-ax),dir*(by-ay)),speed=p.pace
   const dist=Math.hypot(x0-pos.x,y0-pos.z)
   if(p.turn>0){
    p.turn=Math.max(0,p.turn-dt)
    angle+=Math.PI*clamp(1.48-p.turn*1.76)
    speed=0;if(!p.turn)p.dir=-dir
   }
   let x=x0,y=y0
   let aside=clamp((4.3-dist)*.49)*1.21
   for(const a of [aside,-aside,.38,-.38,0]){
    const u=x0+a*Math.cos(angle),v=y0-a*Math.sin(angle),h=floorAt(u,v)
    if(h!==null&&Math.abs(z-h)<.21){x=u;y=v;break}
   }
   if(dist<1.38&&Math.hypot(x-pos.x,y-pos.z)<1.17)speed=0
   p.offset=clamp(p.offset+dir*dt*speed,0,len);p.step+=speed*dt*4.32
   if((p.offset<=0||p.offset>=len)&&!p.turn&&speed>0)p.turn=1.38
   const swing=Math.sin(p.step)*speed/p.pace,bob=.026*Math.abs(swing)
   walker.position.set(x,floorAt(x,y)+.081+bob,y);walker.rotation.y=angle
   if(Math.hypot(x-cam.position.x,y-cam.position.z)>46)continue
   const a=weights.array
   for(let k=0;k<a.length;k+=3){
    const u=original[k],h=original[k+1],v=original[k+2],sign=u>0?1:-1
    const leg=h<.6||h<.88&&Math.abs(u)<.17
    const arm=h>.77&&h<1.4&&Math.abs(u)>.218
    const theta=leg?sign*swing*.36:arm?-sign*swing*(p.pack?.17:.37):0
    const pivot=leg?.86:1.37
    a[k+2]=v*Math.cos(theta)-(h-pivot)*Math.sin(theta)
    a[k+1]=pivot+(h-pivot)*Math.cos(theta)+v*Math.sin(theta)
    if(leg&&h<.42)a[k+1]+=clamp((.42-h)*2.65)*Math.max(0,sign*Math.cos(p.step))*.084*speed
   }
   weights.needsUpdate=true
  }
 }
 // Dvojí zdvih křídla, krátké plachtění, náklon v obratu.
 for(const [x,z,h,reach,count] of [[930,1362,49,26,13],[914,1393,38,10,5],[1444,1074,57,38,7],[834,246,19,49,11]]){
  const root=new Group();town.add(root);const birds=[]
  for(let i=0;i<count;i++){
   const posAttr=new BufferAttribute(new Float32Array(14*3),3),g=new BufferGeometry()
   g.setAttribute('position',posAttr)
   g.setIndex([0,2,1,1,2,3,2,4,3,1,3,5,0,1,6,6,1,7,7,1,8,7,8,9,0,10,2,10,11,2,11,12,2,11,13,12])
   const m=new Mesh(g,new MeshBasicMaterial({color:i%3===0?0x65594d:0x322c2e,side:DoubleSide}))
   m.frustumCulled=false;root.add(m);birds.push({m,posAttr})
  }
  flocks.push({x,z,h,reach,root,birds})
 }
 function flight(t){
  for(const {x,z,h,reach,root,birds} of flocks){
   root.visible=cam.position.distanceTo(V(x,h,z))<360
   if(!root.visible)continue
   for(let i=0;i<birds.length;i++){
    const {m,posAttr:g}=birds[i]
    const r=reach*(.64+.35*Math.abs(Math.sin(i*1.54))),a=t*(6+i%3)/r+i*2.39
    m.position.set(x+Math.cos(a)*r,h+2.5*Math.sin(.63*a+i)+i%4,z+Math.sin(a)*r*.8)
    m.rotation.set(.14*Math.cos(a*2),Math.atan2(-Math.sin(a),.8*Math.cos(a)),.28+.14*Math.sin(a*2),'YXZ')
    const p=t*29+i*4.64,b=Math.sin(p)*clamp(.43+.97*Math.sin(t*1.13+i))+.15
    g.setXYZ(0,0,0,.204);g.setXYZ(1,-.054,-.032,-.067);g.setXYZ(2,.054,-.032,-.067)
    g.setXYZ(3,0,.009,-.15);g.setXYZ(4,.113,.01,-.323);g.setXYZ(5,-.113,.01,-.323)
    for(let n=0;n<2;n++){
     let k=n?1:-1,j=6+n*4
     g.setXYZ(j,.215*k,.147*b,.074);g.setXYZ(j+1,.351*k,.183*b,.058)
     g.setXYZ(j+2,.273*k,.138*b,-.117);g.setXYZ(j+3,.52*k*(1-.18*b*b),.33*b-.036*Math.cos(p),-.146)
    }
    g.needsUpdate=true
   }
  }
 }
 // Opar lázní a prach pod proraženou střechou.
 let c=document.createElement('canvas');c.width=c.height=64
 let ctx=c.getContext('2d'),grad=ctx.createRadialGradient(32,32,1,32,32,32)
 for(const [k,v] of [[0,1],[.5,.36],[1,0]])grad.addColorStop(k,'rgba(255,255,255,'+v+')')
 ctx.fillStyle=grad;ctx.fillRect(0,0,64,64)
 let sprite=new CanvasTexture(c)
 for(let [x,z,y,vapor] of [[1055,883,6.54,1],[1055,902,6.54,1],[940,1420,24,0],[899,1335,24,0]]){
  const g=new BufferGeometry(),num=vapor?66:175,p=new BufferAttribute(new Float32Array(num*3),3)
  g.setAttribute('position',p)
  const mat=new PointsMaterial({map:sprite,color:vapor?0xf8ffff:0xffe6a3,size:vapor?2.45:.037,transparent:true,opacity:vapor?.119:.52,depthWrite:false,blending:vapor?NormalBlending:AdditiveBlending})
  let o=new Points(g,mat);o.position.set(x,y,z);o.frustumCulled=false;town.add(o)
  motes.push({o,vapor,p,num})
 }
 function clouds(t){
  for(const {o,vapor,p,num} of motes){
   o.visible=o.position.distanceTo(cam.position)<(vapor?53:27)
   if(!o.visible)continue
   for(let i=0;i<num;i++){
    const a=6.28*i/num,s=t*(.35+.022*(i%9)),h=(s*.154+i*.618)%1
    p.setXYZ(i,Math.sin(i*2.13)*(vapor?7:4)+.48*Math.sin(s+a),.06+h*(vapor?1.95:7.8),Math.cos(i*7.42)*3.76+.586*Math.cos(s+.46*a))
   }
   p.needsUpdate=true
  }
 }
 let last=0
 return {update(t){let dt=Math.max(0,Math.min(.08,t-last));last=t;people(dt);flight(t);clouds(t)},state:()=>({people:parties.length,visible:parties.filter(p=>p.walker.visible).length,birds:flocks.reduce((n,f)=>n+f.birds.length,0),smoke:motes.length,offsets:parties.map(q=>q.offset)})}
})()
