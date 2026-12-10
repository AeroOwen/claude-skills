import FreeCAD as App, Part, math, JointObject, UtilsAssembly
from FreeCAD import Vector as V, Placement, Rotation
doc=App.ActiveDocument
asm=doc.addObject("Assembly::AssemblyObject","Assemblatge"); asm.Type="Assembly"
jg=UtilsAssembly.getJointGroup(asm)
links={}
def mk(bodyname,label,pl=Placement()):
    b=doc.getObject(bodyname); l=doc.addObject("App::Link","L_"+label); l.LinkedObject=b; l.Placement=pl; l.Label=label
    asm.addObject(l); links[label]=l; b.Visibility=False; return l
mk("Placa","Placa"); mk("BasePosterior","BasePosterior")
for i,(x,y) in enumerate([(14.0,21.0),(-14.0,21.0),(14.0,-21.0),(-14.0,-21.0)]):
    mk("CargolAncoratge","Cargol_%d"%(i+1)); links["Cargol_%d"%(i+1)].Placement=Placement(V(x-14.0,y-21.0,0),Rotation())
for n in ["Vermell","Brac","PassadorX","EspigaX","VolanderaX","TuercaX","PassadorY","VolanderaY","TuercaY"]: mk(n,n)
mk("PassadorAletes","PassadorAletesX"); mk("PassadorAletes","PassadorAletesY",Placement(V(27.6,24.2,0),Rotation()))
doc.recompute()
def ground(label):
    j=jg.newObject("App::FeaturePython","G_"+label)
    JointObject.GroundedJoint(j,links[label]); JointObject.ViewProviderGroundedJoint(j.ViewObject) if hasattr(JointObject,"ViewProviderGroundedJoint") else None
for k in ["Placa","BasePosterior","Cargol_1","Cargol_2","Cargol_3","Cargol_4","Vermell","PassadorX","EspigaX","VolanderaX","TuercaX","PassadorY","VolanderaY","TuercaY","PassadorAletesX","PassadorAletesY"]: ground(k)
def circ_edge(label, cen, r, axis):
    sh=links[label].Shape
    for i,e in enumerate(sh.Edges):
        c=e.Curve
        if c.TypeId=="Part::GeomCircle" and abs(c.Radius-r)<1e-4 and c.Center.distanceToPoint(V(*cen))<1e-4 and abs(abs(c.Axis.dot(V(*axis)))-1)<1e-6:
            return "Edge%d"%(i+1)
    raise Exception("no edge %s %s %s"%(label,cen,r))
def joint(name,typ,la,ea,lb,eb,d):
    j=jg.newObject("App::FeaturePython",name); JointObject.Joint(j,typ); JointObject.ViewProviderJoint(j.ViewObject)
    j.Reference1=(links[la],[ea,ea]); j.Placement1=j.Proxy.findPlacement(j,j.Reference1,0)
    j.Reference2=(links[lb],[eb,eb]); j.Placement2=j.Proxy.findPlacement(j,j.Reference2,1)
    return j
def ok(labels):
    return all(links[l].Placement.Base.Length<1e-3 and links[l].Placement.Rotation.Angle<1e-4 for l in labels)
def tune(j,movers):
    """prova offsets (z i rotacio) fins que els mobils queden a casa"""
    for z in ([0]+[s*abs(j.Offset2.Base.z) for s in (1,-1)]):
        pass
def try_offsets(j,movers,d):
    for dz in (d,-d):
        for ang in (0,90,180,270):
            j.Offset2=Placement(V(0,0,dz),Rotation(V(0,0,1),ang))
            doc.recompute(); asm.solve()
            if ok(movers): return (dz,ang)
    return None
# --- J_Y: Brac (taladre galta y=11.4) <-> PassadorY (extrem y=20)
eB=circ_edge("Brac",(0,11.4,18),4.2,(0,1,0))
JY=joint("J_Passador_Y",1,"Brac",eB,"PassadorY",circ_edge("PassadorY",(0,28.7,18),4,(0,1,0)),17.3)
print("JY",try_offsets(JY,["Brac"],17.3))
doc.recompute(); print("solve",asm.solve())
for n,l in links.items(): print(n, l.Placement)
