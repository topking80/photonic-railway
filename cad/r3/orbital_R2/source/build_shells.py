"""Photonic Railway — founder-sheet-referenced visual CAD, R2.
Source: F-35/F-36/F-37 in PR-FM-002 Rev 2.14, PDF pages 108-110.
This is a visual reconstruction using approximate geometric proportions, not a released engineering model.
"""
from pathlib import Path
from math import sin,cos,pi,radians
import cadquery as cq
import json,csv
ROOT=Path(__file__).resolve().parents[1]
COMP=ROOT/'components'; ASM=ROOT/'assemblies'
for d in [COMP,ASM]:d.mkdir(exist_ok=True)
# The nominal exterior diameters / common opening inform the approximate silhouette;
# other model dimensions are artistic block-outs rather than controlling dimensions.
CFG={
 'SHELL_2_EML_1':dict(od=15.8,opening=4.9,bays=36,wing=4,ports=4,aux=8,panels=12,trim='titanium'),
 'SHELL_3_EML_2':dict(od=12.5,opening=4.9,bays=28,wing=3,ports=4,aux=6,panels=10,trim='olive'),
 'SHELL_4_LLO':dict(od=10.2,opening=4.9,bays=28,wing=3,ports=4,aux=6,panels=8,trim='bronze')
}
MAT={
'titanium':(.50,.53,.55), 'olive':(.37,.42,.27), 'bronze':(.47,.38,.25),
'foil':(.78,.78,.73), 'gold':(.66,.48,.21), 'carbon':(.075,.10,.12),
'navy':(.035,.095,.17), 'glass':(.085,.23,.40), 'black':(.029,.035,.043),
'silver':(.58,.62,.65),'ceramic':(.70,.73,.75),'copper':(.52,.24,.12)
}
def V(p):return cq.Vector(*p)
def box(x,y,z,c=(0,0,0)):
 return cq.Workplane('XY').box(x,y,z).val().translate(c)
def cyl(r,h,c=(0,0,0),axis=(0,0,1)):
 p=tuple(c[i]-axis[i]*h/2 for i in range(3))
 return cq.Solid.makeCylinder(r,h,p,axis)
def tor(r,t,c=(0,0,0),axis=(0,0,1)):return cq.Solid.makeTorus(r,t,c,axis)
def comp(xs):return cq.Compound.makeCompound(xs)
def turn(s,deg,axis=(0,0,1)):return s.rotate((0,0,0),axis,deg)
def rod(a,b,r):
 d=V(b)-V(a); L=d.Length
 return cq.Solid.makeCylinder(r,L,V(a),d.normalized())
def pt(R,r,t,p):return ((R+r*cos(p))*cos(t),(R+r*cos(p))*sin(t),r*sin(p))
def rad(c,w,h,alpha):return turn(box(w,h,c[2],(c[0],0,c[1])),alpha)
def sector(R,r,width,angle): 
 return turn(cq.Workplane('XZ').moveTo(R,0).circle(r).revolve(width,(0,0),(0,1)).val(),angle)
def radial_cyl(radial,z,a,r,h):
 t=radians(a); axis=(cos(t),sin(t),0); return cyl(r,h,(radial*cos(t),radial*sin(t),z),axis)
def radial_ring(radial,z,a,R,r):
 t=radians(a); return tor(R,r,(radial*cos(t),radial*sin(t),z),(cos(t),sin(t),0))
def export(s,path):
 cq.exporters.export(s,str(path)+'.step')
 cq.exporters.export(s,str(path)+'.stl',tolerance=.035,angularTolerance=.25)
all_manifest=[]; scene={}
for name,c in CFG.items():
 od=c['od']; opening=c['opening']; R=(od+opening)/4; r=(od-opening)/4
 tube=r*.91; cage=r*1.0; scale=od/15.8
 groups={}
 def put(g,m,shapes):
  groups.setdefault((g,m),[]).extend(shapes if isinstance(shapes,list) else [shapes])
 N=c['bays']; trim=c['trim']
 # Segmented metallic body — a broken, visibly articulated toroidal surface.
 for j in range(N):
  theta=j*360/N; width=360/N-1.25
  material='foil' if j%3==0 else ('navy' if j%3==1 else 'carbon')
  put('01_SEGMENTED_BODY',material,sector(R,tube,width,theta+.65))
  # thin isolation/cover strips create the alternating articulated appearance.
  put('02_SEAMS_AND_TRIM','gold',sector(R,tube+.025*scale,.85,theta-.42))
  # small high-contrast top and lateral cover/enclosure plates (visual only)
  for phi in [pi/4,-pi/4]:
   p=pt(R,tube*.98,radians(theta+width/2),phi)
   sh=box(.18*scale,.58*scale,.25*scale)
   sh=turn(sh,theta+width/2).translate(p)
   put('03_EQUIPMENT_DETAILS','silver' if j%2 else 'gold',sh)
 # Main cage. Longitudinal toroidal hoops follow meridian levels and cross-sectional ribs.
 for k in range(10):
  phi=2*pi*k/10; RR=R+cage*cos(phi);z=cage*sin(phi)
  put('04_LONGITUDINAL_HOOPS',trim,tor(RR,.037*scale,(0,0,z)))
 for j in range(N):
  t=2*pi*j/N; center=(R*cos(t),R*sin(t),0); axis=(-sin(t),cos(t),0)
  put('05_MERIDIONAL_RIBS',trim,tor(cage,.044*scale,center,axis))
 # Diagonal lattice. Slim discontinuous truss rods with alternating bay directions.
 for j in range(N):
  t0=2*pi*j/N; t1=2*pi*((j+1)%N)/N
  for k in [0,2,4,6,8]:
   p0=2*pi*k/10; p1=2*pi*(k+1)/10
   A,B=(pt(R,cage,t0,p0),pt(R,cage,t1,p1)) if (j+k)%2==0 else (pt(R,cage,t0,p1),pt(R,cage,t1,p0))
   put('06_LATTICE_BRACING',trim,rod(A,B,.018*scale))
 # Underlay location strips and small generic equipment blocks, visible through frame.
 for j in range(c['panels']):
  a=360*j/c['panels']+8
  for sgn in [1,-1]:
   put('07_EXTERIOR_PANELS','glass',turn(box(.17*scale,1.1*scale,.62*scale,(R+cage*.75,0,sgn*cage*.54)),a))
 for j in range(0,N,3):
  a=j*360/N
  put('07_EXTERIOR_PANELS','ceramic',turn(box(.19*scale,.48*scale,.44*scale,(R+cage*.64,0,cage*.75)),a))
 # Closed docking housing envelopes — appearance only, no interface geometry/tolerances.
 ro=R+cage
 for j in range(c['ports']):
  a=90*j+18
  for rad0,r0,h0,m in [(ro-.04*scale,.57*scale,.56*scale,'carbon'),(ro+.20*scale,.47*scale,.40*scale,'silver'),(ro+.46*scale,.38*scale,.29*scale,'gold'),(ro+.62*scale,.33*scale,.17*scale,'black')]:
   put('08_DOCKING_HOUSINGS',m,radial_cyl(rad0,0,a,r0,h0))
  put('08_DOCKING_HOUSINGS','silver',radial_ring(ro+.72*scale,0,a,.31*scale,.035*scale))
 # Small exterior instrument housings, visually distinct from large collars.
 for j in range(c['aux']):
  a=j*360/c['aux']+5
  put('09_INSTRUMENT_HOUSINGS','gold',radial_cyl(ro-.08*scale,.40*scale,a,.16*scale,.40*scale))
  put('09_INSTRUMENT_HOUSINGS','silver',radial_cyl(ro+.15*scale,.40*scale,a,.14*scale,.16*scale))
 # Solar and thermal external panel wings based on the founder sheet silhouette.
 for j in range(c['wing']):
  a=135+j*360/c['wing']; start=ro+.15*scale; L=3.2*scale; W=2.1*scale
  # one simple closed extension support and segmented colored panel cells.
  put('10_SOLAR_ARRAY_WINGS','silver',turn(box(.62*scale,.16*scale,.15*scale,(start+.05*scale,0,.48*scale)),a))
  for k in range(3):
   x=start+.48*scale+(k+.5)*L/3
   put('10_SOLAR_ARRAY_WINGS','gold',turn(box(L/3*.97,W,.075*scale,(x,0,.48*scale)),a))
   for ix in range(4):
    for iy in range(6):
     cx=x+(ix-1.5)*L/12; cy=(iy-2.5)*W/6
     put('10_SOLAR_ARRAY_WINGS','navy',turn(box(L/12*.9,W/6*.91,.035*scale,(cx,cy,.532*scale)),a))
  put('10_SOLAR_ARRAY_WINGS','carbon',turn(box(L,W*.10,.09*scale,(start+.48*scale+L/2,0,.43*scale)),a))
 # Radiator envelope: a coherent double-panel silhouette with visual striping.
 for a in [315,70]:
  L=2.8*scale; W=1.5*scale; x=ro+L/2+.3*scale
  put('11_RADIATOR_ENVELOPES','silver',turn(box(L,W,.09*scale,(x,0,-.55*scale)),a))
  for j in range(12):
   xx=x-L/2+(j+.5)*L/12
   put('11_RADIATOR_ENVELOPES','carbon',turn(box(L/12*.90,W*.88,.03*scale,(xx,0,-.49*scale)),a))
 # Common tunnel reference shown by the visible rim bands, not a functional guide.
 for z in [-r*.50,r*.50]:
  put('12_TUNNEL_RIM_ENVELOPES','silver',tor(opening/2+.10*scale,.065*scale,(0,0,z)))
 # Export each material group for colored assembly and convenient direct access.
 scene[name]=[]; full=cq.Assembly(name=name)
 for (label,material),pieces in groups.items():
  shape=comp(pieces); stem=f'{name}_{label}_{material}'
  export(shape,COMP/stem)
  full.add(shape,name=label+'_'+material,color=cq.Color(*MAT[material]))
  scene[name].append(dict(stl=stem+'.stl',label=label,material=material,color=MAT[material],count=len(pieces)))
  all_manifest.append([name,label,material,len(pieces),stem+'.step',stem+'.stl'])
 full.save(str(ASM/(name+'.step')))
 # Export a whole assembly mesh.
 cq.exporters.export(comp([s for g in groups.values() for s in g]),str(ASM/(name+'.stl')),tolerance=.045,angularTolerance=.28)
 print('CREATED',name,len(groups),'material groups',sum(len(v) for v in groups.values()),flush=True)
with (ROOT/'documentation'/'Component_Groups.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['assembly','subsystem','visual_material','solid_objects','step','stl']);w.writerows(all_manifest)
(ROOT/'documentation'/'scene.json').write_text(json.dumps(scene,indent=2))
