---
name: photo-to-freecad
description: Reconstruct a mechanical part in 3D (FreeCAD) from photos plus annotated dimensions. Use when the user gives photos/sketches of a piece with measurements and asks to model, build, recreate, assemble, animate, export (STEP) or draw (TechDraw/PDF) it in FreeCAD.
---

# Fotos + mesures -> peça 3D parametrica a FreeCAD

Requisits: FreeCAD 1.x obert amb el servidor CADPilot MCP (XML-RPC a `localhost:9875`). Paths relatius a `~/.claude/skills/photo-to-freecad/`. Els scripts de `ejemples_articulacio/` tenen rutes `/RUTA/...` a adaptar.

## Executar codi dins FreeCAD (via agent)
```bash
python3 ~/.claude/skills/photo-to-freecad/rpc.py script.py   # imprimeix "OK: <sortida>" o "ERROR: <excepcio>"
```
Primera linia de cada script de construccio: `exec(open('/ABS/.../photo-to-freecad/lib.py').read())`.
`lib.py` dona: `new_doc(nom, params)`, `body`, `sk_at`, `rect`, `circ`, `hexa`, `bind`, `pad`, `pocket`, `report()`.
Exemple verificat de punta a punta: `example_plate.py` (sortida esperada: `valid True solids 1 vol 6123`).
Model complet real (11 cossos, assemblatge amb juntes, moviment, TechDraw, STEP): `ejemples_articulacio/`.

## Flux
1. **Llegir les fotos amb cura.** Pregunta/confirma quina vista es cada foto (front/right/rear/left) i quins elements son peces separades (el color als croquis indica peça). Un error aqui costa iteracions: l'usuari corregi 5 cops l'estructura del projecte original.
2. **Taula de parametres** (`Params`): un alias per cota, comentari amb origen ("lectura foto", "ESTIMAT", "derivada"). Si l'usuari diu que no cal mesurar mes, fixa valors coherents i marca'ls com a disseny. Unitats ambigues (cm vs mm): declara la hipotesi.
3. **Un `PartDesign::Body` per peça fisica**, esbossos amb restriccions nomenades (`tag_w`, `tag_cx`...) lligades a `Params` amb `bind`. Peces simetriques/repetides: Link a l'assemblatge, no copies.
4. **Verifica cada cos**: `report()` (valid, 1 solid, volum, bbox) i compara volum amb calcul manual.
5. **Assemblatge** (Assembly workbench): `Assembly::AssemblyObject`, `App::Link` per peça, `JointObject.GroundedJoint`, `JointObject.Joint(j,1)` revolute / `(j,0)` fixed amb referencies `(link,["EdgeN","EdgeN"])` d'arestes circulars; resol amb `asm.solve()` (0 = ok). Veure `ejemples_articulacio/assy6.py`.
6. **Validacio**: interferencies amb `A.distToShape(B)[0]` i `A.common(B).Volume`; limits de moviment per bisecció (`motion6.py`). Divideix scripts llargs (limit 90 s).
7. **Lliurables**: `doc.saveAs`, STEP (`Import.export(objs, path)` i reimport per comprovar solids/bbox/volum), TechDraw (`tdall6.py`, `td6.py`) i PDF.

## Gotchas (tots viscuts)
- **Aliases de Params**: no poden coincidir amb unitats (`w`, `l`, `t`, `m`...) -> `ValueError: Invalid alias`. Usa `plate_w`, `plate_t`.
- **Direccio de pad/pocket segons pla**: XY pad +Z; XZ pad cap −Y (`sk_at` ja compensa l'offset); YZ pad cap +X. Pocket tallant des d'una cara superior d'un esbos XY a z=top: per defecte entra al material (`rev=False`); als plans XZ/YZ cal sovint `rev=True`. Comprova SEMPRE el volum: un pocket mal orientat no dona error, nomes volum massa gran.
- **Referencia `b.PadX`** no existeix sobre el Body: usa `doc.getObject("PadX")`.
- **`rtk`/filtres de sortida** poden empassar-se la sortida del CLI: redirigeix a fitxer i llegeix-lo (`> /tmp/o.txt; cat /tmp/o.txt`). macOS: `sed -i ''`, no hi ha `timeout`.
- **Timeout GUI 90 s** per crida RPC: separa motion/TechDraw en scripts petits; crea pagines i vistes TechDraw en crides separades (crash).
- **PDF TechDraw obsolet**: `exportPageAsPdf` torna un render en cache si la pagina no s'ha obert. Abans: `Gui.ActiveDocument.getObject(page).doubleClicked(); Gui.updateGui(); time.sleep(2); page.touch(); doc.recompute(); Gui.updateGui()`, esborra el PDF vell i exporta.
- **Captura 3D**: la vista activa pot ser una pagina TechDraw (`AttributeError: viewIsometric`). Activa la subfinestra "<doc> : 1" (`QMdiArea.setActiveSubWindow`) i usa `v.viewIsometric(); Gui.SendMsgToActiveView("ViewFit"); v.saveImage(path,1600,1100,"White")`. **No facis `Visibility=False` a `G_*`/`Joints`/`J_*`** per treure els cadenats: va deixar tot el model invisible; reobre el .FCStd per recuperar-ho. Si la captura surt en blanc despres de reobrir, vegeu Troubleshooting.
- No lliuris visors HTML ni scripts de CAD com a lliurable si l'usuari ho prohibeix: els scripts son eina interna.

## Troubleshooting
- `ERROR: AttributeError: viewIsometric` -> vista activa no es 3D (vegeu Gotchas).
- Captura 100% blanca despres de `closeDocument` + `openDocument`: la vista 3D antiga queda lligada al doc tancat. Cal que l'usuari obri la vista 3D (doble clic al doc a l'arbre) o crear-ne una amb `Gui.runCommand("Std_ViewCreate")` i activar-la; no verificat que ho resolgui sempre.
- Volum = suma en comptes de resta -> pocket orientat al reves (`rev`).
