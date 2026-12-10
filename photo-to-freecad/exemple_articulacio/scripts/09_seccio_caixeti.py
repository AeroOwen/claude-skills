# Caixeti dels dos plans (material, revisio, numeracio) + seccio A-A pel passador Y (pla x=0) al Pla 2
import FreeCAD as App
from FreeCAD import Vector as V
doc=App.ActiveDocument
common={'general_notes':'S275 pintat / inox A2-70','revision_index':'A','created_by':'','approved_by':'','document_type':'Plànol de conjunt'}
for p,num,sh in ((doc.Pla1_Vistes,'ART-01','1 / 2'),(doc.Pla2_Vistes,'ART-02','2 / 2')):
    et=dict(p.Template.EditableTexts); et.update(common); et['drawing_number']=num; et['sheet_number']=sh
    p.Template.EditableTexts=et
base=doc.Posterior
s=doc.addObject("TechDraw::DrawViewSection","SeccioAA")
s.BaseView=base; s.Source=base.Source; s.ScaleType=base.ScaleType; s.Scale=base.Scale
s.SectionNormal=V(-1,0,0); s.Direction=V(-1,0,0); s.SectionOrigin=V(0,0,18)
s.XDirection=V(0,-1,0)          # orientacio final: base cap avall, passador cap amunt
s.SectionSymbol="A"; s.Label="Secció A-A"
doc.Pla2_Vistes.addView(s); s.X=315; s.Y=110
doc.recompute(); print("seccio ok", s.isValid())
