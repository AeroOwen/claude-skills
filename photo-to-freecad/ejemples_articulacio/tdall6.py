import sys; sys.path.insert(0,"/RUTA/SCRIPTS")
import rpc,time
def go(code,w=6):
    r=rpc.run(code); print(r.get("message") or r.get("error")); time.sleep(w)
T="/Applications/FreeCAD.app/Contents/Resources/share/Mod/TechDraw/Templates/ISO/localized/ca/A3_Landscape_ISO5457_minimal.svg"
pre='import FreeCAD as App\nV=App.Vector\ndoc=App.ActiveDocument; src=[l for l in doc.Assemblatge.Group if l.TypeId=="App::Link"]\n'
for pg,views in (("Pla1_Vistes",[("Planta","0,0,1",240,190,"1,0,0"),("Alcat","0,-1,0",240,80,"1,0,0"),("Perfil","1,0,0",60,80,"0,1,0")]),
                 ("Pla2_Vistes",[("Posterior","0,1,0",300,190,"-1,0,0"),("Esquerra","-1,0,0",90,190,"0,-1,0"),("Iso","1,-1,1",200,70,"0,0,1")])):
    go(pre+f'p=doc.addObject("TechDraw::DrawPage","{pg}"); t=doc.addObject("TechDraw::DrawSVGTemplate","Tpl_{pg}"); t.Template="{T}"; p.Template=t\nprint("{pg}")',3)
    for n,d,x,y,xd in views:
        go(pre+f'v=doc.addObject("TechDraw::DrawViewPart","{n}"); doc.{pg}.addView(v); v.Source=src; v.Direction=V({d}); v.XDirection=V({xd}); v.ScaleType="Custom"; v.Scale=1.0; v.X={x}; v.Y={y}\nprint("{n}")')
time.sleep(10)
