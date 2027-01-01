from pathlib import Path
import json,csv,struct
import cadquery as cq
R=Path(__file__).resolve().parents[1]; scenes=json.loads((R/'documentation'/'scene.json').read_text())
with (R/'documentation'/'Part_Group_Register.csv').open() as f: rows=list(csv.DictReader(f))
checks=[]
for row in rows:
 f=R/row['step_path']; st=f.with_suffix('.stl')
 try:
  with f.open('rb') as q: a=q.read(14)==b'ISO-10303-21;\n' or q.seek(0)==0 and q.read(12)==b'ISO-10303-21'
  with st.open('rb') as q:q.seek(80);n=struct.unpack('<I',q.read(4))[0]
  ok=a and n>0 and st.stat().st_size==84+50*n
 except Exception:ok=False;n=0
 checks.append([row['step_path'],ok,n])
# Full-open checks on master and system teardown, not structural validation.
for name in ['MASTER_PHOTONIC_RAILWAY_R3','TEARDOWN_SYSTEM_ASSEMBLIES']:
 f=R/'assemblies'/(name+'.step')
 try:
  s=cq.importers.importStep(str(f)).val()
  b=s.BoundingBox();ok=min(b.xlen,b.ylen,b.zlen)>0
 except Exception as e:ok=False;print(e)
 checks.append([str(f.relative_to(R)),ok,'assembly imported'])
with (R/'documentation'/'Validation.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['file','file_check_pass','mesh_triangles_or_import']);w.writerows(checks)
print('Component pairs:',len(rows),'checks passed:',sum(x[1] for x in checks[:len(rows)]))
print('Master and teardown imports:',checks[-2:])
