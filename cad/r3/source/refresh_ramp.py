"""Refresh lander presentation ramp and all affected STEP configuration outputs."""
from pathlib import Path
import json, math
import cadquery as cq
R=Path(__file__).resolve().parents[1]; A=R/'assemblies'; S=json.loads((R/'documentation'/'scene.json').read_text())
def b(a,d,h): return cq.Workplane('XY').box(a,d,h).val()
ramp=b(1.5,3.65,.10).rotate((0,0,0),(1,0,0),24).translate((0,-3.12,.87))
treads=[]
for i in range(13):
 y=-4.72+i*.25; z=.87+(y+3.12)*math.tan(math.radians(24))+.065
 treads.append(b(1.44,.07,.05).rotate((0,0,0),(1,0,0),24).translate((0,y,z)))
for fn,g in [('A11_SHELL_5_LUNAR_LANDER_cargo_ramp_visual_gray',cq.Compound.makeCompound([ramp])),('A11_SHELL_5_LUNAR_LANDER_ramp_visual_treads_silver',cq.Compound.makeCompound(treads))]:
 path=R/'components'/fn
 cq.exporters.export(g,str(path)+'.step');cq.exporters.export(g,str(path)+'.stl',tolerance=.035,angularTolerance=.26)
cache={}
for name,records in S.items():
 if not any('A11_SHELL_5_LUNAR_LANDER_cargo_ramp_visual' in q['file'] for q in records):continue
 asm=cq.Assembly(name=name);solids=[]
 for i,q in enumerate(records):
  f=q['file'].replace('.stl','.step')
  if f not in cache:cache[f]=cq.importers.importStep(str(R/f)).val()
  s=cache[f]
  for axis,d in zip([(1,0,0),(0,1,0),(0,0,1)],q['rot']):
   if d:s=s.rotate((0,0,0),axis,d)
  s=s.translate(tuple(q['pos']));solids.append(s)
  asm.add(s,name=f'{i+1:04d}_'+q['name'],color=cq.Color(*q['color']))
 asm.save(str(A/(name+'.step')))
 if (A/(name+'.stl')).exists():cq.exporters.export(cq.Compound.makeCompound(solids),str(A/(name+'.stl')),tolerance=.055,angularTolerance=.28)
 print('REFRESHED',name,flush=True)
