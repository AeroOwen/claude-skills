import FreeCAD as App, Part, itertools
from FreeCAD import Vector as V, Placement, Rotation
doc=App.ActiveDocument; asm=doc.Assemblatge; J1=doc.J_Passador_Y
names=[l.Name[2:] for l in asm.Group if l.TypeId=="App::Link"]
def setang(p):
    J1.Offset1=Placement(V(0,0,0),Rotation(V(0,0,1),p)); doc.recompute(); asm.solve()
def check(p,allp=False):
    setang(p); S={n:doc.getObject("L_"+n).Shape.copy() for n in names}; res=[]
    for a,b in itertools.combinations(names,2):
        if not allp and "Brac" not in (a,b): continue
        A,B=S[a],S[b]; bb=App.BoundBox(A.BoundBox); bb.enlarge(2.0)
        if not bb.intersect(B.BoundBox): continue
        d=A.distToShape(B)[0]; v=0.0
        if d<1e-6:
            try: v=A.common(B).Volume
            except Exception: v=-1
        res.append((a,b,d,v))
    return res
def summ(res):
    i=[(a,b,round(v,3)) for a,b,d,v in res if v>1e-3 or v<0]
    c=[(a,b) for a,b,d,v in res if d<1e-6 and not (v>1e-3 or v<0)]
    m=min([d for a,b,d,v in res if d>=1e-6] or [99]); return i,c,m
def first(sign,maxa=180,step=3):
    a=0.0
    while a<=maxa and not summ(check(sign*a))[0]: a+=step
    if a>maxa: return sign*maxa
    lo,hi=max(0,a-step),a
    while hi-lo>0.05:
        mid=(lo+hi)/2
        if summ(check(sign*mid))[0]: hi=mid
        else: lo=mid
    return sign*lo
