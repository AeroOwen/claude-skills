import FreeCAD as App
doc=App.ActiveDocument
doc.Alcat.X=240; doc.Alcat.Y=97; doc.Perfil.X=78; doc.Perfil.Y=97
pos={"Cota1":(27.5,38),"Cota2":(60,0),"Cota3":(-86,6),"Cota7":(27.5,-38),"Cota8":(3,-48),
     "Cota4":(86,-15),"Cota5":(-86,7),"Cota6":(48,23)}
for n,(x,y) in pos.items():
    d=doc.getObject(n); d.X=x; d.Y=y
doc.recompute(); print({n:doc.getObject(n).Label+" "+doc.getObject(n).FormatSpec for n in pos})

V=App.Vector
iso=doc.Iso; iso.XDirection=V(1,1,0); iso.Scale=0.8; iso.X=150; iso.Y=95
doc.recompute()
