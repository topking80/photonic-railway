"""J0 conceptual visualization: independent local packages and protected electrical interfaces.
All coordinates are arbitrary review geometry, not design dimensions. Hazardous
storage is represented by NONFUNCTIONAL closed boxes; no vessels, routes, or
pressure specifications. The relative placement is not a validated separation.
"""
from pathlib import Path
import json,csv
import cadquery as cq

R=Path(__file__).resolve().parent
C=R/'components'; A=R/'assemblies'; D=R/'documentation'
for d in [C,A,D]:d.mkdir(exist_ok=True)
M={'white':(.79,.83,.85),'silver':(.48,.54,.58),'black':(.045,.052,.065),'gold':(.70,.43,.14),'blue':(.026,.080,.22),'cyan':(.03,.43,.52),'red':(.60,.12,.08),'gray':(.28,.32,.34),'green':(.055,.38,.23)}
groups={}; positions={}
def b(x,y,z,p=(0,0,0)):return cq.Workplane('XY').box(x,y,z).val().translate(p)
def rod(a,bb,r):
    v=cq.Vector(*bb)-cq.Vector(*a)
    return cq.Solid.makeCylinder(r,v.Length,cq.Vector(*a),v.normalized())
def put(group,material,*shapes):groups.setdefault(group,{}).setdefault(material,[]).extend(shapes)
def place(group,pos):positions[group]=pos
def frame(g,d,color='white',stripe='gold'):
    x,y,z=d
    # visual enclosure, service panel and perimeter ribs; no internal technical detail
    put(g,'gray',b(x+.16,y+.16,.12,(0,0,.06)))
    put(g,color,b(x,y,z,(0,0,z/2+.12)))
    put(g,'silver',b(x+.03,y+.03,.08,(0,0,z+.14)),b(x+.03,y+.03,.07,(0,0,.16)))
    for xx in (-x/2+.06,x/2-.06):
        for yy in (-y/2+.05,y/2-.05):
            put(g,'silver',b(.08,.08,z,(xx,yy,z/2+.12)))
    put(g,'black',b(x*.72,.025,z*.52,(0,-y/2-.018,z*.51+.12)))
    put(g,stripe,b(x*.70,.036,.10,(0,-y/2-.035,z*.80+.12)))
    for xx in [-x*.25,x*.25]:
        put(g,'silver',b(.08,.05,z*.32,(xx,-y/2-.042,z*.50+.12)))
    for i in range(5):put(g,'gray',b(x*.56,.021,.028,(0,-y/2-.036,z*.24+i*.05+.12)))
def tower(g,pos):
    place(g,pos)
    put(g,'gray',b(1.5,1.4,.15,(0,0,.08)))
    put(g,'silver',b(.13,.13,3.4,(0,0,1.8)))
    for x,y in [(-.61,-.56),(.61,-.56),(-.61,.56),(.61,.56)]:
        put(g,'gold',rod((x,y,.16),(0,0,2.05),.035))
    put(g,'silver',b(.13,2.05,2.7,(0,0,2.6)))
    for i in range(5):
        for j in range(7):put(g,'blue',b(.045,.35,.33,(-.09,(i-2)*.39,1.45+j*.38)))
    put(g,'black',b(.42,.48,.34,(0,-.1,.36)))
tower('01_SOLAR_TOWER_A',(-5.7,3.6,0))
tower('02_SOLAR_TOWER_B',(-2.9,3.6,0))
# Separate storage zones; symbolic closed modules, no storage mechanics or details.
for g,color,pos in [('03_REACTANT_ZONE_A','cyan',(-5.1,-.45,0)),('04_REACTANT_ZONE_B','red',(-5.1,-3.2,0))]:
    place(g,pos); frame(g,(1.55,1.13,1.65),'white',color)
    put(g,color,b(1.6,.018,.32,(0,-.575,1.24)))
for g,size,pos,stripe in [
 ('05_DAYLIGHT_ELECTROLYZER', (1.24,1.10,1.32),(-1.8,-.35,0),'cyan'),
 ('06_NIGHT_FUEL_CELL', (1.24,1.10,1.32),(.35,-.35,0),'gold'),
 ('07_THERMAL_WATER_SERVICES',(1.40,1.15,1.12),(2.63,-.35,0),'blue'),
 ('08_PROTECTED_POWER_DISTRIBUTION',(1.45,1.02,1.28),(-1.4,-3.1,0),'green'),
 ('09_TRANSIENT_BUFFER',(1.40,1.02,.81),(.95,-3.1,0),'blue'),
 ('10_LOCAL_SURVIVAL_RESERVE',(1.50,1.05,.94),(3.2,-3.1,0),'green'),
 ('11_MOBILE_SERVICE_BUFFER',(1.35,1.03,.68),(5.73,-3.15,0),'gold')]:
    place(g,pos);frame(g,size,'white',stripe)
# Thermal envelope (not radiator engineering)
g='12_THERMAL_REJECTION_ENVELOPE';place(g,(3.4,3.0,0))
put(g,'gray',b(2.05,1.2,.15,(0,0,.075)))
for i in range(4):
    x=-.65+i*.43
    put(g,'silver',b(.14,.93,1.65,(x,0,.98)))
    put(g,'black',b(.17,.86,1.53,(x,0,.98)))
    for j in range(8):put(g,'silver',b(.19,.89,.028,(x,0,.30+j*.20)))
# Separate symbolic service/inspection work zone; no wiring or fluid lines.
g='13_STATIONARY_SERVICE_ZONE';place(g,(.55,1.63,0))
put(g,'gray',b(4.5,1.42,.10,(0,0,.05)))
for x in [-2.0,2.0]:
    put(g,'gold',b(.12,1.28,.025,(x,0,.115)))
for y in [-.57,.57]:put(g,'gold',b(4.05,.08,.025,(0,y,.115)))
records=[]; scene={}; register=[]; cache={}
for group,parts in groups.items():
    for mat,solids in parts.items():
        shape=cq.Compound.makeCompound(solids)
        stem=group+'_'+mat;cache[stem]=shape
        cq.exporters.export(shape,str(C/(stem+'.step')))
        cq.exporters.export(shape,str(C/(stem+'.stl')),tolerance=.035,angularTolerance=.25)
        register.append([group,mat,len(solids),f'components/{stem}.step'])
        records.append(dict(file=f'components/{stem}.stl',name=stem,material=mat,color=M[mat],pos=list(positions[group]),rot=[0,0,0],group=group))
def save(name,rows):
    assembly=cq.Assembly(name=name)
    for rec in rows:
        shape=cache[rec['name']].translate(tuple(rec['pos']))
        assembly.add(shape,name=rec['name'],color=cq.Color(*rec['color']))
    assembly.save(str(A/(name+'.step')))
    scene[name]=rows
save('PR_POWER_002_J0_FUNCTIONAL_ZONES',records)
spread={g:((i%5-2)*3.6, (1-i//5)*4.1, 0) for i,g in enumerate(groups)}
save('TEARDOWN_PR_POWER_002_J0_ZONES',[{**r,'pos':list(spread[r['group']])} for r in records])
(D/'scene.json').write_text(json.dumps(scene,indent=2))
with (D/'component_register.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['functional_group','visual_material','shape_count','step_path']);w.writerows(register)
# File/open validation only.
results=[]
for name in scene:
    path=A/(name+'.step')
    shape=cq.importers.importStep(str(path)).val();bb=shape.BoundingBox()
    assert min(bb.xlen,bb.ylen,bb.zlen)>0
    results.append([str(path.relative_to(R)),True,'imported'])
import struct
for group,mat,n,path in register:
    st=R/Path(path).with_suffix('.stl')
    with st.open('rb') as f:f.seek(80);tri=struct.unpack('<I',f.read(4))[0]
    with (R/path).open('rb') as f:ok=f.read(12)==b'ISO-10303-21'
    assert ok and tri>0 and st.stat().st_size==84+50*tri
    results.append([path,True,'paired STL header/size'])
with (D/'validation.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['file','pass','test']);w.writerows(results)
print(f'J0: {len(groups)} functional zones, {len(register)} material groups, {len(results)} file checks passed.')
