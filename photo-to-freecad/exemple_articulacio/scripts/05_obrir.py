import FreeCAD as App, FreeCADGui as Gui, time
doc=App.ActiveDocument
for pg in ("Pla2_Vistes","Pla1_Vistes"):
    Gui.ActiveDocument.getObject(pg).doubleClicked(); Gui.updateGui(); time.sleep(2)
doc.recompute(); Gui.updateGui()
print([ (v.Name,len(v.getVisibleVertexes())) for v in (doc.Planta,doc.Alcat,doc.Perfil)])
