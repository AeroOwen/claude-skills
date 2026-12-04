import FreeCAD as App, Part, itertools
from FreeCAD import Vector as V, Placement, Rotation
doc=App.ActiveDocument; asm=doc.Assemblatge; JX=doc.J_Passador_X; JY=doc.J_Passador_Y
names=["Placa","BasePosterior","Cargol_1","Cargol_2","Cargol_3","Cargol_4","PassadorX","VolanderaX","TuercaX","Vermell","Brac","PassadorY","VolanderaY","TuercaY"]
MOV={"Vermell","Brac","PassadorY","VolanderaY","TuercaY"}
rigid={frozenset(p) for p in itertools.combinations(["Vermell","PassadorY","VolanderaY","TuercaY"],2)}
def setang(px,py):
    JX.Offset1=Placement(V(0,0,0),Rotation(V(0,0,1),px)); JY.Offset1=Placement(V(0,0,0),Rotation(V(0,0,1),py)); doc.recompute(); asm.solve()
def check(px,py,allp=False):
    setang(px,py); S={n:doc.getObject("L_"+n).Shape.copy() for n in names}; res=[]
    for a,b in itertools.combinations(names,2):
        if not allp and a not in MOV and b not in MOV: continue
        if frozenset((a,b)) in rigid and not allp: continue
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
i,c,m=summ(check(0,0,True)); print("HOME all-pairs inter",i,"contacts",len(c),c,"min gap",round(m,3))
# el moviment es transmet?
setang(10,0); print("X+10: Brac pos of pin-Y axis pt",doc.L_Brac.Placement.multVec(V(0,0,30)))
setang(0,10); print("Y+10: Brac pos of tip",doc.L_Brac.Placement.multVec(V(-105,0,30)))
setang(0,0)
def first(ax,sign,other=0):
    f=(lambda a: check(sign*a,other)) if ax=="X" else (lambda a: check(other,sign*a))
    a=0.0
    while a<=180 and not summ(f(a))[0]: a+=2
    if a>180: return sign*180
    lo,hi=max(0,a-2),a
    while hi-lo>0.05:
        mid=(lo+hi)/2
        if summ(f(mid))[0]: hi=mid
        else: lo=mid
    return sign*lo
X1=first("X",1); X2=first("X",-1); Y1=first("Y",1); Y2=first("Y",-1)
print("X limits [%.2f, %.2f]  Y limits [%.2f, %.2f]"%(X2,X1,Y2,Y1))
res=[]
for px in [X2+0.3,X2/2,0,X1/2,X1-0.3]:
    for py in [Y2+0.3,Y2/2,0,Y1/2,Y1-0.3]:
        i,c,m=summ(check(px,py)); res.append((round(px,1),round(py,1),i,round(m,3)))
bad=[r for r in res if r[2]]; print("combined samples",len(res),"collisions",bad,"min gap",min(r[3] for r in res if not r[2]) if any(not r[2] for r in res) else None)
setang(0,0)
