# Pla 1: llista de peces (full de calcul) amb globus a la planta, cotes de placa/galta/M8 i notes
import FreeCAD as App, math
V=App.Vector
doc=App.ActiveDocument
exec(open('@@WORK@@/06_cotes.py').read().split("p1=doc.Pla1_Vistes")[0])
p1=doc.Pla1_Vistes; top=doc.Planta; front=doc.Alcat; side=doc.Perfil
def rel(v,p):
    q=v.projectPoint(V(*p)); c=v.projectPoint(v.getGeometricCenter()); return q.x-c.x, q.y-c.y
rows=[("Núm","Peça","Designació","Q.","Material"),
("1","Placa suport","46×60×5, muntants","1","S275"),("2","Base (maqueta)","100×110×8","1","—"),
("3","Peça intermèdia","Ø20×23,6","1","S275"),("4","Braç","galtes 3,2","1","S275"),
("5","Passador eix Y","DIN 933 M8, taladrat","1","A2-70"),("6","Cargol eix X","DIN 933 M8","1","A2-70"),
("7","Espàrrec eix X","M8, taladrat","1","A2-70"),("8","Femella castell","DIN 935 M8","2","A2-70"),
("9","Volandera","DIN 125-A 8,4","2","A2-70"),("10","Passador d'aletes","DIN 94 2×16","2","A2-70"),
("11","Cargol ancoratge","DIN 933 M8 (Ø8,4)","4","A2-70")]
sh=doc.addObject("Spreadsheet::Sheet","BOM")
for r,row in enumerate(rows,1):
    for c,val in enumerate(row): sh.set("%s%d"%("ABCDE"[c],r),"'"+val)
for col,w in zip("ABCDE",(40,130,150,30,60)): sh.setColumnWidth(col,w)
doc.recompute()
sv=doc.addObject("TechDraw::DrawViewSpreadsheet","LlistaPeces"); sv.Source=sh; sv.CellStart="A1"; sv.CellEnd="E%d"%len(rows); sv.TextSize=12
p1.addView(sv); sv.X=95; sv.Y=225
gc=top.getGeometricCenter()
B=[("1",(15,-27),(40,-60)),("2",(40,-48),(75,-50)),("3",(6,-5),(30,75)),("4",(-75,8),(-80,40)),
   ("5",(0,-17),(-25,-60)),("6",(21,0),(75,10)),("7",(-31,0),(-55,-25)),("8",(0,21),(25,60)),
   ("9",(4,15.4),(45,40)),("10",(0,24.2),(-20,60)),("11",(14,-21),(60,-35))]
for t,(ox,oy),(bx,by) in B:
    b=doc.addObject("TechDraw::DrawViewBalloon","Globus"+t); b.SourceView=top
    b.OriginX=ox-gc.x; b.OriginY=oy-gc.y; b.X=bx-gc.x; b.Y=by-gc.y; b.Text=t; p1.addView(b)
doc.Cota4.FormatSpec="%.1f base (maq.)"; doc.Cota5.FormatSpec="%.1f (est.)"
d=dim(p1,front,"DistanceY",(-23,-22,0),(-23,-22,5),"%.1f placa (est.)")
if d: d.X=58; d.Y=-9
d2=dim(p1,side,"DistanceX",(0,11.4,30),(0,14.6,30),"%.1f galta (est.)")
if d2: x,y=rel(side,(0,13,30)); d2.X=x; d2.Y=y+9
d3=dim(p1,side,"DistanceY",(0,28.7,14),(0,28.7,22),"M8 (Ø%.0f)")
if d3: x,y=rel(side,(0,28.7,18)); d3.X=x+10; d3.Y=y
n=doc.addObject("TechDraw::DrawViewAnnotation","NotaPla1")
n.Text=["Notes:","- Eix del passador Y a z = 18 mm de la cara inferior de la placa.","- Forats d'ancoratge Ø8,4 per a M8 (DIN 933).","- Distància centre-vora dels ancoratges 9,0 (lectura 9,4) < 1,2·d0 = 10,1 (EN 1993-1-8)."]
n.TextSize=3.5; p1.addView(n); n.X=110; n.Y=40
doc.recompute(); print("llista, globus i cotes afegits")
