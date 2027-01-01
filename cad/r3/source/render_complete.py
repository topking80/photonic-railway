"""Render completed CAD meshes in Blender. No generated image replacement."""
import bpy, json, math, sys, os
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
SC=json.loads((ROOT/'documentation'/'scene.json').read_text())
O=ROOT/'previews';O.mkdir(exist_ok=True)
materials={}
def mat(c,kind):
 key=kind+str(c)
 if key in materials:return materials[key]
 m=bpy.data.materials.new(kind);m.use_nodes=True;m.diffuse_color=tuple(c)+(1,)
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=tuple(c)+(1,)
 bs.inputs['Metallic'].default_value=.68 if kind in ['silver','gold','foil','titanium','bronze','olive','amber'] else .12
 bs.inputs['Roughness'].default_value=.35 if kind in ['silver','gold','foil','titanium','bronze'] else .56
 materials[key]=m;return m
def clean():
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 for mesh in list(bpy.data.meshes):
  if mesh.users==0:bpy.data.meshes.remove(mesh)
def load(name):
 cache={};rec=SC[name]
 for i,q in enumerate(rec):
  f=q['file']
  if f in cache:
   o=bpy.data.objects.new(q['name']+'_'+str(i),cache[f]);bpy.context.collection.objects.link(o)
  else:
   bpy.ops.wm.stl_import(filepath=str(ROOT/f));o=bpy.context.object
   cache[f]=o.data;o.data.materials.clear();o.data.materials.append(mat(q['color'],q['material']))
  o.name=q['name']+'_'+str(i);o.location=q['pos'];o.rotation_euler=[math.radians(d) for d in q['rot']]
  o.color=tuple(q['color'])+(1,)
  if ('wheel' in q['name'] or 'body' in q['name'] or 'HOOP' in q['name'] or 'RIB' in q['name'] or 'docking' in q['name'] or 'envelope' in q['name']):
   try:
    for p in o.data.polygons:p.use_smooth=True
   except Exception:pass
 bpy.context.view_layer.update()
def light(name,loc,aim,P,size,color):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name
 o.data.energy=P;o.data.size=size;o.data.shape='DISK';o.data.color=color
 o.rotation_euler=(aim-o.location).to_track_quat('-Z','Y').to_euler()
def render(name):
 meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
 pts=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
 lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)));hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)))
 ctr=(lo+hi)/2;span=hi-lo;size=max(span)
 master=name.startswith('MASTER');tear=name.startswith('TEARDOWN_SYSTEM');overview=master or tear
 view=Vector((.12,-1.7,.95)) if overview else Vector((.70,-1.45,1.05))
 if master:view=Vector((1.05,-1.38,.97))
 if name=='A25_LUNAR_BASE_COMPLETE':view=Vector((.23,-1.4,1.4))
 if name=='A27_DROID_FLEET':view=Vector((.19,-1.6,.80))
 if name.startswith('TEARDOWN_A'):view=Vector((.10,-1.15,1.35))
 if name=='A11_SHELL_5_LUNAR_LANDER':view=Vector((.72,-1.65,.78))
 # glTF export retains named material groups and mesh transforms, not render stage objects.
 if name in ['MASTER_PHOTONIC_RAILWAY_R3','TEARDOWN_SYSTEM_ASSEMBLIES','A25_LUNAR_BASE_COMPLETE']:
  if not (O/(name+'.glb')).exists():bpy.ops.export_scene.gltf(filepath=str(O/(name+'.glb')),export_format='GLB')
 # dark technical studio with controlled side highlights; no noisy, oversized white environment.
 bpy.ops.mesh.primitive_plane_add(size=size*80,location=(ctr.x,ctr.y,lo.z-max(.12,size*.012)))
 floor=bpy.context.object;floor.name='Presentation floor';floor.data.materials.append(mat((.045,.062,.085),'floor'))
 bpy.ops.object.camera_add(location=ctr+view.normalized()*size*2.3)
 cam=bpy.context.object;cam.rotation_euler=(ctr-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO'
 t=cam.rotation_euler.to_matrix().inverted();xy=[t@(p-ctr) for p in pts]
 w=max(p.x for p in xy)-min(p.x for p in xy);h=max(p.y for p in xy)-min(p.y for p in xy)
 mx=(max(p.x for p in xy)+min(p.x for p in xy))/2;my=(max(p.y for p in xy)+min(p.y for p in xy))/2
 cam.location+=cam.rotation_euler.to_matrix()@Vector((mx,my,0));aspect=1.72 if overview or name=='A27_DROID_FLEET' else 1.42
 cam.data.ortho_scale=max(w,h*aspect)*1.16
 light('Key',ctr+Vector((-size*.7,-size*.65,size*1.15)),ctr,size**2*33,size*.95,(1,.91,.80))
 light('Fill',ctr+Vector((size*.8,-size*.35,size*.8)),ctr,size**2*22,size*.80,(.58,.75,1))
 light('Rim',ctr+Vector((size*.28,size*.8,size*1.05)),ctr,size**2*38,size*.65,(.95,.96,1))
 s=bpy.context.scene;s.camera=cam;s.world.use_nodes=True
 bg=s.world.node_tree.nodes.get('Background');bg.inputs['Color'].default_value=(.33,.42,.60,1);bg.inputs['Strength'].default_value=.25
 s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=16 if overview else 14;s.cycles.use_denoising=False
 s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=1
 s.render.resolution_x=1800 if overview else 1400;s.render.resolution_y=int(s.render.resolution_x/aspect);s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG';s.render.filepath=str(O/(name+('_PERSPECTIVE' if master and os.environ.get('ALT_MASTER')=='1' else '')+'.png'))
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 bpy.ops.render.render(write_still=True);print('RENDERED',name,flush=True)
names=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['MASTER_PHOTONIC_RAILWAY_R3','TEARDOWN_SYSTEM_ASSEMBLIES','A11_SHELL_5_LUNAR_LANDER','A25_LUNAR_BASE_COMPLETE','A27_DROID_FLEET','A26_TRANSPORT_FLEET','TEARDOWN_A11_SHELL_5_LUNAR_LANDER']
for name in names:clean();load(name);render(name)
