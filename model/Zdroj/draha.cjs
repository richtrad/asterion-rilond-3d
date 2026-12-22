// Ověření volné chůze a nezávislé geometrické protnutí dráhy očí s trojúhelníky.
// Test využívá hodnoty skutečné scény před časovou animací, ve všech úrovních detailů.
const fs=require('fs'),read=p=>fs.readFileSync(p,'utf8'),js=read('Zdroj/chuze.js')
const D=JSON.parse(read('tmp/data.json')),H=fs.readFileSync('tmp/vysky.bin'),A=new Int16Array(H.buffer,H.byteOffset,H.byteLength/2)
const [sx,sy,step,nx,ny]=D.land,buf=fs.readFileSync('tmp/geo.bin')
let pos={x:0,y:0,z:0}
const {floorAt,walk}=eval('(()=>{'+js.slice(js.indexOf('const grid'),js.indexOf('let pos='))+js.slice(js.indexOf('function walk('),js.indexOf('function look('))+';return {floorAt,walk}})()')
const bins=new Map(),tests=[],eye=1.69/D.scale
function cell(x,y){return (x<<14)+y}
function push(q){
 for(let i=Math.floor(q.x0*.5);i<=q.x1*.5;i++)for(let j=Math.floor(q.z0*.5);j<=q.z1*.5;j++){
 let t=cell(i,j);if(!bins.has(t))bins.set(t,[]);bins.get(t).push(q)}
}
for(const [r,a] of D.routes.entries()){
 const tst={id:r+1,trasa:a.name,kroku:0,nejvetsiOdchylkaM:0,pruseciky:[]};tests.push(tst)
 for(let sign of [1,-1]){
 let path=sign===1?a.xy:a.xy.slice().reverse(),[x,z]=path[0],y=floorAt(x,z)
 pos.x=x;pos.y=y;pos.z=z
 let t=0
 for(let i=1;i<path.length;i++){
 let [p,q]=path[i-1],[u,v]=path[i],n=Math.ceil(Math.hypot(u-p,v-q)/.14)
 for(let j=1;j<=n;j++){
 let X=p+(u-p)*j/n,Z=q+(v-q)*j/n,Y=floorAt(X,Z)
 if(Y==null)throw Error('Mimo povrch '+(r+1))
 walk(X-x,Z-z);tst.kroku++;tst.nejvetsiOdchylkaM=Math.max(tst.nejvetsiOdchylkaM,D.scale*Math.hypot(pos.x-X,pos.y-Y,pos.z-Z))
 if(sign==1)push({r,i,x,y:y+eye,z,dx:X-x,dy:Y-y,dz:Z-z,t,x0:Math.min(x,X),x1:Math.max(x,X),y0:Math.min(y,Y)+eye,y1:Math.max(y,Y)+eye,z0:Math.min(z,Z),z1:Math.max(z,Z)})
 t+=Math.hypot(X-x,Z-z)*D.scale;x=X;y=Y;z=Z
 }
 }
 }
}
function check(v,f,name,group){
 let hits=0
 for(let k=0;k<f.length;k+=3){
 let i=f[k]*3,j=f[k+1]*3,l=f[k+2]*3,ax=v[i],ay=v[i+1],az=v[i+2],bx=v[j],by=v[j+1],bz=v[j+2],cx=v[l],cy=v[l+1],cz=v[l+2]
 let xmin=Math.min(ax,bx,cx),xmax=Math.max(ax,bx,cx),zmin=Math.min(az,bz,cz),zmax=Math.max(az,bz,cz),ymin=Math.min(ay,by,cy),ymax=Math.max(ay,by,cy)
 if(ymax<2.5||ymin>60)continue
 for(let m=Math.floor(xmin*.5);m<=xmax*.5;m++)for(let n=Math.floor(zmin*.5);n<=zmax*.5;n++){
 let arr=bins.get(cell(m,n));if(!arr)continue
 for(let g of arr){
 if(g.x1<xmin||g.x0>xmax||g.z1<zmin||g.z0>zmax||g.y0>ymax||g.y1<ymin)continue
 let ux=bx-ax,uy=by-ay,uz=bz-az,vx=cx-ax,vy=cy-ay,vz=cz-az
 let px=g.dy*vz-g.dz*vy,py=g.dz*vx-g.dx*vz,pz=g.dx*vy-g.dy*vx,det=ux*px+uy*py+uz*pz
 if(Math.abs(det)<1e-10)continue
 let tx=g.x-ax,ty=g.y-ay,tz=g.z-az,a=(tx*px+ty*py+tz*pz)/det
 if(a<0||a>1)continue
 let qx=ty*uz-tz*uy,qy=tz*ux-tx*uz,qz=tx*uy-ty*ux,b=(g.dx*qx+g.dy*qy+g.dz*qz)/det
 if(b<0||a+b>1)continue
 let c=(vx*qx+vy*qy+vz*qz)/det;if(c<0||c>1)continue
 let x=g.x+c*g.dx,y=g.z+c*g.dz,r=tests[g.r].pruseciky
 if(r.some(o=>o.objekt==name&&Math.hypot(o.x-x,o.y-y)<.3))continue
 r.push({objekt:name,kolekce:group,usek:g.i,x:+x.toFixed(3),y:+y.toFixed(3),metry:+(g.t+c*Math.hypot(g.dx,g.dz)*D.scale).toFixed(2)})
 }
 }
 }
}
let tr=0
for(let [name,list] of Object.entries(D.inst)){
 const [,parts]=D.objects[name]
 for(let part of parts){if(!part)continue
 let [a,b,c,n,m]=part
 let v=new Float32Array(buf.buffer,buf.byteOffset+a,n*3),f=new Uint32Array(buf.buffer,buf.byteOffset+c,m),u=new Float64Array(v.length)
 for(let [x,z,y,t,w,d,h,group]of list){
 const ca=Math.cos(t),sa=Math.sin(t)
 for(let j=0;j<v.length;j+=3){let X=v[j]*w,Z=v[j+2]*d;u[j]=x+ca*X-sa*Z;u[j+1]=y+h*v[j+1];u[j+2]=z+sa*X+ca*Z}
 check(u,f,name,group);tr+=m/3
 }
 }
}
for(let t of tests){t.pruseciky.sort((a,b)=>a.metry-b.metry);if(t.pruseciky.length||t.nejvetsiOdchylkaM>1e-4)console.log(t.id,t.nejvetsiOdchylkaM.toFixed(3),t.pruseciky.length,t.pruseciky.map(p=>p.objekt+' č.'+p.usek+' '+p.x+' '+p.y).slice(0,8))}
const o={vyskaOciM:1.69,trojuhelniky:tr,kroku:tests.reduce((a,t)=>a+t.kroku,0),trasy:tests}
console.log(tr,o.kroku,Math.max(...tests.map(t=>t.nejvetsiOdchylkaM)))
fs.writeFileSync('Kontrola/Draha-oci.json',JSON.stringify(o,null,2))

