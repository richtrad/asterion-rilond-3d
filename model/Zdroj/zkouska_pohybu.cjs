const fs=require('fs'),get=n=>fs.readFileSync(n,'utf8'),js=get('Zdroj/chuze.js'),tr=get('Zdroj/trasy.js')
const D=JSON.parse(get('tmp/data.json')),H=fs.readFileSync('tmp/vysky.bin'),A=new Int16Array(H.buffer,H.byteOffset,H.byteLength/2)
const [sx,sy,step,nx,ny]=D.land
global.document={createElement:()=>({getContext:()=>({createRadialGradient:()=>({addColorStop(){}}),fillRect(){}})})}
const lib=get('Zdroj/vendor/three.module.js').split('\nexport { ')[0]
const before=`
const V=(x,y,z)=>new Vector3(x,y,z),town=new Scene(),cam=new PerspectiveCamera(),pos=V(800,6,1004),surface=new MeshBasicMaterial()
const batches=Object.entries(D.objects).filter(([n])=>n.startsWith("Ulice • postava")).map(([name,[limit,parts]])=>{let mesh=new Mesh(new BoxGeometry(),surface);mesh.name=name;return {l:1,mesh}})
`
const after=`
for(let j of [166,167,168,4,0,85,149]){let point=D.spots[j];pos.set(point.x,point.z,point.y);cam.position.copy(pos);let orig=streetLife.state();for(let x=0;x<89;x++)streetLife.update(x*.051);let e=streetLife.state();console.log(j+1,e.people,e.visible,e.birds,e.offsets.filter((a,b)=>a!=orig.offsets[b]).length)}
console.log("Mimo",D.spots.filter(p=>!p.high&&floorAt(p.x,p.y)===null).map(p=>p.title),"Rozdíl",Math.max(...D.spots.filter(p=>!p.high).map(p=>Math.abs(p.z-floorAt(p.x,p.y))))*D.scale)
console.log("Kolize",audit().filter(x=>x.errors).map(q=>q.name),"Vzorky",audit().reduce((a,b)=>a+b.cnt,0))
`
eval(lib+'\n'+before+js.slice(js.indexOf('const grid'),js.indexOf('let pos='))+tr.slice(tr.indexOf('const interpolate'),tr.indexOf('function sample'))+tr.slice(tr.indexOf('function audit()'))+'\n'+get('Zdroj/zivot.js')+'\n'+after)
