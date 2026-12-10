exec(open('@@WORK@@/03_lib.py').read())
i,c,m=summ(check(0,True)); print("HOME inter",i,"contacts",len(c),"min gap",round(m,3))
for lab in ("PassadorAletesX","PassadorAletesY"):
    L=doc.getObject("L_"+lab); P0=L.Placement; hit=[]
    others={n:doc.getObject("L_"+n).Shape for n in names if n!=lab}
    gmin=99
    for dz in [0.5*k for k in range(0,41)]:
        sh=L.Shape.copy(); sh.translate(V(0,0,dz))
        for n,o in others.items():
            if not sh.BoundBox.intersect(o.BoundBox): continue
            d=sh.distToShape(o)[0]
            if d<1e-6 and sh.common(o).Volume>1e-4: hit.append((dz,n))
            elif dz==0: gmin=min(gmin,d)
    print(lab,"extraccio +Z 0..20mm col·lisions",hit[:5],"joc a casa",round(gmin,3))
for p in (-12,30,60,90,120):
    print(p, summ(check(p))[0])
setang(0)
