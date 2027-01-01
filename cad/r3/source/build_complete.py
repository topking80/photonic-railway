"""Photonic Railway system-level visual CAD reconstruction.
Source reference set documented in SOURCE_TRACEABILITY.md. All dimensions are approximate visual model units.
This is nonfunctional geometric visualization, not a manufacturing or flight design.
"""
from pathlib import Path
import json,csv,math
import cadquery as cq
R=Path(__file__).resolve().parents[1]; C=R/'components'; A=R/'assemblies'
OR=R/'orbital_R2'
C.mkdir(exist_ok=True);A.mkdir(exist_ok=True)
pi=math.pi
M={'white':(.76,.79,.80),'silver':(.43,.48,.53),'black':(.045,.052,.060),'gold':(.68,.39,.12),
'blue':(.025,.075,.17),'cyan':(.045,.29,.38),'red':(.50,.13,.09),'green':(.16,.25,.20),
'ground':(.20,.19,.17),'gray':(.26,.29,.31),'amber':(.78,.44,.11),'glass':(.08,.16,.24)}
S={}; SC={}; manifest=[]; sh_cache={}
def V(p):return cq.Vector(*p)
def b(a,d,h,p=(0,0,0)):return cq.Workplane('XY').box(a,d,h).val().translate(p)
def cy(r,h,p=(0,0,0),axis=(0,0,1),angle=360):
 q=tuple(p[i]-axis[i]*h/2 for i in range(3));return cq.Solid.makeCylinder(r,h,q,axis,angle)
def co(r1,r2,h,p=(0,0,0),axis=(0,0,1),angle=360):
 q=tuple(p[i]-axis[i]*h/2 for i in range(3));return cq.Solid.makeCone(r1,r2,h,q,axis,angle)
def sp(r,p=(0,0,0)):return cq.Solid.makeSphere(r,p)
def to(r,t,p=(0,0,0),axis=(0,0,1)):return cq.Solid.makeTorus(r,t,p,axis)
def ring(ro,ri,h,p=(0,0,0),axis=(0,0,1)):
 s=cq.Workplane('XY').circle(ro).circle(ri).extrude(h).val().translate((0,0,-h/2))
 if axis==(1,0,0):s=s.rotate((0,0,0),(0,1,0),90)
 elif axis==(0,1,0):s=s.rotate((0,0,0),(1,0,0),90)
 return s.translate(p)
def rot(s,d,axis=(0,0,1)):return s.rotate((0,0,0),axis,d)
def rod(a,b0,r):
 d=V(b0)-V(a)
 return cq.Solid.makeCylinder(r,d.Length,V(a),d.normalized())
def cp(xs):return cq.Compound.makeCompound(xs)
def cap(r,h,p,axis=(0,0,1)):
 # closed visual capsule; not vessel design
 return cp([cy(r,h,p,axis),sp(r,tuple(p[i]+axis[i]*h/2 for i in range(3))),sp(r,tuple(p[i]-axis[i]*h/2 for i in range(3)))])
def put(a,g,m,x):
 S.setdefault(a,{}).setdefault((g,m),[]).extend(x if isinstance(x,list) else [x])
def plate(p,l,w,z,angle=0,material='blue',unit=1.0):
 # visual solar/radiator plate: contrasting perimeter and inset tiles, no energy sizing.
 x,y,h=p
 def rr(s):return rot(s,angle).translate((x,y,h))
 frames=[rr(b(l,w,z))]
 cells=[rr(b(l/5*.90,w/4*.89,z*.30,((i-2)*l/5,(j-1.5)*w/4,z*.66))) for i in range(5) for j in range(4)]
 return frames,cells
def tiled(a,group,p,l,w,z,ang=0,mat='blue'):
 frames,cells=plate(p,l,w,z,ang);put(a,group,'gold',frames);put(a,group,mat,cells)
def framebox(a,group,center,dim,material='white'):
 x,y,z=center; L,W,H=dim
 put(a,group,material,b(L,W,H,center))
 for i in [-1,1]:
  for j in [-1,1]:
   put(a,group,'gold',b(.07*min(L,W),.07*min(L,W),H*1.06,(x+i*L*.48,y+j*W*.48,z)))
 for zz in [-1,1]:
  put(a,group,'black',[b(L*1.04,W*.055,H*.08,(x,y+i*W*.48,z+zz*H*.48)) for i in [-1,1]])
  put(a,group,'black',[b(L*.055,W*1.04,H*.08,(x+i*L*.48,y,z+zz*H*.48)) for i in [-1,1]])
def decorations(a,group,center,dim):
 x,y,z=center;L,W,H=dim
 for side in [-1,1]:
  for i in [-1,0,1]:
   put(a,group,'black',b(L*.2,.035*W,H*.48,(x+i*L*.26,y+side*W*.51,z)))
   put(a,group,'silver',b(L*.15,.045*W,H*.35,(x+i*L*.26,y+side*W*.535,z)))
# Earth LEO origin depot — generic space-station silhouette inspired by F-18.
a='A01_EARTH_ORBIT_DEPOT'
put(a,'main_spine','silver',cy(.55,8.0,axis=(1,0,0)))
for x in [-3,-1.5,0,1.5,3]:
 put(a,'module_enclosures','white',cy(.75,1.23,(x,0,0),(1,0,0)))
 put(a,'module_bands','gold',ring(.77,.65,.10,(x+.56,0,0),(1,0,0)))
for side in [-1,1]:
 put(a,'visiting_hub','silver',cy(.53,1.0,(side*4.45,0,0),(1,0,0)))
 put(a,'visiting_hub','black',cy(.40,.13,(side*4.98,0,0),(1,0,0)))
for x in [-2.1,2.1]:
 put(a,'backbone_truss','silver',[rod((x,-3.1,.22),(x,3.1,.22),.07),rod((x,-3.1,-.22),(x,3.1,-.22),.07)])
 for q in range(8):
  y=-2.9+q*.82
  put(a,'backbone_truss','silver',rod((x,y,-.22),(x,y+.62,.22),.045))
 for side in [-1,1]:
  for y in [side*3.6,side*5.3]:
   tiled(a,'solar_wing',(x,y,.1),1.65,1.45,.06)
for x in [-1.4,1.4]:
 put(a,'instrument_housings','gold',b(.75,.55,.70,(x,.55,.70)))
# Split outer fairing, F-38 visually referenced.
a='A02_SHELL_1_OUTER_FAIRING'
for k,ang in [(1,0),(2,180)]:
 sh=cy(2.2,3.85,(0,0,1.925),angle=176).cut(cy(2.05,3.9,(0,0,1.925),angle=176))
 nose=co(2.2,.18,2.45,(0,0,5.075),angle=176).cut(co(2.05,.12,2.47,(0,0,5.075),angle=176))
 put(a,'split_half_'+str(k),'white',[rot(sh,ang),rot(nose,ang)])
 for z in [.3,1.8,3.3]:
  put(a,'interior_bands','silver',rot(ring(2.20,2.03,.08,(0,0,z)),ang))
put(a,'base_adapter','gold',ring(2.33,1.9,.28,(0,0,.08)))
for i in range(12):
 put(a,'visible_external_fittings','black',rot(b(.16,.22,.15,(2.18,0,.2)),i*30))
# Cargo pods — distinct fleet outer envelopes based on F-33.
for a,accent in [('A06_PR_POD_001','gold'),('A07_PCS_2','blue'),('A08_CPC_3','cyan'),('A09_LWC_4','red')]:
 L=2.75;r=.72
 put(a,'pod_body','white',cy(r,L,(0,0,0),(1,0,0)))
 for side in [-1,1]:
  put(a,'end_caps','silver',co(.46 if side>0 else .72,.72 if side>0 else .46,.34,(side*(L/2+.15),0,0),(1,0,0)))
  put(a,'end_collar',accent,ring(.51,.33,.17,(side*(L/2+.40),0,0),(1,0,0)))
  put(a,'end_collar','black',cy(.32,.06,(side*(L/2+.51),0,0),(1,0,0)))
  for i in range(8):
   th=i*45
   put(a,'exterior_service_housings','silver',rot(b(.20,.16,.21,(side*1.12,0,r*.89)),th,(1,0,0)))
 for x in [-.9,0,.9]:
  put(a,'body_rim_bands',accent,ring(r+.025,r-.015,.045,(x,0,0),(1,0,0)))
 tiled(a,'solar_skin',(0,0,.73),1.12,.62,.034)
 for si in [-1,1]:
  put(a,'access_panels','gray',b(.95,.045,.45,(0,si*.70,.06)))
  put(a,'visual_guide_shoes','gold',[b(.23,.16,.20,(x,si*.52,-.51)) for x in [-1,1]])
 for x in [-.64,.64]:
  for y in [-.38,.38]:
   put(a,'surface_detail','black',b(.13,.11,.05,(x,y,.64)))
# Carriage / rail presentation module.
a='A10_POD_TRANSFER_CARRIAGE'
put(a,'carriage_base','silver',b(3.7,1.55,.2,(0,0,.43)))
for y in [-.77,.77]:
 put(a,'carriage_side_frame','gold',b(3.75,.13,.25,(0,y,.60)))
 for x in [-1.48,-.52,.52,1.48]:
  put(a,'wheel_envelopes','black',cy(.22,.20,(x,y,.24),(0,1,0)))
  put(a,'wheel_envelopes','silver',cy(.12,.21,(x,y,.24),(0,1,0)))
for y in [-.57,.57]:
 put(a,'track_envelope','gray',b(5.3,.12,.12,(0,y,.09)))
for x in [-2,-1,0,1,2]:
 put(a,'track_cross_member','silver',b(.12,1.5,.09,(x,0,.045)))
for x in [-1.43,1.43]:
 put(a,'visual_cradle','black',b(.36,1.25,.35,(x,0,.78)))
# Lander exterior, front access opening, ramp and 4 visual support-strut silhouettes (F-39).
a='A11_SHELL_5_LUNAR_LANDER'; z0=1.55
body=cy(2.0,2.3,(0,0,z0+1.10)); body=body.cut(b(1.58,2.6,1.95,(0,-1.51,z0+1.0)))
put(a,'main_body_envelope','white',body)
put(a,'upper_dome','white',co(2.0,1.52,.85,(0,0,z0+2.65)))
put(a,'upper_deck','silver',cy(1.54,.18,(0,0,z0+3.15)))
for z in [z0-.05,z0+2.27,z0+3.24]:
 put(a,'body_frame_rims','silver',ring(2.06 if z<z0+3 else 1.57,1.83 if z<z0+3 else 1.34,.08,(0,0,z)))
put(a,'upper_docking_envelope','gold',ring(.67,.46,.18,(0,0,z0+3.40)))
# subtle panel seams and gold closed equipment capsules
for ang in [25,70,110,155,205,250,290,335]:
 for zz in [z0+.35,z0+1.7,z0+2.50]:
  put(a,'surface_detail','silver',rot(b(.09,.54,.11,(2.00,0,zz)),ang))
for ang in [45,135,225,315]:
 tank=cap(.36,1.33,(2.04,0,z0+1.15))
 put(a,'side_equipment_capsules','gold',rot(tank,ang))
 for zz in [z0+.65,z0+1.66]:
  put(a,'capsule_bands','silver',rot(ring(.38,.34,.065,(2.04,0,zz)),ang))
for ang in [45,135,225,315]:
 t=math.radians(ang)
 P=(1.50*math.cos(t),1.50*math.sin(t),z0+.15); Q=(3.15*math.cos(t),3.15*math.sin(t),.18)
 put(a,'landing_support_visual','silver',[rod(P,Q,.085),rod((2.0*math.cos(t),2.0*math.sin(t),z0+.85),Q,.053)])
 put(a,'landing_feet','gold',cy(.43,.13,(Q[0],Q[1],.08)))
put(a,'cargo_bay_frame','black',[b(.12,.14,1.84,(x,-1.95,z0+1.0)) for x in [-.78,.78]])
put(a,'cargo_bay_floor','gray',b(1.47,1.55,.11,(0,-1,z0+.06)))
framebox(a,'cargo_crate_visual',(0,-.6,z0+.62),(1.05,.92,.95))
# static ramp visual, not a deployment mechanism
ramp=rot(b(1.5,3.65,.10),24,(1,0,0)).translate((0,-3.12,.87))
put(a,'cargo_ramp_visual','gray',ramp)
for i in range(13):
 y=-4.72+i*.25; z=.87+(y+3.12)*math.tan(math.radians(24))+.065
 put(a,'ramp_visual_treads','silver',rot(b(1.44,.07,.05),24,(1,0,0)).translate((0,y,z)))
for ang in [36,144,220,325]:
 put(a,'service_panel_visual','blue',rot(b(.07,.65,.48,(2.02,0,z0+1.54)),ang))
put(a,'mast_housings','silver',[cy(.07,1,(.35,.26,z0+3.65)),cy(.13,.3,(-.7,.35,z0+3.42))]);put(a,'mast_housings','glass',sp(.13,(.35,.26,z0+4.16)))
# Rover visual construction: accents, segmented tread wheels, solar roof, mast.
def wheel_set(a,x,y,z,r,w):
 put(a,'wheel_outer','black',cy(r,w,(x,y,z),(0,1,0)))
 put(a,'wheel_hub','silver',cy(r*.59,w*1.06,(x,y,z),(0,1,0)))
 put(a,'wheel_hub','gold',cy(r*.27,w*1.09,(x,y,z),(0,1,0)))
 for n in range(14):
  block=b(r*.36,w*.89,r*.12,(0,0,r*.98))
  put(a,'tread_visual','gray',rot(block,n*360/14,(0,1,0)).translate((x,y,z)))
def rover(a,L,W,H,scale,mode):
 r=.44*scale; zc=r; bodyz=r*1.85+H/2
 framebox(a,'chassis_enclosure',(0,0,bodyz),(L,W,H))
 decorations(a,'decorative_access_panels',(0,0,bodyz),(L,W,H))
 put(a,'underframe','black',b(L*.86,W*.85,H*.30,(0,0,bodyz-H*.58)))
 if mode!='paver':
  for x in [-L*.40,0,L*.40]:
   for side in [-1,1]:
    y=side*(W*.50+r*.43)
    wheel_set(a,x,y,zc,r,r*.52)
    put(a,'static_suspension_silhouette','gold',rod((x*.67,side*W*.35,bodyz-H*.42),(x,y,zc),r*.13))
 else:
  for side in [-1,1]:
   yy=side*(W*.51+r*.58)
   put(a,'track_envelope','black',b(L*.96,r*.98,r*1.18,(0,yy,zc)))
   for x in [-L*.39,-L*.13,L*.13,L*.39]:wheel_set(a,x,yy,zc,r*.76,r*.82)
   for x in [L*(i/12-.5) for i in range(13)]:
    put(a,'track_pad_silhouette','gray',[b(.12*scale,r*1.02,.07*scale,(x,yy,.12*scale)),b(.12*scale,r*1.02,.07*scale,(x,yy,r*1.90))])
 tiled(a,'solar_roof',(0,0,bodyz+H*.58),L*.84,W*.84,.045*scale)
 # camera mast, closed electronics housings and soft exterior features
 mx=-L*.18
 put(a,'sensor_mast','silver',[cy(.06*scale,.85*scale,(mx,0,bodyz+H*.5+.42*scale)),b(.46*scale,.20*scale,.25*scale,(mx,0,bodyz+H*.5+.85*scale))])
 for side in [-1,1]:
  put(a,'sensor_mast','glass',cy(.082*scale,.035*scale,(mx+.23*scale,side*.10*scale,bodyz+H*.5+.85*scale),(1,0,0)))
  put(a,'roof_details','black',cy(.018*scale,.44*scale,(-L*.40,side*W*.33,bodyz+H*.67+.2*scale)))
 for y in [-W*.30,W*.30]:
  put(a,'bumper_sensor','gold',b(.14*scale,.28*scale,.25*scale,(L*.51,y,bodyz)))
  put(a,'bumper_sensor','glass',cy(.085*scale,.055*scale,(L*.60,y,bodyz),(1,0,0)))
 if mode in ['excavator','handler','service']:
  x0=L*.30;z0=bodyz+H*.5
  points=[(x0,0,z0),(x0+L*.43,0,z0+.88*scale),(x0+L*.74,0,z0+.35*scale),(x0+L*.84,0,z0-.42*scale)]
  for p,q in zip(points,points[1:]):
   put(a,'tool_arm_silhouette','gold',rod(p,q,.12*scale))
   put(a,'tool_arm_silhouette','silver',rod((p[0],-.10*scale,p[2]),(q[0],-.10*scale,q[2]),.055*scale))
  for p in points:
   put(a,'tool_arm_silhouette','black',cy(.15*scale,.22*scale,p,(0,1,0)))
  end=points[-1]
  if mode=='excavator':
   put(a,'tool_envelope','gray',b(.50*scale,.62*scale,.40*scale,(end[0]+.1*scale,0,end[2]-.1*scale)))
  elif mode=='handler':
   put(a,'cargo_envelope','white',b(.55*scale,.58*scale,.60*scale,(end[0],0,end[2]-.44*scale)))
  else:
   put(a,'utility_tool_envelope','white',b(.36*scale,.45*scale,.45*scale,(end[0],0,end[2]-.22*scale)))
 if mode=='paver':
  put(a,'front_tool_head','silver',cy(.31*scale,W*1.28,(L*.65,0,r*.85),(0,1,0)))
  for n in range(9):put(a,'front_tool_visual_ribs','gold',ring(.33*scale,.30*scale,.055*scale,(L*.65,(n-4)*W/7,r*.85),(0,1,0)))
for a,L,W,H,s,mode in [('A12_DR_1_SCOUT',1.85,1.15,.52,.72,'scout'),('A13_DR_2_EXCAVATOR',2.22,1.41,.67,.95,'excavator'),('A14_DR_3_PAVER',2.18,1.45,.72,.96,'paver'),('A15_DR_4_HANDLER',2.25,1.48,.62,.98,'handler'),('A16_DR_5_SERVICE',2.30,1.45,.70,1.05,'service')]:
 rover(a,L,W,H,s,mode)
# Surface LAN node reference (PR-LSN-001), closed housing and visible array.
a='A17_PR_LSN_001_NETWORK_NODE'
framebox(a,'electronics_housing',(0,0,.55),(.85,.85,.68))
for ang in [45,135,225,315]:
 q=radians=math.radians(ang); xy=(.63*math.cos(q),.63*math.sin(q))
 put(a,'support_visual','gold',rod((.33*math.cos(q),.33*math.sin(q),.37),(xy[0],xy[1],.11),.045))
 put(a,'feet_visual','black',cy(.14,.07,(xy[0],xy[1],.05)))
 # upright panel silhouette; orientation aesthetic only
 s=rot(b(.5,.06,.54,(0,0,0)),ang).translate((.62*math.cos(q),.62*math.sin(q),.66))
 put(a,'solar_wings','blue',s)
put(a,'instrument_mast','silver',cy(.04,1.25,(.34,.15,1.14)))
put(a,'instrument_mast','gold',sp(.075,(.34,.15,1.80)))
put(a,'dish_surface','silver',co(.09,.42,.17,(-.12,0,1.13)))
put(a,'dish_surface','gold',ring(.43,.40,.05,(-.12,0,1.24)))
put(a,'dish_feed_visual','black',cy(.055,.22,(-.12,0,1.34)))
# Power pack — reference Rev I layout, sealed symbolic modules, no plumbing.
a='A18_PR_POWER_002'
put(a,'platform','gray',b(3.6,1.7,.16,(0,0,.20)))
for x in [-1.55,-.9,1.55]:
 for y in [-.68,.68]:put(a,'frame','silver',b(.055,.055,1.58,(x,y,.98)))
 for y in [-.73,.73]:put(a,'frame','silver',b(.055,.08,.08,(x,y,1.77)))
for x,clr in [(-1.18,'cyan'),(-.53,'red')]:
 put(a,'storage_envelopes','silver',cap(.30,.86,(x,0,.95)))
 put(a,'storage_identification_bands',clr,ring(.308,.29,.15,(x,0,.94)))
for x,z,lab in [(.12,.60,'buffer_battery'),(.12,1.35,'electrolyzer_enclosure'),(.78,.60,'electronics_enclosure'),(.78,1.35,'fuel_cell_enclosure')]:
 framebox(a,lab,(x,0,z),(.57,1.12,.62),'silver')
for y in [-.45,0,.45]:
 put(a,'thermal_enclosure','black',b(.34,.27,1.48,(1.44,y,1.0)))
 for z in [.38,.70,1.02,1.34,1.65]:put(a,'thermal_enclosure','silver',b(.38,.30,.025,(1.44,y,z)))
# Surface tower, cargo store, water/power/ISRU envelopes and shelter modules.
a='A19_COMMS_TOWER'
put(a,'tower_base','gold',b(1.45,1.45,.14,(0,0,.07)))
for xx,yy in [(-.5,-.5),(-.5,.5),(.5,-.5),(.5,.5)]:
 put(a,'tower_lattice','silver',rod((xx,yy,.14),(xx*.24,yy*.24,4.5),.037))
for j in range(8):
 z=.30+j*.52; r=.5*(1-z/5)+.10
 put(a,'tower_lattice','gold',[rod((-r,-r,z),(r,-r,z),.025),rod((r,-r,z),(r,r,z),.025),rod((r,r,z),(-r,r,z),.025),rod((-r,r,z),(-r,-r,z),.025)])
put(a,'dish_envelope','silver',co(.1,.73,.28,(0,0,4.62)))
put(a,'instrument_box','black',b(.52,.46,.42,(0,0,4.32)))
a='A20_SOLAR_TOWER'
put(a,'tower_base','silver',b(1.5,1.5,.14,(0,0,.07)));put(a,'mast','gold',b(.12,.12,4.65,(0,0,2.3)))
put(a,'panel_frame','silver',b(.12,2.25,2.6,(0,0,3.5)))
for i in range(5):
 for j in range(6):
  put(a,'solar_segments','blue',b(.04,.40,.39,(.08,(i-2)*.43,2.35+j*.46)))
a='A21_HABITAT_AND_SHELTER'
put(a,'central_envelope','white',cy(1.05,2.3,(0,0,1.3),(1,0,0)))
for xx in [-1.15,1.15]:
 put(a,'end_cap','silver',sp(1.05,(xx,0,1.3)))
for xx in [-1.0,-.5,0,.5,1.0]:
 put(a,'cover_bands','gold',ring(1.07,1.02,.06,(xx,0,1.3),(1,0,0)))
put(a,'windows_housing','glass',[b(.40,.055,.37,(xx,-.98,1.50)) for xx in [-1.05,0,1.05]])
put(a,'frame_supports','gray',[b(.26,1.40,.36,(xx,0,.22)) for xx in [-.87,.87]])
a='A22_CRYO_WATER_AND_ISRU_DEPOT'
for x,clr in [(-1.8,'cyan'),(-.6,'red'),(.6,'blue')]:
 put(a,'sealed_storage_envelopes','silver',cap(.47,1.15,(x,0,1.15)))
 put(a,'identification_bands',clr,ring(.48,.46,.14,(x,0,1.15)))
framebox(a,'ISRU_equipment_enclosure',(1.9,0,1.0),(1.65,1.35,1.95),'white')
decorations(a,'ISRU_equipment_detail',(1.9,0,1.0),(1.65,1.35,1.95))
put(a,'equipment_skid','gray',b(5.3,1.65,.14,(.05,0,.075)))
a='A23_CARGO_YARD_HARDWARE'
for x in [-1.5,0,1.5]:
 for y in [-.60,.60]:framebox(a,'cargo_crates',(x,y,.52),(1.15,.92,.98))
put(a,'cargo_rack','silver',b(4.9,1.8,.15,(0,0,.085)))
for x in [-2.45,2.45]:
 for y in [-.86,.86]:put(a,'rack_posts','gold',b(.07,.07,1.8,(x,y,.90)))
for y in [-.86,.86]:put(a,'rack_frame','silver',b(4.9,.07,.07,(0,y,1.8)))
a='A24_MIRROR_COMMUNICATIONS_ARRAY'
put(a,'instrument_base','black',b(2.75,1.5,.28))
for x in [-.81,0,.81]:
 put(a,'optical_housing','gold',cy(.38,.6,(x,0,.40)))
 put(a,'mirror_face','silver',cy(.33,.06,(x,0,.72)))
 put(a,'visual_collar','silver',ring(.38,.33,.045,(x,0,.77)))
put(a,'backup_RF_housing','silver',co(.12,.40,.22,(0,-.66,.45)))
put(a,'navigation_housing','cyan',b(.48,.30,.30,(.98,-.53,.28)))
# save each subassembly with grouped named solids and colored assembly
def save_group_shape(s,stem):
 cq.exporters.export(s,str(stem)+'.step')
 cq.exporters.export(s,str(stem)+'.stl',tolerance=.035,angularTolerance=.26)
def export_assembly(name,g):
 asm=cq.Assembly(name=name); scene=[]; solids=[]
 for (label,mat),ls in g.items():
  shape=cp(ls);stem=name+'_'+label+'_'+mat
  save_group_shape(shape,C/stem)
  asm.add(shape,name=label+'_'+mat,color=cq.Color(*M[mat]))
  scene.append({'file':str((C/(stem+'.stl')).relative_to(R)),'name':label+'_'+mat,'color':M[mat],'material':mat,'pos':[0,0,0],'rot':[0,0,0]})
  manifest.append([name,label,mat,len(ls),str((C/(stem+'.step')).relative_to(R))])
  solids.append(shape); sh_cache[str((C/(stem+'.stl')).relative_to(R))]=shape
 asm.save(str(A/(name+'.step')))
 cq.exporters.export(cp(solids),str(A/(name+'.stl')),tolerance=.055,angularTolerance=.28)
 SC[name]=scene;print('BUILT',name,len(g),sum(len(v) for v in g.values()),flush=True)
for name,g in S.items():export_assembly(name,g)
# Add the three R2 reference-rebuilt orbital shell variants to the main catalog.
orb=json.loads((OR/'documentation'/'scene.json').read_text())
for key,old in zip(['A03_SHELL_2_EML_1','A04_SHELL_3_EML_2','A05_SHELL_4_LLO'],['SHELL_2_EML_1','SHELL_3_EML_2','SHELL_4_LLO']):
 SC[key]=[{'file':'orbital_R2/components/'+q['stl'],'name':q['label']+'_'+q['material'],'color':q['color'],'material':q['material'],'pos':[0,0,0],'rot':[0,0,0]} for q in orb[old]]
 # reusing exact R2 assembly files in orbital_R2, no redundant export.
 for q in orb[old]:manifest.append([key,q['label'],q['material'],q['count'],'orbital_R2/components/'+q['stl'].replace('.stl','.step')])
# Compound scene placements. Position is only for reviewing system architecture; no real geographic distances.
def place_list(target,key,position=(0,0,0),angles=(0,0,0)):
 target.extend([{**r,'name':key+'__'+r['name'],'pos':[r['pos'][0]+position[0],r['pos'][1]+position[1],r['pos'][2]+position[2]],'rot':list(angles)} for r in SC[key]])
def save_composite(name,records,step=True):
 SC[name]=records
 if not step:return
 asm=cq.Assembly(name=name)
 for i,q in enumerate(records):
  f=q['file']
  if f not in sh_cache:sh_cache[f]=cq.importers.importStep(str(R/f.replace('.stl','.step'))).val()
  s=sh_cache[f]
  for axis,d in zip([(1,0,0),(0,1,0),(0,0,1)],q['rot']):
   if d:s=rot(s,d,axis)
  s=s.translate(tuple(q['pos']))
  asm.add(s,name=f'{i+1:04d}_'+q['name'],color=cq.Color(*q['color']))
 asm.save(str(A/(name+'.step')))
 print('BUILT',name,len(records),'groups',flush=True)
# Surface base as one completed arrangement, with droids and deployed landing assets.
a='A25_LUNAR_BASE_S0_S5'; base=[]
# ground hardware: lander pad, berm, access yard, paths
S[a]={}
put(a,'landing_pad','gray',cy(4.6,.12,(-8,0,.06)));put(a,'landing_pad_marking','gold',ring(4.2,4.10,.035,(-8,0,.14)))
for ang in [0,45,90,135,180,225,270,315]:
 ar=math.radians(ang);put(a,'berm_visual','ground',rot(b(3.4,.65,.38),ang+90).translate((-8+5.05*math.cos(ar),5.05*math.sin(ar),.19)))
put(a,'access_path','gray',b(9.5,1.7,.08,(-.7,0,.04)))
put(a,'cargo_yard_surface','gray',b(9.6,6,.08,(9,-6,.04)))
export_assembly(a,S[a]);base.extend(SC[a])
place_list(base,'A11_SHELL_5_LUNAR_LANDER',(-8,0,.13))
for key,pos,ang in [
 ('A21_HABITAT_AND_SHELTER',(2,4,0),(0,0,0)),('A21_HABITAT_AND_SHELTER',(6,4,0),(0,0,90)),
 ('A18_PR_POWER_002',(7.5,-.3,0),(0,0,0)),('A22_CRYO_WATER_AND_ISRU_DEPOT',(12,1.9,0),(0,0,0)),
 ('A23_CARGO_YARD_HARDWARE',(9,-6,.09),(0,0,0)),('A23_CARGO_YARD_HARDWARE',(9,-8.3,.09),(0,0,0)),
 ('A19_COMMS_TOWER',(4,-2.3,0),(0,0,0)),('A20_SOLAR_TOWER',(12,4.6,0),(0,0,0)),('A20_SOLAR_TOWER',(15,4.6,0),(0,0,0)),
 ('A20_SOLAR_TOWER',(18,4.6,0),(0,0,0)),('A12_DR_1_SCOUT',(-2,3,0),(0,0,25)),
 ('A13_DR_2_EXCAVATOR',(3,-6,.10),(0,0,25)),('A14_DR_3_PAVER',(1,-3,0),(0,0,10)),
 ('A15_DR_4_HANDLER',(6,-8,.10),(0,0,-25)),('A16_DR_5_SERVICE',(-2,-2,0),(0,0,0))]:
 place_list(base,key,pos,ang)
for pos in [(-3,5,0),(15,-3,0),(17,8,0),(1,7,0)]:place_list(base,'A17_PR_LSN_001_NETWORK_NODE',pos)
save_composite('A25_LUNAR_BASE_COMPLETE',base)
# Pod fleet and droid fleet assembled review configurations.
pods=[]
for i,key in enumerate(['A06_PR_POD_001','A07_PCS_2','A08_CPC_3','A09_LWC_4']):place_list(pods,key,((i-1.5)*4,0,0))
place_list(pods,'A10_POD_TRANSFER_CARRIAGE',(0,-3,0));save_composite('A26_TRANSPORT_FLEET',pods)
droids=[]
for i,key in enumerate(['A12_DR_1_SCOUT','A13_DR_2_EXCAVATOR','A14_DR_3_PAVER','A15_DR_4_HANDLER','A16_DR_5_SERVICE']):place_list(droids,key,((i-2)*5.3,0,0))
save_composite('A27_DROID_FLEET',droids)
# One full master architecture. Orbital elements spatially separated for visual overview.
master=[]
place_list(master,'A01_EARTH_ORBIT_DEPOT',(-40,0,10))
place_list(master,'A02_SHELL_1_OUTER_FAIRING',(-40,-14,0))
place_list(master,'A03_SHELL_2_EML_1',(-20,0,9),(0,90,0))
place_list(master,'A04_SHELL_3_EML_2',(-1,0,8),(0,90,0))
place_list(master,'A05_SHELL_4_LLO',(17,0,3))
# Include transport examples between nodes and the complete surface system.
for i,key in enumerate(['A06_PR_POD_001','A07_PCS_2','A08_CPC_3','A09_LWC_4']):
 place_list(master,key,(-30+i*13,0,8))
place_list(master,'A10_POD_TRANSFER_CARRIAGE',(-28,-13,0))
place_list(master,'A24_MIRROR_COMMUNICATIONS_ARRAY',(-20,-12,0))
for q in base:master.append({**q,'pos':[q['pos'][0]+29,q['pos'][1]-14,q['pos'][2]],'name':'LUNAR_BASE__'+q['name']})
save_composite('MASTER_PHOTONIC_RAILWAY_R3',master)
# Teardown: separate major assemblies into a non-sequential review layout, all named.
teardown=[]
layout=[('A01_EARTH_ORBIT_DEPOT',(-30,20,0)),('A02_SHELL_1_OUTER_FAIRING',(-13,20,0)),
('A03_SHELL_2_EML_1',(5,20,0)),('A04_SHELL_3_EML_2',(28,20,0)),('A05_SHELL_4_LLO',(48,20,0)),
('A06_PR_POD_001',(-30,4,0)),('A07_PCS_2',(-24,4,0)),('A08_CPC_3',(-18,4,0)),('A09_LWC_4',(-12,4,0)),
('A10_POD_TRANSFER_CARRIAGE',(-5,4,0)),('A11_SHELL_5_LUNAR_LANDER',(7,4,0)),('A24_MIRROR_COMMUNICATIONS_ARRAY',(19,4,0)),
('A12_DR_1_SCOUT',(-30,-9,0)),('A13_DR_2_EXCAVATOR',(-24,-9,0)),('A14_DR_3_PAVER',(-17,-9,0)),
('A15_DR_4_HANDLER',(-10,-9,0)),('A16_DR_5_SERVICE',(-3,-9,0)),('A17_PR_LSN_001_NETWORK_NODE',(5,-9,0)),
('A18_PR_POWER_002',(10,-9,0)),('A19_COMMS_TOWER',(16,-9,0)),('A20_SOLAR_TOWER',(20,-9,0)),
('A21_HABITAT_AND_SHELTER',(25,-9,0)),('A22_CRYO_WATER_AND_ISRU_DEPOT',(32,-9,0)),('A23_CARGO_YARD_HARDWARE',(39,-9,0))]
for key,p in layout:place_list(teardown,key,p)
save_composite('TEARDOWN_SYSTEM_ASSEMBLIES',teardown)
# True separated visual component-group configurations. No disassembly instructions/kinematics.
for key in ['A03_SHELL_2_EML_1','A11_SHELL_5_LUNAR_LANDER','A06_PR_POD_001','A13_DR_2_EXCAVATOR','A17_PR_LSN_001_NETWORK_NODE','A18_PR_POWER_002']:
 records=[];groups={}
 for q in SC[key]:
  g=q['name'].rsplit('_',1)[0];groups.setdefault(g,[]).append(q)
 for i,(g,ls) in enumerate(groups.items()):
  # Spread out major visual groups as a parts catalog.
  row=i//5;col=i%5;size=20 if key=='A03_SHELL_2_EML_1' else (7 if key=='A11_SHELL_5_LUNAR_LANDER' else 4)
  for q in ls:records.append({**q,'pos':[(col-2)*size,-row*size,0]})
 save_composite('TEARDOWN_'+key,records)
# Save source traceability and scene inventory.
(R/'documentation'/'scene.json').write_text(json.dumps(SC,indent=2))
with (R/'documentation'/'Part_Group_Register.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['assembly','component_group','visual_material','geometry_object_count','step_path']);w.writerows(manifest)
with (R/'documentation'/'System_Teardown_Layout.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['assembly','display_X','display_Y','display_Z']);w.writerows([[key,*p] for key,p in layout])
print('COMPLETE',len(SC),'assemblies / configurations;',len(manifest),'groups',flush=True)
