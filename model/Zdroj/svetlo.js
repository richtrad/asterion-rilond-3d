const puff=async str=>{
 if(Uint8Array.fromBase64)return new Response(new Blob([Uint8Array.fromBase64(str)]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()
 const str0=atob(str),b=new Uint8Array(str0.length)
 for(let j=0;j<b.length;j++)b[j]=str0.charCodeAt(j)
 return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
}
const renderer=new WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance',alpha:false,preserveDrawingBuffer:false})
const gl=renderer.getContext(),infoGL=gl.getExtension('WEBGL_debug_renderer_info')
const gpu=infoGL?gl.getParameter(infoGL.UNMASKED_RENDERER_WEBGL):''
const slow=/swiftshader|llvmpipe|basic render/i.test(gpu),lite=innerWidth<700||slow||/Intel/i.test(gpu),high=new URLSearchParams(location.search).has('hq')
renderer.outputEncoding=sRGBEncoding;renderer.setPixelRatio(Math.min(window.devicePixelRatio, lite?1.15:1.75))
renderer.setSize(innerWidth,innerHeight,false)
renderer.shadowMap.enabled=true;renderer.shadowMap.type=PCFSoftShadowMap;renderer.shadowMap.autoUpdate=false
const town=new Scene(),cam=new PerspectiveCamera(50,innerWidth/innerHeight,.4,14200)
const control=new OrbitControls(cam,canvas);control.maxPolarAngle=Math.PI*.49995;control.minDistance=2;control.maxDistance=6200;control.enableDamping=false;control.screenSpacePanning=false;control.zoomSpeed=1.1;control.panSpeed=.99
town.background=new Color(0xc9e4e6);town.fog=new FogExp2(0xd5e3de,.00063)
const sun=new DirectionalLight(0xffe7c7,1.28),ambi=new HemisphereLight(0xd8eaff,0xf5c7a6,.68)
town.add(sun,sun.target,ambi);sun.castShadow=true;sun.shadow.mapSize.setScalar((lite&&!high)?2048:4096);sun.shadow.bias=-.0001;sun.shadow.normalBias=.067;sun.shadow.radius=1.8
let evening=false,clock={value:0},dark={value:0},sunAxis=V(-.79,.84,.34).normalize(),shadowPos=V(0,-100,0),disabled=false
const sky=new Mesh(new SphereGeometry(6210,48,28),new ShaderMaterial({side:BackSide,depthWrite:false,uniforms:{dir:{value:sunAxis},mood:dark},vertexShader:`
varying vec3 world;
void main(){world=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
fragmentShader:`varying vec3 world;uniform vec3 dir;uniform float mood;
float hsh(vec2 p){p=fract(p*vec2(.1031,.11369)); p+=dot(p,p.yx+19.19);return fract((p.x+p.y)*p.x);}
float nv(vec2 p){vec2 b=floor(p),t=fract(p);t=t*t*(3.-2.*t);return mix(mix(hsh(b),hsh(b+vec2(1,0)),t.x),mix(hsh(b+vec2(0,1)),hsh(b+1.),t.x),t.y);}
void main(){
vec3 d=normalize(world);float a=clamp(d.y,0.,1.);float l=max(dot(d,dir),0.);
vec3 c=mix(mix(vec3(.77,.85,.85),vec3(.107,.416,.72),pow(a,.52)),mix(vec3(1.,.51,.245),vec3(.092,.13,.32),pow(a,.58)),mood);
vec2 p=d.xz/(max(a,.025)+.022)*2.1;
float cloud=smoothstep(.57,.82,.59*nv(p)+.23*nv(2.85*p)+.14*nv(6.*p)+.04*nv(13.*p))*smoothstep(.02,.24,a);
c=mix(mix(vec3(.668,.769,.731),vec3(.817,.46,.295),mood),c,smoothstep(.03,.25,a));
 c=mix(c,mix(vec3(1.,.992,.949),vec3(1.,.66,.47),mood),.68*cloud);
c+=vec3(1.,.75,.41)*(.10*pow(l,6.)+.33*pow(l,40.)+2.*pow(l,950.)+1.6*smoothstep(.99965,.99987,l));
gl_FragColor=vec4(c,1.);
#include <encodings_fragment>
}`}))
sky.frustumCulled=false;sky.renderOrder=2;town.add(sky)
const targetR=new WebGLRenderTarget(high?1536:lite?768:1024,high?956:lite?468:640,{minFilter:LinearFilter,magFilter:LinearFilter})
const reflectCam=cam.clone(),refMat=new Matrix4()
const ripple=new ShaderMaterial({side:DoubleSide,uniforms:{uvMat:{value:refMat},sunPosition:{value:sunAxis},rt:{value:targetR.texture},t:clock,mood:dark,farFog:{value:town.fog.color},mist:{value:.00046}},vertexShader:`
varying vec4 vuv;varying vec3 wp;uniform mat4 uvMat;
void main(){wp=position;vuv=uvMat*vec4(position,1.); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}
`,fragmentShader:`
uniform sampler2D rt;uniform float t,mood,mist;uniform vec3 sunPosition,farFog; varying vec4 vuv;varying vec3 wp;
float ns(vec2 uv){vec2 p=fract(uv*vec2(123.4,345.65));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float no(vec2 p){vec2 b=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ns(b),ns(b+vec2(1,0)),f.x),mix(ns(b+vec2(0,1)),ns(b+1.),f.x),f.y);}
void main(){
vec3 v=normalize(cameraPosition-wp);float dist=distance(cameraPosition,wp);
vec2 p=wp.xz*vec2(.24,.53);
float a=no(p+vec2(t*.3,t*.24))-.5,b=no(2.82*p.yx+vec2(-.49*t,t*.21))-.5;
float w=sin(.44*wp.z+a*2.7+t*.74)+sin(.78*wp.x+b*2.35-t*.66);
float m=no(p*.14-.08*t);
vec2 uv=vuv.xy/vuv.w*.5+.5+vec2(b*.011+w*.0014,a*.028+w*.004);
vec3 r=texture2D(rt,clamp(uv,.002,.998)).rgb;
vec3 normal=normalize(vec3(a*.19+b*.16+.04*w,1.,b*.24+.05*w));
float f=pow(1.-clamp(dot(v,normal),.0,1.),3.);
float s=max(dot(reflect(-sunPosition,normal),v),0.);
vec3 base=mix(vec3(.026,.245,.262),vec3(.092,.539,.48),m*.76+.18*a+.095*b);
base=mix(base,vec3(.06,.172,.21),.55*mood);
vec3 c=mix(base,r,clamp(.24+f*.79-.1*v.y,.08,.91));
c+=vec3(1.,.78,.44)*(pow(s,84.)*.52+pow(s,420.)*2.32);
c+=vec3(.72,.94,.87)*.18*smoothstep(.58,.8,a+.52*b)*max(0.,1.-dist*.00075);
c=mix(c,farFog,1.-exp(-dist*dist*mist*mist));
gl_FragColor=vec4(c,1.);
#include <encodings_fragment>
}`})
const surface=new MeshPhongMaterial({side:DoubleSide,shininess:27,specular:0x57524b})
surface.shadowSide=DoubleSide
surface.onBeforeCompile=shader=>{
 shader.uniforms.lightDir={value:sunAxis}
 shader.uniforms.twilight=dark;shader.uniforms.contactMap={value:contact}
 shader.vertexShader='attribute vec4 hallSize; varying vec4 roomDims; attribute vec4 pigment; attribute float curved; varying vec4 coat; varying vec3 wp; varying float smoothFlag; varying vec3 lp;\n'+shader.vertexShader.replace('#include <project_vertex>',`
  roomDims=hallSize;coat=pigment;smoothFlag=curved;lp=position;
  vec4 ps=vec4(transformed,1.);
  #ifdef USE_INSTANCING
   ps=instanceMatrix*ps;
  #endif
  wp=(modelMatrix*ps).xyz;
  #include <project_vertex>`)
 shader.fragmentShader=`
 varying vec4 roomDims; varying vec4 coat;varying vec3 wp;varying float smoothFlag;varying vec3 lp;
 uniform vec3 lightDir;uniform float twilight;uniform sampler2D contactMap;
 float rnd(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
 float grain(vec2 p){vec2 b=floor(p),t=fract(p);t=t*t*(3.-2.*t);return mix(mix(rnd(b),rnd(b+vec2(1.,0.)),t.x),mix(rnd(b+vec2(0.,1.)),rnd(b+vec2(1.)),t.x),t.y);}
 float stoneScale(vec2 p,float width,float fade){
   p.x+=.5*mod(floor(p.y),2.);vec2 d=abs(fract(p)-.5);
   float seam=smoothstep(.5-width,.501,max(d.x,d.y));
   return (.94+.086*rnd(floor(p)))*(1.-.366*seam*fade);
 }
 `+shader.fragmentShader
 .replace('#include <color_fragment>',`
  float k=floor(coat.a*255.+.5);if(k==17. && coat.r<.99)k=14.;
  vec3 alb=pow(max(coat.rgb,vec3(.001)),vec3(2.2));
  vec3 facing=normalize(cross(dFdx(wp),dFdy(wp)));
  vec3 aw=abs(facing);
  vec2 tex0=aw.y>max(aw.x,aw.z)?wp.xz:aw.x>aw.z?wp.zy:wp.xy;
  vec2 q=tex0+vec2(.01,-.317);
  float aa=1.-smoothstep(.056,.673,length(fwidth(q)));
  float nz=grain(.82*q)*.51+grain(3.21*q)*.304+grain(14.61*q)*.186;
  float fine=mix(.5,grain(68.51*q),1.-smoothstep(.008,.04,length(fwidth(q))))*.067;
  float hOcc=.77+.23*smoothstep(-.12,1.98,lp.y);
  float grainy=.85+.198*nz+fine;
  float spec=.019;
  if (k==1.||k==2.||k==10.) {
    vec2 l=wp.xz+wp.y*vec2(.624,.371);
    float v=.019+.87*grain(l*.473+vec2(.9*nz,-.51*nz))+.111*grain(l*4.8);
    float vein=1.-smoothstep(.0,.026,abs(v-.539));
    if(k==2.){alb+=vec3(.019,.024,.027)*vein*aa+.009*nz;spec=.52;}
    else{alb*=1.-aa*(.095*vein+.076*nz);spec=.064;}
    if(k==10.)alb*=stoneScale(wp.xz/vec2(1.76,1.323),.014,aa);
    hOcc=.901+.069*smoothstep(.05,1.3,wp.y);
  } else if(k==3.){spec=1.72;grainy=.76+.372*nz;}
  else if(k==4.){vec2 tile=lp.xz*vec2(3.26,2.31);grainy*=.942+aa*(.072*sin(6.283*tile.x)+.05*cos(6.283*tile.y));}
  else if(k==5.){grainy*=.603+.466*grain(q*vec2(17.9,1.23)+nz*.9)+.271*grain(q*vec2(2.6,.176));}
  else if(k==6.){alb*=vec3(1.,1.18,.854);spec=.05;grainy=.8+.42*nz;}
  else if(k==7.){spec=1.4;alb=mix(vec3(.073,.409,.433),vec3(.581,.872,.91),.54*nz+.342*coat.r);}
  else if(k==15.){
    float chipped=grain(q*4.4+nz*2.7)*.4+grain(q*15.3)*.17+.43*nz;
    float stain=.67+.35*smoothstep(.35,.642,lp.y*.23+.457*nz);
    float wash=grain(q*vec2(.68,.077)+.17*chipped);
    vec2 tile=q/vec2(.81,.37)+.012*nz;
    grainy*=.73+.46*wash+.11*nz;
    grainy*=mix(1.,stoneScale(tile,.04,aa),smoothstep(.26,.57,chipped));
    grainy*=stain*(.66+.612*chipped);
    alb=mix(alb,vec3(.118,.067,.039),min(.65,.341*(1.-smoothstep(.321,.447,chipped))*aa));
  } else if(k==16.){
    float gravel=grain(wp.xz*17.41+nz*.35);
    float dust=grain(wp.xz*.19);
    grainy*=.48+.38*nz+.42*dust+aa*(.28*gravel+.109*grain(q*31.7));
    alb*=vec3(1.,.945,.862)*(1.-.265*aa*smoothstep(.708,.87,gravel));
  } else if(k==8.||k==11.||k==13.){
    vec2 dim=k==11.?vec2(1.15,.77):k==13.?vec2(.8,.377):vec2(.506,.351);
    if(k!=13.||aw.y<.72)grainy*=stoneScale(q/dim,k==11.?.022:.043,aa);
    if(k==8.||k==11.)grainy*=.86+.233*grain(q*6.53);
  } else if(k==9.||k==14.){
    float g=.28*grain(q*.019)+.29*grain(q*.154)+.24*grain(q*.73)+.19*grain(q*2.7);
    grainy*=.51+.76*g;alb=mix(alb,vec3(.195,.143,.055),.29*smoothstep(.41,.72,g));
  } else if(k==12.){spec=.661;}
  else {grainy*=.902+.131*nz;}
  if(k==20.){
   vec2 l=fract(q*2.35)-.5;float r=min(max(abs(l.x),abs(l.y)),max(abs(l.x+l.y),abs(l.x-l.y))*.707);
   float star=smoothstep(.285,.305,r)-smoothstep(.341,.363,r);
   alb=mix(alb,vec3(.99,.78,.36),aa*star);
  }
  if(k==21.){
    vec2 ro=vec2(.31*wp.x+.24*wp.z,wp.y+.005*wp.z);
    float split=grain(ro*vec2(.25,1.9)+nz*.39);
    float str=.37*grain(ro*vec2(.18,5.)+split*.6)+.36*grain(ro*vec2(.14,1.9)+.59*nz)+.27*nz;
    float rain=grain(ro*vec2(.92,.032)+split*.19);
    float wear=grain(ro*vec2(4.65,.21)+split*.37);
    grainy*=.48+.85*str+.32*rain+.114*wear;
    alb*=mix(vec3(.82,.74,.72),vec3(1.,.959,.924),smoothstep(.2,.76,split));
    alb*=.74+.28*smoothstep(.35,.68,wear+.13*nz);
    hOcc=.75+.27*smoothstep(5.,29.,wp.y);
  }
  if(k==19.)grainy*=.82+.31*grain(q*4.8+.41*nz)+.12*sin(2.4*q.y+.73*nz);
  if(k==0.||k==13.||k==15.) grainy*=.75+.27*grain(q*.62)+.14*grain(q*5.2+nz);
  if(k==8.||k==11.||k==14.||k==9.||k==16.){
    vec2 uvOcc=(wp.xz+vec2(24.,300.))/2048.;
    hOcc=.34+.661*texture2D(contactMap,uvOcc).r;
  }
  diffuseColor.rgb=alb*grainy*hOcc;`)
 .replace('#include <specularmap_fragment>','float specularStrength=spec;')
 .replace('#include <normal_fragment_begin>',`
  #include <normal_fragment_begin>
  if(smoothFlag<.5)normal=normalize(mat3(viewMatrix)*facing);
  if(dot(normal,vViewPosition)<0.)normal=-normal;
 `)
 .replace('#include <opaque_fragment>',`
  #include <opaque_fragment>`)
 .replace('#include <output_fragment>',`
  vec3 N=normalize(inverseTransformDirection(normal,viewMatrix));vec3 E=normalize(cameraPosition-wp);
  float fr=pow(1.-clamp(dot(E,N),0.,1.),4.);
  vec3 refl=reflect(-E,N);float skyPart=smoothstep(-.13,.37,refl.y);
  if(k==3.||k==2.||k==12.||k==7.){
   vec3 env=mix(vec3(.164,.133,.079),vec3(.48,.691,.93),skyPart);
   env=mix(env,vec3(.99,.664,.451),twilight*.4);
   env+=vec3(1.,.823,.396)*pow(max(0.,dot(refl,lightDir)),13.);
   if(k==3.)outgoingLight=outgoingLight*(.619+.38*skyPart)+env*alb*(.52+fr);
   if(k==2.)outgoingLight+=env*(.038+.199*fr);
   if(k==12.)outgoingLight+=env*(.069+.118*fr);
   if(k==7.)outgoingLight=mix(outgoingLight,env,.11+.642*fr);
  }
  if(k==17.)outgoingLight+=vec3(2.42,1.061,.281);
  
  if(k==18.)outgoingLight+=alb*vec3(.7,.47,.23);
  if(k==6.)outgoingLight+=alb*vec3(.45,.326,.124)*max(.0,dot(-E,lightDir));
  outgoingLight*=.918+.082*smoothstep(-.04,.98,wp.y);
  outgoingLight=outgoingLight/(1.013+.281*outgoingLight);
  #include <output_fragment>`)
}
