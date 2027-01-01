"""Blender render of the exported R2 CAD solids. No image-generation substitution."""
import bpy, math, json, sys
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'documentation'/'scene.json').read_text())
OUT=ROOT/'previews';OUT.mkdir(exist_ok=True)
materials={}
def mat(key,c):
 if key in materials and materials[key].name in bpy.data.materials: return materials[key]
 m=bpy.data.materials.new(key);m.diffuse_color=tuple(c)+(1,);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=tuple(c)+(1,)
 bs.inputs['Metallic'].default_value=.78 if key in ['foil','silver','titanium','gold','bronze','copper','olive'] else .28
 bs.inputs['Roughness'].default_value=.29 if key in ['foil','silver','gold','glass'] else .38
 if key in ['navy','glass']:bs.inputs['Coat Weight'].default_value=.28
 materials[key]=m;return m
def set_light(name,loc,power,size,color,aim):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name
 o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.data.color=color
 o.rotation_euler=(aim-o.location).to_track_quat('-Z','Y').to_euler()
def clean():
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
 for mesh in list(bpy.data.meshes):
  if mesh.users==0:bpy.data.meshes.remove(mesh)
def add_shell(name,offset=Vector((0,0,0)),exploded=False):
 for rec in DATA[name]:
  bpy.ops.wm.stl_import(filepath=str(ROOT/'components'/rec['stl']))
  o=bpy.context.object;o.name=name+'_'+rec['label']+'_'+rec['material']
  o.data.materials.clear();o.data.materials.append(mat(rec['material'],rec['color']))
  o.color=tuple(rec['color'])+(1,)
  o.location=offset
  if exploded:
   levels={'01':0,'02':0,'03':0,'04':1.4,'05':1.4,'06':1.4,'07':-1.2,'08':0,'09':.8,'10':-2.3,'11':-2.3,'12':1.4}
   o.location.z+=levels.get(rec['label'][:2],0)
  if rec['label'][:2] in ['01','02','04','05','06','08','09','12']:
   try:bpy.ops.object.shade_smooth_by_angle(angle=math.radians(38))
   except Exception:pass
def setup_render(name,view):
 meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];bpy.context.view_layer.update()
 pts=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
 lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)));hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)))
 center=(lo+hi)/2;size=max(hi-lo)
 # use a soft studio ground. No design geometry is added to file exports.
 bpy.ops.mesh.primitive_plane_add(size=size*200,location=(center.x,center.y,lo.z-size*.07))
 g=bpy.context.object;g.name='Studio backdrop';g.data.materials.append(mat('studio_floor',(.76,.79,.83)))
 bpy.ops.object.camera_add(location=center+Vector(view).normalized()*size*2.6)
 cam=bpy.context.object;cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO'
 R=cam.rotation_euler.to_matrix().inverted();q=[R@(p-center) for p in pts]
 w=max(p.x for p in q)-min(p.x for p in q);h=max(p.y for p in q)-min(p.y for p in q)
 midx=(max(p.x for p in q)+min(p.x for p in q))/2;midy=(max(p.y for p in q)+min(p.y for p in q))/2
 cam.location+=cam.rotation_euler.to_matrix()@Vector((midx,midy,0))
 cam.data.ortho_scale=max(w,h*1.42)*1.29
 scene=bpy.context.scene;scene.camera=cam
 # Position broad light boxes relative to model scale for metallic highlights.
 set_light('Key softbox',center+Vector((-size*.9,-size*.75,size*1.4)),size**2*65,size*.85,(1,.95,.87),center)
 set_light('Fill softbox',center+Vector((size*1.0,-size*.35,size*.75)),size**2*32,size*.75,(.78,.88,1),center)
 set_light('Rim light',center+Vector((size*.15,size*1.0,size*.85)),size**2*50,size*.52,(1,.96,.85),center)
 scene.world.use_nodes=True
 world=scene.world.node_tree.nodes.get('Background');world.inputs['Color'].default_value=(.68,.74,.86,1);world.inputs['Strength'].default_value=.38
 scene.render.engine='CYCLES'; scene.cycles.samples=24; scene.cycles.use_denoising=False; scene.cycles.device='CPU'; scene.cycles.max_bounces=4; scene.cycles.diffuse_bounces=2; scene.cycles.glossy_bounces=2
 scene.render.image_settings.file_format='PNG'
 scene.render.resolution_x=1500;scene.render.resolution_y=1050;scene.render.resolution_percentage=100
 if name in ['SHELL_2_EXPLODED_VISUAL','ORBITAL_SHELL_FAMILY']:
  scene.cycles.samples=14;scene.render.resolution_x=1200;scene.render.resolution_y=840
 scene.render.filepath=str(OUT/(name+'.png'))
 scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
 bpy.ops.render.render(write_still=True)
 print('RENDERED',name,flush=True)
for name in (sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(DATA)+['SHELL_2_EXPLODED_VISUAL','ORBITAL_SHELL_FAMILY']):
 clean()
 if name=='ORBITAL_SHELL_FAMILY':
  for nm,off in zip(DATA,[-24,0,22]):add_shell(nm,Vector((off,0,0)))
  setup_render(name,(.12,-1.35,1.1))
 elif name=='SHELL_2_EXPLODED_VISUAL':
  add_shell('SHELL_2_EML_1',exploded=True);setup_render(name,(.7,-1.35,1.05))
 else:
  add_shell(name)
  bpy.ops.export_scene.gltf(filepath=str(OUT/(name+'.glb')),export_format='GLB')
  setup_render(name,(.58,-1.28,1.10))
