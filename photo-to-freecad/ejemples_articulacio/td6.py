import FreeCAD as App, TechDraw, TechDrawGui, math
V=App.Vector
doc=App.ActiveDocument
doc.recompute()
def vtx(v,p):
    q=v.projectPoint(V(*p)); c=v.projectPoint(v.getGeometricCenter()); q=V(q.x-c.x,-(q.y-c.y),0); best=None;bd=1e9
    for i,vv in enumerate(v.getVisibleVertexes()):
        d=math.hypot(vv.x-q.x,vv.y-q.y)
        if d<bd: bd,best=d,i
    return best,bd
cnt=[0]
def dim(page,v,typ,p1,p2,fmt=None,dx=0,dy=0):
    i1,e1=vtx(v,p1); i2,e2=vtx(v,p2)
    if e1>0.3 or e2>0.3: print("SKIP",typ,p1,p2,round(e1,2),round(e2,2)); return None
    cnt[0]+=1; d=doc.addObject("TechDraw::DrawViewDimension","Cota%d"%cnt[0]); d.Type=typ; page.addView(d)
    d.References2D=[(v,"Vertex%d"%i1),(v,"Vertex%d"%i2)]; d.MeasureType="Projected"
    if fmt: d.FormatSpec=fmt
    d.X=dx; d.Y=dy; return d


p1=doc.Pla1_Vistes; top=doc.Planta; front=doc.Alcat; right=doc.Perfil
R=[]
R.append(dim(p1,top,"DistanceX",(-23,22,5),(23,22,5),"%.1f (der.)",0,-8))
R.append(dim(p1,top,"DistanceY",(15,-30,5),(15,30,5),"%.1f (mes.)"))
R.append(dim(p1,top,"DistanceX",(-13.6,26.6,10),(13.6,26.6,10),"%.1f (der.)"))
R.append(dim(p1,top,"DistanceY",(-105,-9,37),(-105,22,37),"%.1f (est.)"))
R.append(dim(p1,front,"DistanceY",(50,0,-8),(50,0,0),"%.1f (est.)"))
R.append(dim(p1,front,"DistanceY",(-105,0,23),(-105,0,37),"%.1f (est.)"))
R.append(dim(p1,front,"DistanceX",(-105,0,23),(-16,0,23),"%.1f (est.)"))
R.append(dim(p1,right,"DistanceX",(0,-14.6,42),(0,14.6,42),"%.1f (der.)"))
R.append(dim(p1,right,"DistanceY",(0,14.6,18),(0,14.6,42),"%.1f (est.)"))
doc.recompute()
print("dims",[r.Name if r else None for r in R])
