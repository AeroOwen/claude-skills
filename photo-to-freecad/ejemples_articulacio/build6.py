import FreeCAD as App, Part, Sketcher, math
from FreeCAD import Vector as V, Placement, Rotation
for n in list(App.listDocuments()):
    if n=="Articulacio": App.closeDocument(n)
doc = App.newDocument("Articulacio")

# ---------- Parametres (mm) ----------
PAR = [
 ("plate_w",46,"Placa fixa amplada X (4,6 cm; hipotesi cm)"),
 ("plate_l",60,"Placa fixa llarg Y (6 cm)"),
 ("plate_t",5,"Gruix placa (ESTIMAT)"),
 ("corner_R",8,"Radi cantonada placa (ESTIMAT historic)"),
 ("anch_edge",9.4,"Centre cargol -> vora placa (0,94 cm, derivada, assignacio provisional)"),
 ("anch_d",8,"Dia. espiga ancoratge (ESTIMAT; simbol O de la foto no fixa rosca)"),
 ("hole_d",8.4,"Dia. forat pas (ESTIMAT)"),
 ("hex_d",12,"Dia. circumscrit cap hexagonal (lectura O1,2)"),
 ("head_h",5,"Alcada cap hexagonal (ESTIMAT)"),
 ("boss_d",15.6,"Ressalt concentric dia. (ESTIMAT historic)"),
 ("boss_h",3,"Ressalt alcada (ESTIMAT historic)"),
 ("base_w",100,"Base posterior X (maqueta, disseny)"),
 ("base_l",110,"Base posterior Y (maqueta, disseny)"),
 ("base_t",8,"Base posterior gruix (maqueta, disseny)"),
 ("supp_h",21.8,"Barrilet/suport central llarg Y entre orelles (2,18 cm)"),
 ("ear_w",16,"Amplada orelles placa X (ESTIMAT)"),
 ("ear_z",27,"Alcada orelles sobre placa (ESTIMAT)"),
 ("barrel_d",20,"Dia. barrilet (ESTIMAT)"),
 ("tongue_t",8,"Gruix llengua barrilet (ESTIMAT)"),
 ("arm_w",21.7,"Amplada braç al pivot (2,17 cm)"),
 ("arm_t",14,"Gruix braç (ESTIMAT; foto: peça gruixuda de fosa)"),
 ("arm_len",90,"Llarg braç des del pivot (ESTIMAT, truncat maqueta)"),
 ("pivT_x",-15.0,"X eix transversal T = ancoratge dret - 28,6 (derivada: 13,6-28,6)"),
 ("pinP_x",10,"X eix passador P (ESTIMAT; barrilet a la dreta de T)"),
 ("pinP_z",21,"Z eix passador P (ESTIMAT)"),
 ("lug_t",3.2,"Gruix galtes forquilla (ESTIMAT)"),
 ("fork_gap",0.3,"Joc lateral forquilla/suport (ESTIMAT)"),
 ("washer_d",15,"Volandera passador (O1,5 cm, fletxa 'arandela')"),
 ("washer_t",1.5,"Gruix volandera (ESTIMAT)"),
 ("pinX_z",14,"Z eix X (passador del cavallet, croquis usuari)"),
 ("pinY_z",30,"Z eix Y (passador del braç)"),
]
ss = doc.addObject("Spreadsheet::Sheet","Params")
for i,(n,v,c) in enumerate(PAR, start=1):
    ss.set(f"A{i}",n); ss.set(f"B{i}",str(v)); ss.set(f"C{i}",c); ss.setAlias(f"B{i}",n)
doc.recompute()
p = {n:v for n,v,_ in PAR}

def body(name):
    b = doc.addObject("PartDesign::Body",name); return b
def plane(b,which):
    return [o for o in b.Origin.OriginFeatures if o.Role==which+"_Plane"][0]
def sk_at(b, which, off, name):
    """which XY: z=off ; XZ: y=off ; YZ: x=off"""
    sk = b.newObject("Sketcher::SketchObject",name)
    sk.AttachmentSupport=[(plane(b,which),"")]; sk.MapMode="FlatFace"
    z = {"XY":off,"XZ":-off,"YZ":off}[which]
    sk.AttachmentOffset = Placement(V(0,0,z),Rotation())
    return sk
def rect(sk,x0,y0,x1,y1,tag,bind=None):
    g=[sk.addGeometry(Part.LineSegment(V(a),V(b))) for a,b in
       [((x0,y0,0),(x1,y0,0)),((x1,y0,0),(x1,y1,0)),((x1,y1,0),(x0,y1,0)),((x0,y1,0),(x0,y0,0))]]
    C=Sketcher.Constraint
    for i in range(4): sk.addConstraint(C("Coincident",g[i],2,g[(i+1)%4],1))
    sk.addConstraint(C("Horizontal",g[0])); sk.addConstraint(C("Horizontal",g[2]))
    sk.addConstraint(C("Vertical",g[1])); sk.addConstraint(C("Vertical",g[3]))
    names=[]
    i=sk.addConstraint(C("DistanceX",-1,1,g[0],1,x0)); sk.renameConstraint(i,tag+"_x0")
    i=sk.addConstraint(C("DistanceY",-1,1,g[0],1,y0)); sk.renameConstraint(i,tag+"_y0")
    i=sk.addConstraint(C("DistanceX",g[0],1,g[0],2,x1-x0)); sk.renameConstraint(i,tag+"_w")
    i=sk.addConstraint(C("DistanceY",g[1],1,g[1],2,y1-y0)); sk.renameConstraint(i,tag+"_h")
    return g
def circ(sk,cx,cy,d,tag):
    g=sk.addGeometry(Part.Circle(V(cx,cy,0),V(0,0,1),d/2)); C=Sketcher.Constraint
    i=sk.addConstraint(C("DistanceX",-1,1,g,3,cx)); sk.renameConstraint(i,tag+"_cx")
    i=sk.addConstraint(C("DistanceY",-1,1,g,3,cy)); sk.renameConstraint(i,tag+"_cy")
    i=sk.addConstraint(C("Diameter",g,d)); sk.renameConstraint(i,tag+"_d")
    return g
def hexa(sk,cx,cy,d,tag):
    R=d/2; pts=[V(cx+R*math.cos(math.radians(60*k)),cy+R*math.sin(math.radians(60*k)),0) for k in range(6)]
    g=[sk.addGeometry(Part.LineSegment(pts[k],pts[(k+1)%6])) for k in range(6)]
    cg=sk.addGeometry(Part.Circle(V(cx,cy,0),V(0,0,1),R),True); C=Sketcher.Constraint
    for k in range(6):
        sk.addConstraint(C("Coincident",g[k],2,g[(k+1)%6],1)); sk.addConstraint(C("PointOnObject",g[k],1,cg))
    for k in range(1,6): sk.addConstraint(C("Equal",g[0],g[k]))
    sk.addConstraint(C("Vertical",g[0]))
    i=sk.addConstraint(C("DistanceX",-1,1,cg,3,cx)); sk.renameConstraint(i,tag+"_cx")
    i=sk.addConstraint(C("DistanceY",-1,1,cg,3,cy)); sk.renameConstraint(i,tag+"_cy")
    i=sk.addConstraint(C("Diameter",cg,d)); sk.renameConstraint(i,tag+"_d")
    return g
def bind(sk,cname,alias,neg=False):
    sk.setExpression("Constraints."+cname, ("-" if neg else "")+"Params."+alias)
def pad(b,sk,L,name,rev=False,mid=False):
    f=b.newObject("PartDesign::Pad",name); f.Profile=sk; f.Length=L; f.Reversed=rev; f.Midplane=mid
    sk.Visibility=False; doc.recompute(); return f
def pocket(b,sk,name,L=None,through=False,rev=False,mid=False):
    f=b.newObject("PartDesign::Pocket",name); f.Profile=sk
    if through: f.Type=1
    else: f.Length=L
    f.Reversed=rev; f.Midplane=mid; sk.Visibility=False; doc.recompute(); return f
def expr(f,prop,e): f.setExpression(prop,e)

Z=lambda b: b.Shape.BoundBox

Z=lambda b: b.Shape.BoundBox
C=Sketcher.Constraint
def poly_arc_profile(s, items):
    ids=[]
    for it in items:
        if it[0]=="L": ids.append(s.addGeometry(Part.LineSegment(V(*it[1],0),V(*it[2],0))))
        else: ids.append(s.addGeometry(Part.Arc(V(*it[1],0),V(*it[2],0),V(*it[3],0))))
    def ep(g,i):
        G=s.Geometry[g]; return G.StartPoint if i==1 else G.EndPoint
    done=set()
    for x in ids:
        for y in ids:
            if x<y:
                for i in (1,2):
                    for j in (1,2):
                        if ep(x,i).distanceToPoint(ep(y,j))<1e-6 and (x,i) not in done and (y,j) not in done:
                            s.addConstraint(C("Coincident",x,i,y,j)); done.add((x,i)); done.add((y,j))
    return ids
AX,AY=13.6,20.6
ZX,ZY=14.0,30.0
# ======= PLACA FIXA amb cavallet (dos muntants a +-X que porten el passador X)
b=body("Placa")
s=sk_at(b,"XY",0,"SkPlaca"); rect(s,-23,-30,23,30,"pl"); bind(s,"pl_w","plate_w"); bind(s,"pl_h","plate_l")
s.setExpression("Constraints.pl_x0","-Params.plate_w/2"); s.setExpression("Constraints.pl_y0","-Params.plate_l/2")
f=pad(b,s,5,"PadPlaca"); expr(f,"Length","Params.plate_t")
edges=[ "Edge%d"%(i+1) for i,e in enumerate(f.Shape.Edges) if abs(e.tangentAt(e.FirstParameter).z)>0.99 and abs(abs(e.Vertexes[0].X)-23)<1e-6 and abs(abs(e.Vertexes[0].Y)-30)<1e-6]
fl=b.newObject("PartDesign::Fillet","FilletPlaca"); fl.Base=(f,edges); fl.Radius=8; expr(fl,"Radius","Params.corner_R"); doc.recompute()
for k,x0 in (("D",7.5),("E",-13.5)):
    s=sk_at(b,"YZ",x0,"SkMuntant"+k)
    poly_arc_profile(s,[("L",(-8,4.5),(8,4.5)),("L",(8,4.5),(8,ZX)),("A",(8,ZX),(0,ZX+8),(-8,ZX)),("L",(-8,ZX),(-8,4.5))])
    pad(b,s,6,"PadMuntant"+k)
s=sk_at(b,"XY",8,"SkForatsPlaca")
for i,(x,y) in enumerate([(AX,AY),(-AX,AY),(AX,-AY),(-AX,-AY)]):
    circ(s,x,y,8.4,"fh%d"%i); bind(s,"fh%d_d"%i,"hole_d")
    s.setExpression("Constraints.fh%d_cx"%i,("" if x>0 else "-")+"(Params.plate_w/2-Params.anch_edge)")
    s.setExpression("Constraints.fh%d_cy"%i,("" if y>0 else "-")+"(Params.plate_l/2-Params.anch_edge)")
pocket(b,s,"PocketForatsPlaca",through=True)
s=sk_at(b,"YZ",0,"SkForatPassadorX"); circ(s,0,ZX,8.4,"px"); bind(s,"px_d","hole_d"); s.setExpression("Constraints.px_cy","Params.pinX_z")
pocket(b,s,"PocketPassadorX",through=True,mid=True)
b.Label="Placa"

# ======= BASE POSTERIOR (maqueta)
b=body("BasePosterior")
s=sk_at(b,"XY",-8,"SkBase"); rect(s,-50,-55,50,55,"ba")
s.setExpression("Constraints.ba_w","Params.base_w"); s.setExpression("Constraints.ba_h","Params.base_l")
s.setExpression("Constraints.ba_x0","-Params.base_w/2"); s.setExpression("Constraints.ba_y0","-Params.base_l/2")
f=pad(b,s,8,"PadBase"); expr(f,"Length","Params.base_t")
edges=[ "Edge%d"%(i+1) for i,e in enumerate(f.Shape.Edges) if abs(e.tangentAt(e.FirstParameter).z)>0.99]
fl=b.newObject("PartDesign::Fillet","FilletBase"); fl.Base=(f,edges); fl.Radius=8; doc.recompute()
s=sk_at(b,"XY",0,"SkForatsBase")
for i,(x,y) in enumerate([(AX,AY),(-AX,AY),(AX,-AY),(-AX,-AY)]):
    circ(s,x,y,8.4,"fb%d"%i); bind(s,"fb%d_d"%i,"hole_d")
    s.setExpression("Constraints.fb%d_cx"%i,("" if x>0 else "-")+"(Params.plate_w/2-Params.anch_edge)")
    s.setExpression("Constraints.fb%d_cy"%i,("" if y>0 else "-")+"(Params.plate_l/2-Params.anch_edge)")
pocket(b,s,"PocketForatsBase",through=True)

# ======= CARGOL ANCORATGE (cap assentat sobre la placa z 5..10)
b=body("CargolAncoratge")
s=sk_at(b,"XY",10,"SkEspiga"); circ(s,AX,AY,8,"es"); bind(s,"es_d","anch_d")
s.setExpression("Constraints.es_cx","Params.plate_w/2-Params.anch_edge"); s.setExpression("Constraints.es_cy","Params.plate_l/2-Params.anch_edge")
pad(b,s,18,"PadEspiga",rev=True)
s=sk_at(b,"XY",10,"SkCap"); hexa(s,AX,AY,12,"hx"); bind(s,"hx_d","hex_d")
s.setExpression("Constraints.hx_cx","Params.plate_w/2-Params.anch_edge"); s.setExpression("Constraints.hx_cy","Params.plate_l/2-Params.anch_edge")
f=pad(b,s,5,"PadCap",rev=True); expr(f,"Length","Params.head_h")

# ======= VERMELL (peca fixada pel passador X: barrilet eix Y + banda cap avall)
b=body("Vermell")
s=sk_at(b,"XZ",10.9,"SkBarrilet"); circ(s,0,ZY,20,"bd"); bind(s,"bd_d","barrel_d"); s.setExpression("Constraints.bd_cy","Params.pinY_z")
f=pad(b,s,21.8,"PadBarrilet"); expr(f,"Length","Params.supp_h")
s=sk_at(b,"XY",8,"SkBanda"); rect(s,-7,-5,7,5,"bn")
pad(b,s,22,"PadBanda")
s=sk_at(b,"XZ",0,"SkBoreY"); circ(s,0,ZY,8.4,"by"); bind(s,"by_d","hole_d"); s.setExpression("Constraints.by_cy","Params.pinY_z")
pocket(b,s,"PocketBoreY",through=True,mid=True)
s=sk_at(b,"YZ",0,"SkBoreX"); circ(s,0,ZX,8.4,"bx"); bind(s,"bx_d","hole_d"); s.setExpression("Constraints.bx_cy","Params.pinX_z")
pocket(b,s,"PocketBoreX",through=True,mid=True)

# ======= BRAC (blau): dues galtes que abracen el barrilet + cos corbat/cònic
b=body("Brac")
for k,yy in (("1",14.6),("2",-11.4)):
    s=sk_at(b,"XZ",yy,"SkGalta"+k)
    r95=math.sqrt(95.0)
    poly_arc_profile(s,[("A",(-r95,ZY-7),(12,ZY),(-r95,ZY+7)),("L",(-r95,ZY+7),(-16,ZY+7)),("L",(-16,ZY+7),(-16,ZY-7)),("L",(-16,ZY-7),(-r95,ZY-7))])
    pad(b,s,3.2,"PadGalta"+k)
s=sk_at(b,"XY",ZY-7,"SkBrac")
poly_arc_profile(s,[("A",(-15,14.6),(-60,18),(-105,22)),("A",(-15,-14.6),(-60,-14),(-105,-9)),("L",(-105,22),(-105,-9)),("L",(-15,-14.6),(-15,14.6))])
f=pad(b,s,14,"PadBrac"); expr(f,"Length","Params.arm_t")
s=sk_at(b,"XZ",0,"SkBore"); circ(s,0,ZY,8.4,"fp"); bind(s,"fp_d","hole_d"); s.setExpression("Constraints.fp_cy","Params.pinY_z")
pocket(b,s,"PocketBore",through=True,mid=True)

# ======= PASSADOR X (cap hex a +X; femella castell + volandera a -X)
b=body("PassadorX")
s=sk_at(b,"YZ",-18,"SkEspigaX"); circ(s,0,ZX,8,"ex"); bind(s,"ex_d","anch_d"); s.setExpression("Constraints.ex_cy","Params.pinX_z")
pad(b,s,31.5,"PadEspigaX")   # x -18 -> 13.5
s=sk_at(b,"YZ",13.5,"SkCapX"); hexa(s,0,ZX,12,"hcx"); bind(s,"hcx_d","hex_d"); s.setExpression("Constraints.hcx_cy","Params.pinX_z")
pad(b,s,5,"PadCapX")   # x 13.5 -> 18.5
b=body("VolanderaX")
s=sk_at(b,"YZ",-15,"SkVolX"); circ(s,0,ZX,15,"vo"); circ(s,0,ZX,8.4,"vi"); bind(s,"vo_d","washer_d"); bind(s,"vi_d","hole_d"); s.setExpression("Constraints.vo_cy","Params.pinX_z"); s.setExpression("Constraints.vi_cy","Params.pinX_z")
pad(b,s,1.5,"PadVolX")   # x -15 -> -13.5
b=body("TuercaX")
s=sk_at(b,"YZ",-20.5,"SkTuercaX"); hexa(s,0,ZX,12,"hn"); circ(s,0,ZX,8,"hi"); bind(s,"hn_d","hex_d"); s.setExpression("Constraints.hn_cy","Params.pinX_z"); s.setExpression("Constraints.hi_cy","Params.pinX_z")
pad(b,s,5.5,"PadTuercaX")   # x -20.5 -> -15
for k,(w,h) in enumerate([(14,2.4),(2.4,14)]):
    s=sk_at(b,"YZ",-20.5,"SkRanuraX%d"%k); rect(s,-w/2,ZX-h/2,w/2,ZX+h/2,"rn%d"%k)
    pocket(b,s,"PocketRanuraX%d"%k,L=3,rev=True)

# ======= PASSADOR Y (cap hex a -Y; femella castell + volandera a +Y)
b=body("PassadorY")
s=sk_at(b,"XZ",20,"SkEspigaY"); circ(s,0,ZY,8,"ey"); bind(s,"ey_d","anch_d"); s.setExpression("Constraints.ey_cy","Params.pinY_z")
pad(b,s,39.6,"PadEspigaY")   # y 20 -> -19.6
s=sk_at(b,"XZ",-14.6,"SkCapY"); hexa(s,0,ZY,12,"hcy"); bind(s,"hcy_d","hex_d"); s.setExpression("Constraints.hcy_cy","Params.pinY_z")
pad(b,s,5,"PadCapY")   # y -14.6 -> -19.6
b=body("VolanderaY")
s=sk_at(b,"XZ",16.1,"SkVolY"); circ(s,0,ZY,15,"vo"); circ(s,0,ZY,8.4,"vi"); bind(s,"vo_d","washer_d"); bind(s,"vi_d","hole_d"); s.setExpression("Constraints.vo_cy","Params.pinY_z"); s.setExpression("Constraints.vi_cy","Params.pinY_z")
pad(b,s,1.5,"PadVolY")   # y 16.1 -> 14.6
b=body("TuercaY")
s=sk_at(b,"XZ",21.6,"SkTuercaY"); hexa(s,0,ZY,12,"hn"); circ(s,0,ZY,8,"hi"); bind(s,"hn_d","hex_d"); s.setExpression("Constraints.hn_cy","Params.pinY_z"); s.setExpression("Constraints.hi_cy","Params.pinY_z")
pad(b,s,5.5,"PadTuercaY")   # y 21.6 -> 16.1
for k,(w,h) in enumerate([(14,2.4),(2.4,14)]):
    s=sk_at(b,"XZ",21.6,"SkRanuraY%d"%k); rect(s,-w/2,ZY-h/2,w/2,ZY+h/2,"rn%d"%k)
    pocket(b,s,"PocketRanuraY%d"%k,L=3,rev=True)
doc.recompute()
bad=[]
for o in doc.Objects:
    if "Invalid" in o.State or "Error" in o.State: bad.append(o.Name)
    if o.TypeId=="Sketcher::SketchObject":
        r=o.solve()
        if r!=0: bad.append(o.Name+" solve=%s"%r)
print("BAD",bad)
for n in ["Placa","BasePosterior","CargolAncoratge","Vermell","Brac","PassadorX","VolanderaX","TuercaX","PassadorY","VolanderaY","TuercaY"]:
    o=doc.getObject(n); bb=o.Shape.BoundBox
    print(n, "vol=%.1f"%o.Shape.Volume, "valid=",o.Shape.isValid(), "solids",len(o.Shape.Solids), "bb=(%.1f,%.1f,%.1f)-(%.1f,%.1f,%.1f)"%(bb.XMin,bb.YMin,bb.ZMin,bb.XMax,bb.YMax,bb.ZMax))
