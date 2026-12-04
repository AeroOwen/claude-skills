import FreeCAD as App, Import, Part, os
doc=App.ActiveDocument; L="/RUTA/LLIURAMENT"
doc.recompute(); doc.saveAs(L+"/articulacio.FCStd")
links=[o for o in doc.Assemblatge.Group if o.TypeId=="App::Link"]
Import.export(links, L+"/articulacio.step")
d2=App.newDocument("StepCheck"); Import.insert(L+"/articulacio.step","StepCheck")
shs=[o for o in d2.Objects if hasattr(o,"Shape") and o.Shape.Solids]
solids=sum(len(o.Shape.Solids) for o in shs if o.TypeId.startswith("Part::Feature"))
tot=Part.makeCompound([o.Shape for o in d2.Objects if o.TypeId=="Part::Feature"])
bb=tot.BoundBox
print("objs",len(shs),"solids",solids,"valid",all(s.isValid() for s in tot.Solids),"nsol",len(tot.Solids))
print("bbox X[%.2f,%.2f] Y[%.2f,%.2f] Z[%.2f,%.2f]"%(bb.XMin,bb.XMax,bb.YMin,bb.YMax,bb.ZMin,bb.ZMax))
orig=Part.makeCompound([l.Shape for l in links]); print("orig bbox",orig.BoundBox, "vol orig %.1f step %.1f"%(sum(s.Volume for s in orig.Solids),sum(s.Volume for s in tot.Solids)))
App.closeDocument("StepCheck"); print(os.path.getsize(L+"/articulacio.step"))
