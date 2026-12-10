import FreeCAD as App, Part, Sketcher, math
from FreeCAD import Vector as V, Placement, Rotation
for n in list(App.listDocuments()):
    if n.lower()=="articulacio": App.closeDocument(n)
doc = App.newDocument("Articulacio")

# ---------- Parametres (mm) ----------
PAR = [
 ("plate_w",46,"Placa fixa amplada X (4,6 cm; hipotesi cm)"),
 ("plate_l",60,"Placa fixa llarg Y (6 cm)"),
 ("plate_t",5,"Gruix placa (ESTIMAT)"),
 ("corner_R",8,"Radi cantonada placa (ESTIMAT historic)"),
 ("anch_edge",9.0,"Centre cargol -> vora placa (v9: 9,0 per deixar pas a les galtes amb cap DIN 933; mesura foto 9,4)"),
 ("anch_d",8,"Dia. espiga ancoratge (ESTIMAT; simbol O de la foto no fixa rosca)"),
 ("hole_d",8.4,"Dia. forat pas (ESTIMAT)"),
 ("hex_d",14.38,"e cap hex / femella M8: DIN 933 i DIN 935 (cataleg Hispanox)"),
 ("head_h",5.3,"k cap hex M8, DIN 933 (Hispanox)"),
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
 ("washer_d",16,"d2 volandera M8, DIN 125-A (Hispanox)"),
 ("washer_t",1.6,"h volandera M8, DIN 125-A (Hispanox)"),
 ("pinX_z",18,"Z eixos (cargols X entren al cilindre vermell; v7)"),
 ("nut_m",9.5,"m femella castell M8, DIN 935 (Hispanox)"),
 ("nut_w",6.5,"w (fons ranura) DIN 935 M8 (Hispanox)"),
 ("slot_n",2.5,"amplada ranura DIN 935 M8 (norma; no al cataleg)"),
 ("cot_hole",2.0,"forat passador = nominal DIN 94 2 (Hispanox)"),
 ("cot_d",1.8,"d max passador aletes DIN 94 nominal 2 (Hispanox)"),
 ("cot_c",3.6,"c max ull passador DIN 94 nominal 2 (Hispanox)"),
 ("cot_L",16,"L passador DIN 94 2x16"),
 ("pinY_z",18,"Z eix Y = passador del braç pel mig del cilindre vermell (v7)"),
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
AX,AY=14.0,21.0
ZC=18.0; ZX=ZY=ZC
# ======= PLACA FIXA amb cavallet: muntants a x 12..18 i -18..-12
b=body("Placa")
s=sk_at(b,"XY",0,"SkPlaca"); rect(s,-23,-30,23,30,"pl"); bind(s,"pl_w","plate_w"); bind(s,"pl_h","plate_l")
s.setExpression("Constraints.pl_x0","-Params.plate_w/2"); s.setExpression("Constraints.pl_y0","-Params.plate_l/2")
f=pad(b,s,5,"PadPlaca"); expr(f,"Length","Params.plate_t")
edges=[ "Edge%d"%(i+1) for i,e in enumerate(f.Shape.Edges) if abs(e.tangentAt(e.FirstParameter).z)>0.99 and abs(abs(e.Vertexes[0].X)-23)<1e-6 and abs(abs(e.Vertexes[0].Y)-30)<1e-6]
fl=b.newObject("PartDesign::Fillet","FilletPlaca"); fl.Base=(f,edges); fl.Radius=8; expr(fl,"Radius","Params.corner_R"); doc.recompute()
for k,x0 in (("D",12.0),("E",-18.0)):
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
# ======= CARGOL ANCORATGE
b=body("CargolAncoratge")
s=sk_at(b,"XY",5,"SkEspiga"); circ(s,AX,AY,8,"es"); bind(s,"es_d","anch_d")
s.setExpression("Constraints.es_cx","Params.plate_w/2-Params.anch_edge"); s.setExpression("Constraints.es_cy","Params.plate_l/2-Params.anch_edge")
pad(b,s,13,"PadEspiga",rev=True)
s=sk_at(b,"XY",5,"SkCap"); hexa(s,AX,AY,12,"hx"); [s.delConstraint(i) for i,c in reversed(list(enumerate(s.Constraints))) if c.Type=="Vertical"]; s.addConstraint(Sketcher.Constraint("Horizontal",0)); bind(s,"hx_d","hex_d")
s.setExpression("Constraints.hx_cx","Params.plate_w/2-Params.anch_edge"); s.setExpression("Constraints.hx_cy","Params.plate_l/2-Params.anch_edge")
f=pad(b,s,5.3,"PadCap"); expr(f,"Length","Params.head_h")
# ======= VERMELL (fix): cilindre eix X entre muntants; forats cecs X als extrems; taladre Y pel mig
b=body("Vermell")
s=sk_at(b,"YZ",-11.8,"SkCilindre"); circ(s,0,ZC,20,"cd"); bind(s,"cd_d","barrel_d"); s.setExpression("Constraints.cd_cy","Params.pinX_z")
pad(b,s,23.6,"PadCilindre")   # x -11.8 -> 11.8
s=sk_at(b,"XZ",0,"SkBoreY"); circ(s,0,ZC,8.4,"by"); bind(s,"by_d","hole_d"); s.setExpression("Constraints.by_cy","Params.pinY_z")
pocket(b,s,"PocketBoreY",through=True,mid=True)
s=sk_at(b,"YZ",11.8,"SkCecD"); circ(s,0,ZC,8,"cdd"); bind(s,"cdd_d","anch_d"); s.setExpression("Constraints.cdd_cy","Params.pinX_z")
pocket(b,s,"PocketCecD",L=6)          # x 11.8 -> 5.8
s=sk_at(b,"YZ",-11.8,"SkCecE"); circ(s,0,ZC,8,"cde"); bind(s,"cde_d","anch_d"); s.setExpression("Constraints.cde_cy","Params.pinX_z")
pocket(b,s,"PocketCecE",L=6,rev=True) # x -11.8 -> -5.8

E_HEX=14.38; K=5.3; WD=16.0; WT=1.6; NM=9.5; NW=6.5; SN=2.5; PROT=3.0; CH=2.0; CD=1.8; CC=3.6; CL=16.0
def castle(bname, axis, face, sign, cen2):
    """femella DIN 935: 'face' = cara de recolzament (sobre la volandera); creix en 'sign' cap enfora"""
    b=body(bname); pl="YZ" if axis=="X" else "XZ"
    outer=face+sign*NM
    # sk_at: YZ pad cap +X ; XZ pad cap -Y
    if axis=="X": st=min(face,outer)
    else: st=max(face,outer)
    s=sk_at(b,pl,st,"Sk"+bname); hexa(s,cen2[0],cen2[1],E_HEX,"hn"); circ(s,cen2[0],cen2[1],8,"hi"); bind(s,"hn_d","hex_d")
    f=pad(b,s,NM,"Pad"+bname); expr(f,"Length","Params.nut_m")
    for k in (0,1):
        s=sk_at(b,pl,outer,"SkRanura%s%d"%(axis,k))
        if k==0:   # DIN 935: 6 ranures; aqui 4 ranures a 30/150/210/330 gr (peces separades, sense solapar) + la ranura vertical k=1 (pas del passador d'aletes)
            for ang in (30,150,210,330):
                a=math.radians(ang); u=App.Vector(math.cos(a),math.sin(a),0); nn=App.Vector(-u.y,u.x,0); c=App.Vector(cen2[0],cen2[1],0)
                P=[c+u*3.5+nn*SN/2, c+u*8.5+nn*SN/2, c+u*8.5-nn*SN/2, c+u*3.5-nn*SN/2]
                for i in range(4): s.addGeometry(Part.LineSegment(P[i],P[(i+1)%4]))
        else:
            rect(s,cen2[0]-SN/2,cen2[1]-8,cen2[0]+SN/2,cen2[1]+8,"rn%d"%k)
        # cal tallar cap a l'interior de la femella
        inward = -sign
        padsdir = 1 if axis=="X" else -1
        pocket(b,s,"PocketRanura%s%d"%(axis,k),L=NM-NW,rev=(inward==padsdir))
    return b
def washer(bname, axis, a0, a1, cen2):
    b=body(bname); pl="YZ" if axis=="X" else "XZ"
    st=min(a0,a1) if axis=="X" else max(a0,a1)
    s=sk_at(b,pl,st,"Sk"+bname); circ(s,cen2[0],cen2[1],WD,"vo"); circ(s,cen2[0],cen2[1],8.4,"vi"); bind(s,"vo_d","washer_d"); bind(s,"vi_d","hole_d")
    f=pad(b,s,WT,"Pad"+bname); expr(f,"Length","Params.washer_t"); return b
# ======= BRAC (blau)
b=body("Brac")
for k,yy in (("1",14.6),("2",-11.4)):
    s=sk_at(b,"XZ",yy,"SkGalta"+k)
    r95=math.sqrt(95.0)
    poly_arc_profile(s,[("A",(-r95,ZY-7),(12,ZY),(-r95,ZY+7)),("L",(-r95,ZY+7),(-37,ZY+7)),("L",(-37,ZY+7),(-37,ZY-7)),("L",(-37,ZY-7),(-r95,ZY-7))])
    pad(b,s,3.2,"PadGalta"+k)
s=sk_at(b,"XY",ZY-7,"SkBrac")
for it in [("A",(-36,14.6),(-70,18.5),(-105,22)),("A",(-36,-14.6),(-70,-12.5),(-105,-9)),("L",(-105,22),(-105,-9)),("L",(-36,-14.6),(-36,14.6))]:
    s.addGeometry(Part.LineSegment(V(*it[1],0),V(*it[2],0)) if it[0]=="L" else Part.Arc(V(*it[1],0),V(*it[2],0),V(*it[3],0)))
doc.recompute()
f=pad(b,s,14,"PadBrac"); expr(f,"Length","Params.arm_t")
s=sk_at(b,"XZ",0,"SkBore"); circ(s,0,ZY,8.4,"fp"); bind(s,"fp_d","hole_d"); s.setExpression("Constraints.fp_cy","Params.pinY_z")
pocket(b,s,"PocketBore",through=True,mid=True)
# ======= EIX X: cargol DIN 933 a la dreta; esparrec + DIN 125 + DIN 935 + DIN 94 a l'esquerra
b=body("PassadorX")
s=sk_at(b,"YZ",5.8,"SkEspigaX"); circ(s,0,ZX,8,"ex"); bind(s,"ex_d","anch_d"); pad(b,s,12.2,"PadEspigaX")   # x 5.8 -> 18
s=sk_at(b,"YZ",18,"SkCapX"); hexa(s,0,ZX,E_HEX,"hcx"); bind(s,"hcx_d","hex_d"); f=pad(b,s,K,"PadCapX"); expr(f,"Length","Params.head_h")
xw0=-18.0; xw1=xw0-WT; xn1=xw1-NM; xend=xn1-PROT; xpin=xn1+(NM-NW)/2
b=body("EspigaX")
s=sk_at(b,"YZ",xend,"SkEspigaE"); circ(s,0,ZX,8,"ee"); bind(s,"ee_d","anch_d"); pad(b,s,-5.8-xend,"PadEspigaE")
s=sk_at(b,"XY",ZC+6,"SkForatPinE"); circ(s,xpin,0,CH,"fpe"); bind(s,"fpe_d","cot_hole"); pocket(b,s,"PocketForatPinE",through=True,mid=True)
washer("VolanderaX","X",xw0,xw1,(0,ZX))
castle("TuercaX","X",xw1,-1,(0,ZX))
# ======= EIX Y: cargol DIN 933 (cap a -Y) + DIN 125 + DIN 935 + DIN 94 a +Y
yw0=14.6; yw1=yw0+WT; yn1=yw1+NM; yend=yn1+PROT; ypin=yn1-(NM-NW)/2
b=body("PassadorY")
s=sk_at(b,"XZ",yend,"SkEspigaY"); circ(s,0,ZY,8,"ey"); bind(s,"ey_d","anch_d"); pad(b,s,yend+14.6,"PadEspigaY")
s=sk_at(b,"XZ",-14.6,"SkCapY"); hexa(s,0,ZY,E_HEX,"hcy"); bind(s,"hcy_d","hex_d"); f=pad(b,s,K,"PadCapY"); expr(f,"Length","Params.head_h")
s=sk_at(b,"XY",ZC+6,"SkForatPinY"); circ(s,0,ypin,CH,"fpy"); bind(s,"fpy_d","cot_hole"); pocket(b,s,"PocketForatPinY",through=True,mid=True)
washer("VolanderaY","Y",yw0,yw1,(0,ZY))
castle("TuercaY","Y",yw1,+1,(0,ZY))
# ======= PASSADOR D'ALETES DIN 94 2x16 (simplificat recte, extraible), modelat a la posicio esquerra
b=body("PassadorAletes")
z0=ZC+E_HEX/2+1.0-CL   # l'ull queda 1 mm per sobre del vertex superior de la femella
s=sk_at(b,"XY",z0,"SkCanya"); circ(s,xpin,0,CD,"ca"); bind(s,"ca_d","cot_d"); f=pad(b,s,CL,"PadCanya"); expr(f,"Length","Params.cot_L")
s=sk_at(b,"XY",z0+CL,"SkUll"); circ(s,xpin,0,CC,"ul"); bind(s,"ul_d","cot_c"); pad(b,s,1.8,"PadUll")
PIN_DX, PIN_DY = -xpin, ypin   # trasllat del link del passador del costat Y
print("POS xn1",xn1,"xend",xend,"xpin",xpin,"yn1",yn1,"yend",yend,"ypin",ypin,"pin z",z0,z0+CL+1.8)
doc.recompute()
bad=[]
for o in doc.Objects:
    if "Invalid" in o.State or "Error" in o.State: bad.append(o.Name)
    if o.TypeId=="Sketcher::SketchObject":
        r=o.solve()
        if r!=0: bad.append(o.Name+" solve=%s"%r)
print("BAD",bad)
for o in doc.Objects:
    if o.TypeId=="PartDesign::Body":
        bb=o.Shape.BoundBox
        print(o.Name, "vol=%.1f"%o.Shape.Volume, "valid=",o.Shape.isValid(), "solids",len(o.Shape.Solids), "bb=(%.2f,%.2f,%.2f)-(%.2f,%.2f,%.2f)"%(bb.XMin,bb.YMin,bb.ZMin,bb.XMax,bb.YMax,bb.ZMax))
