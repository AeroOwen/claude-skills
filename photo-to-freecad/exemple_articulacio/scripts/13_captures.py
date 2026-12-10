# Captures 3D (iso/front/right) amb el braç a 0 i a 60 gr, sense els cadenats de les unions fixes + detalls de les femelles castell
import FreeCAD as App, FreeCADGui as Gui, time
from FreeCAD import Vector as V, Placement, Rotation
from PySide import QtGui
doc=App.getDocument("Articulacio"); asm=doc.Assemblatge; J=doc.J_Passador_Y
for o in doc.Objects:
    if o.Name.startswith("G_"):
        try: o.ViewObject.Visibility=False      # NOMES els G_*: ocultar J_/F_/Joints deixa el model en blanc
        except Exception: pass
gd=Gui.getDocument("Articulacio"); v=gd.mdiViewsOfType("Gui::View3DInventor")[0]; v.setAnimationEnabled(False)
mw=Gui.getMainWindow(); area=mw.findChild(QtGui.QMdiArea)
for w in mw.findChildren(QtGui.QMdiSubWindow):
    if w.windowTitle().lower().startswith("articulacio : 1"): area.setActiveSubWindow(w)
L="@@OUT@@/"
def shot(fn,view):
    view(); v.fitAll()
    for _ in range(6): Gui.updateGui(); time.sleep(0.3)
    v.saveImage(L+fn,1600,1100,"White")
for ang,sfx in ((0,""),(60,"_60")):
    J.Offset1=Placement(V(0,0,0),Rotation(V(0,0,1),ang)); doc.recompute(); asm.solve()
    shot("vista_3d_iso%s.png"%sfx,v.viewIsometric); shot("vista_3d_front%s.png"%sfx,v.viewFront); shot("vista_3d_right%s.png"%sfx,v.viewRight)
J.Offset1=Placement(V(0,0,0),Rotation(V(0,0,1),0)); doc.recompute(); asm.solve()
def snap(name,center,dirv,h):
    from pivy import coin
    cam=v.getCameraNode(); v.viewIsometric()
    d=V(*dirv).normalize(); pos=V(*center)+d*200
    cam.position.setValue(pos.x,pos.y,pos.z); cam.pointAt(coin.SbVec3f(*center),coin.SbVec3f(0,0,1))
    try: cam.height.setValue(h)
    except Exception: pass
    for _ in range(5): Gui.updateGui(); time.sleep(0.3)
    v.saveImage(L+name,1400,1000,"White")
snap("detall_estrella_esquerra.png",(-26,0,18),(-0.6,-0.6,1),45)
snap("detall_estrella_davant.png",(0,22,18),(0.7,0.6,1),45)
v.viewIsometric(); v.fitAll(); Gui.updateGui()
print("captures fetes")
