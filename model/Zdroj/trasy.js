let active=null,progress=0,playing=false,rate=1
const lengths=r=>{let s=[0];for(let i=1;i<r.length;i++)s.push(s[i-1]+Math.hypot(r[i][0]-r[i-1][0],r[i][1]-r[i-1][1]));return s}
const interpolate=(p,a,b)=>a+(b-a)*p
function sample(t){
 let i=active.ds.findIndex(v=>v>=t);if(i===0)return active.xy[0];if(i<0)return active.xy.at(-1)
 let ap=active.ds[i-1],aq=active.ds[i];return active.xy[i].map((v,j)=>interpolate((t-ap)/(aq-ap),active.xy[i-1][j],v))
}
function gotoPoint(t){
 progress=Math.max(0,Math.min(t,active.total))
 let [x,y]=sample(progress),[u,v]=sample(progress+3.1),[a,b]=sample(progress-.62)
 let z=floorAt(x,y)
 if(z===null){stopRoute();return}
 pos.set(x,z,y);yaw=Math.atan2(u-a,b-v);pitch=.049
 $('seek').value=progress/active.total*1000
 $('meter').textContent=Math.round(progress*D.scale)+' m   /   '+Math.round(active.length)+' m'
 if(progress>=active.total-.001){playing=false;$('play').textContent='Znovu'}
}
function stopRoute(){
 active=null;playing=false;$('track').hidden=true
}
function startRoute(){
 if(crossing)landBoat()
 let route=D.routes[+$('walks').value]
 jump(route.stops[0]-1)
 active=route;active.ds=lengths(active.xy);active.total=active.ds.at(-1)
 $('track').hidden=false;$('play').textContent='Jít'
 $('where').textContent=active.name;$('district').textContent='Pěší trasa';$('note').textContent=''
 gotoPoint(0)
}
D.routes.forEach((r,j)=>$('walks').append(new Option(r.name,j)))
$('tour').onclick=()=>active?stopRoute():startRoute()
$('walks').onchange=()=>{startRoute();$('walks').blur()}
$('play').onclick=()=>{if(progress>=active.total-.001)gotoPoint(0);playing=!playing;$('play').textContent=playing?'Pauza':'Jít'}
$('seek').oninput=e=>{gotoPoint(active.total*+e.target.value/1000);refresh=true}
$('rate').onclick=()=>{rate=rate===1?2:rate===2?5:1;$('rate').textContent='× '+rate}
$('stop').onclick=stopRoute
function audit(){
 return D.routes.map(r=>{
  let cnt=0,errors=0,maxStep=0,z0=null,bad=null
  for(let i=1;i<r.xy.length;++i){
   let [a,b]=r.xy[i-1],[u,v]=r.xy[i],n=Math.ceil(Math.hypot(u-a,v-b)/.14)
   for(let j=0;j<=n;j++){
    let x=interpolate(j/n,a,u),y=interpolate(j/n,b,v),z=floorAt(x,y);cnt++
    if(z===null||z0!==null&&Math.abs(z-z0)>.42){errors++;if(!bad)bad={x,y,z,z0}}
    if(z!==null&&z0!==null)maxStep=Math.max(maxStep,Math.abs(z-z0))
    z0=z
   }
  }
  return {name:r.name,length:r.length,cnt,maxStep,errors,bad}
 })
}
