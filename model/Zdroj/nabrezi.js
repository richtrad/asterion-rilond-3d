// Pohyblivá výstroj a syntetická zvuková kulisa. Bez externích nahrávek.
const anim=[],rotor=new Matrix4()
for(const {mesh,b} of batches){
 const mill=mesh.name.startsWith('Kolo mlýna'),ship=/^Říční bárka|^Plachetnice/.test(mesh.name)
 if(!mill&&!ship)continue
 b.forEach(([a,sp],i)=>{if(ship)sp.radius+=.54;anim.push({mesh,a,base:a.clone(),mill,phi:i*2.557+sp.center.x*.19})})
}
function current(t){
 for(const {mesh,a,base,mill,phi} of anim){
  if(mill)a.copy(base).multiply(rotor.makeRotationZ(t*.42+phi))
  else{
   a.copy(base).multiply(rotor.makeRotationX(.019*Math.cos(phi+t*.71)+.011*Math.sin(phi*2.35+t*1.63)))
   a.elements[13]+=.098*Math.sin(t*.96+phi)
  }
  if(!mesh.isInstancedMesh){mesh.matrix.copy(a);mesh.matrixWorldNeedsUpdate=true}
 }
}
let audioState=null
function sources(){
 const ac=new window.AudioContext(),master=ac.createGain(),zones=[]
 master.gain.value=0;master.connect(ac.destination)
 const buffer=ac.createBuffer(1,ac.sampleRate*5,ac.sampleRate),data=buffer.getChannelData(0)
 for(let i=0;i<data.length;i++)data[i]=Math.random()*2-1
 function zone(x,y,r,frequency,gain,q=1.28){
  const node=ac.createBufferSource(),bp=ac.createBiquadFilter(),amp=ac.createGain(),pan=ac.createStereoPanner()
  node.buffer=buffer;node.loop=true;node.playbackRate.value=.83+Math.random()*.32
  bp.type='bandpass';bp.frequency.value=frequency;bp.Q.value=q;amp.gain.value=0
  node.connect(bp).connect(amp).connect(pan).connect(master);node.start(0,Math.random()*3)
  zones.push({x,y,r,amp,pan,gain})
 }
 for(const [x,y] of [[558,1058],[451,1059],[693,1068],[791,647],[1110,1260],[753,1169],[1055,893]]){
  zone(x,y,38,2356,.14);zone(x,y,32,985,.115)
 }
 for(const [x,y] of [[871,209],[783,237],[1324,613],[710,217],[1341,1455],[1227,867],[509,1351],[466,1526],[370,375],[410,246],[290,425]]){
  zone(x,y,159,456,.134,.69);zone(x,y,74,2012,.05,.97)
 }
 for(const [x,y] of [[773,537],[927,566],[853,657],[1169,971],[543,1084],[650,575]])zone(x,y,86,362,.14,1.05)
 let last=0,bells=0,steps=0,px=0,py=0
 zone(932,1354,91,493,.131,3.8);zone(904,1405,72,177,.106,4.7)
 zone(502,1396,86,138,.219,1.42);zone(465,1430,76,687,.115)
 let birdTime=0
 function note(hz,gain,len,delay=0){
  let osc=ac.createOscillator(),amp=ac.createGain(),now=ac.currentTime+delay
  osc.frequency.value=hz;amp.gain.setValueAtTime(0,now);amp.gain.linearRampToValueAtTime(gain,now+.009)
  amp.gain.exponentialRampToValueAtTime(.00001,now+len);osc.connect(amp).connect(master)
  osc.start(now);osc.stop(now+len+.02)
 }
 function update(){
  if(!sound||ac.currentTime-last<.057)return
  const t=ac.currentTime;last=t
  for(const z of zones){
   const dx=z.x-pos.x,dy=z.y-pos.z,d=Math.hypot(dx,dy)
   const w=Math.max(0,1-d/z.r)
   z.amp.gain.setTargetAtTime(flying?0:z.gain*w*w*(.83+.14*Math.sin(t*1.6+z.y)),t,.15)
   if(w>0)z.pan.pan.setTargetAtTime(.87*(dx*Math.cos(yaw)+dy*Math.sin(yaw))/(d+1),t,.084)
  }
  const delta=Math.hypot(pos.x-px,pos.z-py);px=pos.x;py=pos.z
  if(flying)return
  if(t>bells){
   let d=Math.min(Math.hypot(pos.x-596,pos.z-936),Math.hypot(pos.x-650,pos.z-1069),Math.hypot(pos.x-1110,pos.z-1256))
   let mill=Math.min(Math.hypot(pos.x-370,pos.z-374),Math.hypot(pos.x-410,pos.z-248),Math.hypot(pos.x-290,pos.z-425))
   if(d<112){
    for(let i of [1,2.01,2.76,4.14,5.43])note(278*i,.093*(1-d/112)/i,4.8/i)
    bells=t+13+Math.random()*6
   }else if(mill<47){
    note(103,.122*(1-mill/47),.26);note(196,.064*(1-mill/47),.19,.042);bells=t+.743
   }else if(Math.hypot(pos.x-950,pos.z-801)<65){
    note(620,.038,1.2);note(1461,.026,.64);note(2985,.025,.5);bells=t+.7+Math.random()*2
   }else bells=t+.6
  }
  if(t>birdTime){
   const wind=Math.hypot(pos.x-930,pos.z-1360)
   if(wind<98){
    const freq=2190+Math.random()*391,amp=.022*(1-wind/98)
    note(freq,amp,.09);note(freq*1.13,amp*.7,.138,.049);note(freq*.93,amp*.61,.096,.164)
   }
   birdTime=t+1.6+Math.random()*5.4
  }
  if(crossing){steps=0;return}
  if(delta<4.2&&delta>0)steps+=delta
  if(steps>1.01){
   const plank=(pos.x<915&&pos.z<314||pos.x>1290&&pos.z>1400||pos.y>24.19&&pos.x<1003&&pos.z>1393||pos.x>434&&pos.x<516&&pos.z>1318&&pos.z<1453)
   note(plank?149:97,.083,.125);note(plank?294:187,.027,.077,.025);steps=0
  }
 }
 return {ac,master,update}
}
let sound=false
$('sound').onclick=async()=>{
 if(!audioState)audioState=sources()
 const {ac,master}=audioState
 await ac.resume();sound=!sound
 master.gain.setTargetAtTime(sound?.42:0,ac.currentTime,.088)
 $('sound').classList.toggle('on',sound);$('sound').setAttribute('aria-pressed',String(sound))
}
document.addEventListener('visibilitychange',()=>{
 if(audioState)audioState.master.gain.setTargetAtTime(sound&&!document.hidden?.42:0,audioState.ac.currentTime,.055)
})
