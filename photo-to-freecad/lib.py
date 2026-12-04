# Helpers de modelat parametric FreeCAD (PartDesign + Params). S'executa DINS FreeCAD via rpc.py:
#   exec(open('/ABS/PATH/lib.py').read())   <- primera linia de qualsevol script de construccio
import FreeCAD as App, Part, Sketcher, math
from FreeCAD import Vector as V, Placement, Rotation
C = Sketcher.Constraint

def new_doc(name, params):
    """params = [(alias, valor_mm, comentari)] -> full 'Params' amb aliases."""
    global doc
    if name in App.listDocuments(): App.closeDocument(name)
    doc = App.newDocument(name)
    ss = doc.addObject("Spreadsheet::Sheet", "Params")
    for i, (n, v, c) in enumerate(params, start=1):
        ss.set(f"A{i}", n); ss.set(f"B{i}", str(v)); ss.set(f"C{i}", c); ss.setAlias(f"B{i}", n)
    doc.recompute(); return doc

def body(name): return doc.addObject("PartDesign::Body", name)
def plane(b, which): return [o for o in b.Origin.OriginFeatures if o.Role == which + "_Plane"][0]

def sk_at(b, which, off, name):
    """Sketch sobre pla base. which XY: z=off, esbos x=X,y=Y, pad cap +Z
       XZ: y=off, esbos x=X,y=Z, pad cap -Y   |  YZ: x=off, esbos x=Y,y=Z, pad cap +X"""
    sk = b.newObject("Sketcher::SketchObject", name)
    sk.AttachmentSupport = [(plane(b, which), "")]; sk.MapMode = "FlatFace"
    z = {"XY": off, "XZ": -off, "YZ": off}[which]
    sk.AttachmentOffset = Placement(V(0, 0, z), Rotation()); return sk

def rect(sk, x0, y0, x1, y1, tag):
    g = [sk.addGeometry(Part.LineSegment(V(a), V(b))) for a, b in
         [((x0,y0,0),(x1,y0,0)),((x1,y0,0),(x1,y1,0)),((x1,y1,0),(x0,y1,0)),((x0,y1,0),(x0,y0,0))]]
    for i in range(4): sk.addConstraint(C("Coincident", g[i], 2, g[(i+1) % 4], 1))
    sk.addConstraint(C("Horizontal", g[0])); sk.addConstraint(C("Horizontal", g[2]))
    sk.addConstraint(C("Vertical", g[1])); sk.addConstraint(C("Vertical", g[3]))
    for nm, c in [("_x0", C("DistanceX",-1,1,g[0],1,x0)), ("_y0", C("DistanceY",-1,1,g[0],1,y0)),
                  ("_w", C("DistanceX",g[0],1,g[0],2,x1-x0)), ("_h", C("DistanceY",g[1],1,g[1],2,y1-y0))]:
        sk.renameConstraint(sk.addConstraint(c), tag + nm)
    return g

def circ(sk, cx, cy, d, tag):
    g = sk.addGeometry(Part.Circle(V(cx, cy, 0), V(0, 0, 1), d/2))
    for nm, c in [("_cx", C("DistanceX",-1,1,g,3,cx)), ("_cy", C("DistanceY",-1,1,g,3,cy)), ("_d", C("Diameter",g,d))]:
        sk.renameConstraint(sk.addConstraint(c), tag + nm)
    return g

def hexa(sk, cx, cy, d, tag):  # d = diametre circumscrit
    R = d/2; pts = [V(cx+R*math.cos(math.radians(60*k)), cy+R*math.sin(math.radians(60*k)), 0) for k in range(6)]
    g = [sk.addGeometry(Part.LineSegment(pts[k], pts[(k+1) % 6])) for k in range(6)]
    cg = sk.addGeometry(Part.Circle(V(cx, cy, 0), V(0, 0, 1), R), True)
    for k in range(6):
        sk.addConstraint(C("Coincident", g[k], 2, g[(k+1) % 6], 1)); sk.addConstraint(C("PointOnObject", g[k], 1, cg))
    for k in range(1, 6): sk.addConstraint(C("Equal", g[0], g[k]))
    sk.addConstraint(C("Vertical", g[0]))
    for nm, c in [("_cx", C("DistanceX",-1,1,cg,3,cx)), ("_cy", C("DistanceY",-1,1,cg,3,cy)), ("_d", C("Diameter",cg,d))]:
        sk.renameConstraint(sk.addConstraint(c), tag + nm)
    return g

def bind(sk, cname, alias, neg=False):
    """Lliga una restriccio nomenada a Params.<alias>."""
    sk.setExpression("Constraints." + cname, ("-" if neg else "") + "Params." + alias)

def pad(b, sk, L, name, rev=False, mid=False):
    f = b.newObject("PartDesign::Pad", name); f.Profile = sk; f.Length = L; f.Reversed = rev; f.Midplane = mid
    sk.Visibility = False; doc.recompute(); return f

def pocket(b, sk, name, L=None, through=False, rev=False, mid=False):
    f = b.newObject("PartDesign::Pocket", name); f.Profile = sk
    if through: f.Type = 1
    else: f.Length = L
    f.Reversed = rev; f.Midplane = mid; sk.Visibility = False; doc.recompute(); return f

def report():
    for o in doc.Objects:
        if o.TypeId == "PartDesign::Body":
            s = o.Shape; bb = s.BoundBox
            print(o.Name, "valid", s.isValid(), "solids", len(s.Solids), "vol %.0f" % s.Volume,
                  "bbox X[%.1f,%.1f] Y[%.1f,%.1f] Z[%.1f,%.1f]" % (bb.XMin, bb.XMax, bb.YMin, bb.YMax, bb.ZMin, bb.ZMax))
