from pathlib import Path
import cadquery as cq, struct, csv
R=Path(__file__).resolve().parents[1]
rows=[]
for d in ['components','assemblies']:
 for step in sorted((R/d).glob('*.step')):
  stl=step.with_suffix('.stl')
  with stl.open('rb') as f:
   f.seek(80); n=struct.unpack('<I',f.read(4))[0]
  ok=n>0 and stl.stat().st_size==84+n*50
  with step.open('rb') as f: step_head=f.read(30)
  step_ok=step_head.startswith(b'ISO-10303-21')
  # Open the complete assembled model, and inspect its resulting bounding box.
  assembly_import='not run (component group)'
  if d=='assemblies':
   try:
    s=cq.importers.importStep(str(step)).val(); b=s.BoundingBox()
    assembly_import='PASS' if min(b.xlen,b.ylen,b.zlen)>0 else 'FAIL'
   except Exception as e:assembly_import='FAIL: '+str(e)
  rows.append([str(step.relative_to(R)),step_ok,ok,n,assembly_import])
with (R/'documentation'/'File_Checks.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['file','step_signature_ok','stl_mesh_size_ok','mesh_triangles','assembly_import']);w.writerows(rows)
print('Checked',len(rows),'file pairs;',sum(r[1] and r[2] for r in rows),'header/size checks passed')
print('Assembly import checks',[(r[0],r[-1]) for r in rows if r[0].startswith('assemblies/')])
