"""Přenos stejné geometrie do Blenderu 4.5, v metrech, sever = kladná Y."""
import os,sys,json,time,math,random,bpy,numpy as np
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parents[1];os.chdir(R);os.environ['TMP']=os.environ['TEMP']=str(R/'tmp')
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.name='Rilond • konec roku 845'
bpy.context.preferences.edit.use_global_undo=False
bpy.context.preferences.filepaths.save_version=0
bpy.context.preferences.filepaths.temporary_directory=str(R/'tmp')
S.unit_settings.system='METRIC';S.unit_settings.scale_length=1
D=json.loads(Path('tmp/data.json').read_text(encoding='utf8'));s=D['scale']
def v(x,y,z):return Vector(((x-1000)*s,(750-y)*s,z*s))
collections={}
def link(ob,c):
 if c not in collections:
  collections[c]=bpy.data.collections.new(c);S.collection.children.link(collections[c])
 collections[c].objects.link(ob)
 return ob
def nodes(t,n,x=0,y=0):
 a=t.nodes.new('ShaderNode'+n);a.location=(x,y);return a
def material(name,color,kind):
 mat=bpy.data.materials.new(name);mat.use_nodes=True;nt=mat.node_tree;w=nt.links.new
 tint=[(c/255)**2.2 for c in color]+[1];mat.diffuse_color=tint
 bs=nt.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=tint
 bs.inputs['Roughness'].default_value=.74
 if kind in [3,12,7,2]:
  bs.inputs['Metallic'].default_value=.81 if kind==3 else .34
  bs.inputs['Roughness'].default_value=.234
 if kind in [17,18]:
  bs.inputs['Emission Color'].default_value=tint
  bs.inputs['Emission Strength'].default_value=4.2 if kind==17 else 2.71
 if kind in [17,18,12]:return mat
 geo=nodes(nt,'NewGeometry',-1420,0)
 n=nodes(nt,'TexNoise',-891,310);w(geo.outputs['Position'],n.inputs['Vector']);n.inputs['Scale'].default_value={7:1.04,9:.42,14:1.3,16:3,5:4}.get(kind,3.54);n.inputs['Detail'].default_value=5.35;n.inputs['Roughness'].default_value=.68
 col=nodes(nt,'MixRGB',-270,301)
 col.inputs[1].default_value=[c*.53 for c in tint[:3]]+[1];col.inputs[2].default_value=[c*1.31 for c in tint[:3]]+[1];w(n.outputs[0],col.inputs[0]);w(col.outputs[0],bs.inputs['Base Color'])
 h=n.outputs[0]
 if kind in (21,5,15,4,0,14,9,16,6):
  anis=nodes(nt,'VectorMath',-1170,510);anis.operation='MULTIPLY'
  anis.inputs[1].default_value={21:(.43,.43,4.85),5:(8,8,1.39),15:(1.29,1.29,.34),4:(6,6,.83),14:(.17,.17,.5),16:(.33,.33,.2),9:(.55,.55,.31)}.get(kind,(.71,.71,.29))
  w(geo.outputs['Position'],anis.inputs[0])
  vein=nodes(nt,'TexNoise',-876,609);w(anis.outputs[0],vein.inputs[0]);vein.inputs['Scale'].default_value=1.28;vein.inputs['Detail'].default_value=6;vein.inputs['Distortion'].default_value=.49
  comb=nodes(nt,'MixRGB',-590,551);comb.inputs[0].default_value=.71
  w(n.outputs[0],comb.inputs[1]);w(vein.outputs[0],comb.inputs[2])
  remap=nodes(nt,'MapRange',-414,629);w(comb.outputs[0],remap.inputs[0]);remap.inputs[1].default_value=.32 if kind!=0 else .19;remap.inputs[2].default_value=.645 if kind!=0 else .85
  w(remap.outputs[0],col.inputs[0]);h=comb.outputs[0]
 if kind in [8,11,13,15,20]:
  sep=nodes(nt,'SeparateXYZ',-1170,-177);w(geo.outputs[0],sep.inputs[0])
  vec=nodes(nt,'CombineXYZ',-728,-56)
  if kind in [13,15,20]:
   addr=nodes(nt,'Math',-941,-322);addr.operation='ADD'
   w(sep.outputs[0],addr.inputs[0]);w(sep.outputs[1],addr.inputs[1]);w(addr.outputs[0],vec.inputs[0]);w(sep.outputs[2],vec.inputs[1])
  else:
   w(sep.outputs[0],vec.inputs[0]);w(sep.outputs[1],vec.inputs[1])
  brick=nodes(nt,'TexBrick',-540,-120);w(vec.outputs[0],brick.inputs['Vector'])
  brick.inputs['Scale'].default_value={20:3.3,8:1.83,11:.71}.get(kind,1.1)
  brick.inputs['Brick Width'].default_value=.84 if kind!=20 else .41;brick.inputs['Row Height'].default_value=.42
  brick.inputs['Mortar Size'].default_value=.013 if kind!=20 else .032
  brick.inputs['Mortar Smooth'].default_value=.009
  brick.inputs['Color1'].default_value=[i*.82 for i in tint[:3]]+[1];brick.inputs['Color2'].default_value=tint
  brick.inputs['Mortar'].default_value=(.85,.56,.27,1) if kind==20 else [i*.45 for i in tint[:3]]+[1]
  mix=nodes(nt,'MixRGB',-194,-114);mix.inputs[0].default_value=.76;w(col.outputs[0],mix.inputs[1]);w(brick.outputs[0],mix.inputs[2]);w(mix.outputs[0],bs.inputs[0])
  h=brick.outputs[0]
 bump=nodes(nt,'Bump',-162,-384)
 bump.inputs['Strength'].default_value=.34 if kind!=7 else .27;bump.inputs['Distance'].default_value={21:.23,5:.032,7:.15,15:.081,0:.016,14:.091,9:.13}.get(kind,.047)
 w(h,bump.inputs['Height']);w(bump.outputs[0],bs.inputs['Normal'])
 return mat
pal={tuple(c):material(n,c[:3],c[3]) for n,c in D['palette'].items()}
def makeMesh(name,vs,fs,ms):
 me=bpy.data.meshes.new(name)
 me.vertices.add(len(vs));me.vertices.foreach_set('co',vs.ravel())
 me.loops.add(fs.size);me.loops.foreach_set('vertex_index',fs.astype('i').ravel())
 me.polygons.add(len(fs));me.polygons.foreach_set('loop_start',np.arange(0,fs.size,3,dtype='i'))
 key,indices=np.unique(ms.reshape(-1,4).copy().view('<u4'),return_inverse=True)
 for i in key:
  c=tuple(i.tobytes());me.materials.append(pal.get(c,pal[tuple(D['palette']['prach'])]))
 me.polygons.foreach_set('material_index',indices.ravel().astype('i'))
 me.update(calc_edges=True)
 return me
B=np.memmap('tmp/geo.bin',mode='r',dtype='u1')
def chunk(off,n,dtype,data):
 return np.frombuffer(B,dtype,count=n*data,offset=off).reshape(-1,data)
tot=0;uni=0
for k,(name,inst) in enumerate(D['inst'].items()):
 pp=[];ff=[];mm=[];nv=0
 for part in D['objects'][name][1]:
  if not part:continue
  op,oc,of,count,tri=part
  verts=chunk(op,count,'<f4',3)[:,[0,2,1]].copy()
  verts[:,1]*=-1;verts*=s
  f=chunk(of,tri//3,'<u4',3).copy()
  # protilehlé osy ve zdrojové a cílové soustavě
  if not name.startswith(('Břehy','Povrch')):f=f[:,[0,2,1]]
  col=chunk(oc,count,'u1',4)
  pp.append(verts);ff.append(f+nv);mm.append(col[f[:,0]]);nv+=count
 if not pp:continue
 me=makeMesh(name,np.concatenate(pp),np.concatenate(ff),np.concatenate(mm))
 uni+=len(me.polygons);tot+=len(me.polygons)*len(inst)
 for j,(x,y,z,ang,xx,yy,zz,cat) in enumerate(inst):
  o=bpy.data.objects.new(name+(' • %04d'%(j+1) if len(inst)>1 else ''),me)
  link(o,cat);o.location=v(x,y,z);o.rotation_euler.z=-ang;o.scale=(xx,yy,zz)
  o['Plán XY']=[x,y]
  if cat=='Přívoz':
   for f in list(range(1,361,6))+[361]:
    t=(f-1)/360;u=t*t*(3-2*t)
    o.location=v(510-50*u*u*(3-2*u),1373+47*u,.042*math.sin(9*math.pi*t))
    o.rotation_euler.z=-math.atan2(300*u*(1-u),47)
    o.keyframe_insert(data_path='location',frame=f);o.keyframe_insert(data_path='rotation_euler',index=2,frame=f)
  if cat=='Mlýny':
   o.rotation_euler.y=0;o.keyframe_insert(data_path='rotation_euler',index=1,frame=1)
   o.rotation_euler.y=-math.tau;o.keyframe_insert(data_path='rotation_euler',index=1,frame=361)
   for fc in o.animation_data.action.fcurves:
    for pt in fc.keyframe_points:pt.interpolation='LINEAR'
   o.rotation_euler.y=0
  if cat=='Lodě':
   for f in range(1,362,15):
    o.rotation_euler.x=.024*math.sin(math.tau*3*(f-1)/360+.33*j)
    o.location.z=.093*math.sin(math.tau*2*(f-1)/360+.83*j)
    o.keyframe_insert(data_path='rotation_euler',index=0,frame=f)
    o.keyframe_insert(data_path='location',index=2,frame=f)
  if name[:2].isdigit() and str(int(name[:2])) in D['ids']:
   item=D['ids'][str(int(name[:2]))];o['Poznámka']=item['desc'];o['Přístup']=item['access']
 if k%70==0:print(k,name,tot,flush=True)
# hladina
m=bpy.data.meshes.new('Duren, Y’b a Umělé jezero');m.from_pydata([(-5600,-5600,0),(5600,-5600,0),(5600,5600,0),(-5600,5600,0)],[],[(0,1,2,3)])
m.materials.append(material('Hluboká voda',[41,127,136],7));link(bpy.data.objects.new(m.name,m),'Reliéf')
def sunlight():
 world=bpy.data.worlds.new('Pouštní nebe');S.world=world;world.use_nodes=True
 nt=world.node_tree;sky=nodes(nt,'TexSky',-340,0)
 sky.sky_type='NISHITA';sky.sun_elevation=.75;sky.sun_rotation=3.97;sky.air_density=1.1;sky.dust_density=1.64;sky.sun_disc=False
 bg=nt.nodes.get('Background');nt.links.new(sky.outputs[0],bg.inputs['Color']);bg.inputs['Strength'].default_value=.13
 sun=bpy.data.lights.new('Západní slunce','SUN');sun.energy=7.6;sun.angle=.019;sun.color=(1,.851,.672)
 o=link(bpy.data.objects.new('Slunce',sun),'Světlo');o.location=(-350,-270,810);o.rotation_euler=Vector((.79,.34,-.84)).to_track_quat('-Z','Y').to_euler()
sunlight()
# slabé okolní světlo od světlíků v uzavřených síních
for i,(x,y,w,d,h,a,r) in enumerate(D['walk'][:25]):
 if h<6:continue
 lt=bpy.data.lights.new('Světlík %02d'%i,'AREA');lt.shape='DISK';lt.size=min(w,d)*.33;lt.energy=3.7*w*d;lt.color=(1,.85,.67)
 light=link(bpy.data.objects.new(lt.name,lt),'Světlo');light.location=v(x,y,h+5.23)
for n0,(x,y,z,watts) in enumerate([(618,1180,15,1130),(616,1163,15,694),(587,1165,15,690),(892,1358,31,1040),(894,1338,31,610),(968,1367,32,1150),(969,1343,31,1000),(968,1380,32,610),(930,1315,30,530),(933,1417,35,2690),(956,1433,39,3590),(933,1443,38,1950),(965,1402,35,1790)]):
 lt=bpy.data.lights.new('Odražené světlo %02d'%n0,'AREA');lt.shape='DISK';lt.size=7;lt.energy=watts;lt.color=(1,.837,.69)
 lamp=link(bpy.data.objects.new(lt.name,lt),'Světlo');lamp.location=v(x,y,z)
for i,p in enumerate(D['spots']):
 name='%03d • %s'%(i+1,p['title']);cam=bpy.data.cameras.new(name);cam.lens=25 if p['high'] else 18.6;cam.clip_start=.06;cam.clip_end=11600;cam.display_size=.6
 obj=link(bpy.data.objects.new(name,cam),'Kamery')
 obj.location=v(p['x'],p['y'],p['z'])+Vector((0,0,0 if p['high'] else 1.69))
 dx=p['tx']-p['x'];dy=p['y']-p['ty']
 obj.rotation_euler=Vector((dx,dy,math.tan(math.radians(p['pitch']))*math.hypot(dx,dy))).to_track_quat('-Z','Y').to_euler()
 obj['Zastávka']=p['note']
 if i==107:S.camera=obj
S.render.fps=24;S.frame_end=360;S.frame_set(1)
S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2
S.render.resolution_x=1600;S.render.resolution_y=1000;S.render.resolution_percentage=100
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;S.render.filepath='//Pohledy/'
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.view_settings.exposure=-.33
S['Rozměr']='100 metrů na 107 bodů plánu, +Y je sever. Základní výška oka 1,69 m.'
for scr in bpy.data.screens:
 for area in scr.areas:
  if area.type=='VIEW_3D':
   view=area.spaces.active;view.clip_end=13000;view.overlay.show_overlays=False;view.shading.color_type='MATERIAL';view.region_3d.view_perspective='CAMERA'
bpy.context.view_layer.update()
print(len(S.objects),'objektů',uni,'unikátních trojúhelníků',tot,'včetně opakování',flush=True)
Path('Kontrola/Blender.json').write_text(json.dumps(dict(objects=len(S.objects),meshes=len(bpy.data.meshes),cameras=len(bpy.data.cameras),materials=len(bpy.data.materials),uniqueTriangles=uni,instancedTriangles=tot,blender=bpy.app.version_string),indent=2))
bpy.ops.wm.save_as_mainfile(filepath=str(R/'https://github.com/richtrad/asterion-rilond-3d/releases/download/v2.0/Rilond-845.blend'),compress=True)

