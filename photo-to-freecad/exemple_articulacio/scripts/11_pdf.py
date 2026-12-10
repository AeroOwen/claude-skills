import FreeCAD as App, FreeCADGui as Gui, TechDrawGui, time, os
doc=App.ActiveDocument; L="@@OUT@@"

for pg,fn in (("Pla1_Vistes","plano_1_vistes.pdf"),("Pla2_Vistes","plano_2_vistes.pdf")):
    p=doc.getObject(pg); Gui.ActiveDocument.getObject(pg).doubleClicked(); Gui.updateGui(); time.sleep(2)
    p.touch(); doc.recompute(); Gui.updateGui()
    f=L+"/"+fn
    if os.path.exists(f): os.remove(f)
    TechDrawGui.exportPageAsPdf(p,f); print(fn,os.path.getsize(f))
