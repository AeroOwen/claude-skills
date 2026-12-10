import FreeCAD as App
V=App.Vector
doc=App.ActiveDocument; src=[l for l in doc.Assemblatge.Group if l.TypeId=="App::Link"]
T=App.getResourceDir()+"Mod/TechDraw/Templates/ISO/localized/ca/A3_Landscape_ISO5457_minimal.svg"
import os
if not os.path.exists(T): T=App.getResourceDir()+"Mod/TechDraw/Templates/ISO/A3_Landscape_ISO5457_minimal.svg"
for pg,views in (("Pla1_Vistes",[("Planta",(0,0,1),240,190,(1,0,0)),("Alcat",(0,-1,0),240,80,(1,0,0)),("Perfil",(1,0,0),60,80,(0,1,0))]),
                 ("Pla2_Vistes",[("Posterior",(0,1,0),300,190,(-1,0,0)),("Esquerra",(-1,0,0),90,190,(0,-1,0)),("Iso",(1,-1,1),200,70,(0,0,1))])):
    p=doc.addObject("TechDraw::DrawPage",pg); t=doc.addObject("TechDraw::DrawSVGTemplate","Tpl_"+pg); t.Template=T; p.Template=t
    for n,d,x,y,xd in views:
        v=doc.addObject("TechDraw::DrawViewPart",n); p.addView(v); v.Source=src; v.Direction=V(*d); v.XDirection=V(*xd)
        v.ScaleType="Custom"; v.Scale=1.0; v.X=x; v.Y=y
doc.recompute(); print("pagines i vistes creades")
