import FreeCAD as App, FreeCADGui as Gui, math, time
from FreeCAD import Vector as V, Placement, Rotation
doc=App.getDocument("Articulacio"); asm=doc.Assemblatge; J=doc.J_Passador_Y
J.Offset1=Placement(V(0,0,0),Rotation(V(0,0,1),60)); doc.recompute(); asm.solve()
pl=doc.L_Brac.Placement; a=pl.multVec(V(-30,0,18)); b=pl.multVec(V(-105,0,18))
print("arm angle vs ground", round(math.degrees(math.atan2(b.z-a.z, abs(b.x-a.x))),2), "tip", b)
exec(open('@@WORK@@/03_lib.py').read().split("def setang")[0])
import itertools
S={n:doc.getObject("L_"+n).Shape for n in names}; bad=[]
for o in names:
    if o=="Brac": continue
    if S["Brac"].distToShape(S[o])[0]<1e-6 and S["Brac"].common(S[o]).Volume>1e-3: bad.append(o)
print("interf",bad)

gd=Gui.getDocument("Articulacio"); v=gd.mdiViewsOfType("Gui::View3DInventor")[0]; v.setAnimationEnabled(False)
from PySide import QtGui
mw=Gui.getMainWindow(); area=mw.findChild(QtGui.QMdiArea)
for w in mw.findChildren(QtGui.QMdiSubWindow):
    if w.windowTitle().lower().startswith("articulacio : 1"): area.setActiveSubWindow(w)
L="@@OUT@@/"
for name,fn in (("iso_60",v.viewIsometric),("front_60",v.viewFront),("right_60",v.viewRight)):
    fn(); v.fitAll()
    for _ in range(5): Gui.updateGui(); time.sleep(0.3)
    v.saveImage(L+"vista_3d_%s.png"%name,1600,1100,"White")
