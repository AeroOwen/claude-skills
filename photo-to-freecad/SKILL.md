---
name: photo-to-freecad
description: Reconstruct a mechanical part in 3D (FreeCAD) from photos plus annotated dimensions. Use when the user gives photos/sketches of a piece with measurements and asks to model, build, recreate, assemble, animate, export (STEP) or draw (TechDraw/PDF) it in FreeCAD.
---

# Fotos + mesures -> peça 3D parametrica a FreeCAD

Requisits: FreeCAD 1.x obert amb el servidor CADPilot MCP (XML-RPC a `localhost:9875`). Paths relatius a `~/.claude/skills/photo-to-freecad/`. L'exemple complet i reproduible és `exemple_articulacio/` (sense rutes personals).

## Executar codi dins FreeCAD (via agent)
```bash
python3 ~/.claude/skills/photo-to-freecad/rpc.py script.py   # imprimeix "OK: <sortida>" o "ERROR: <excepcio>"
```
Primera linia de cada script de construccio: `exec(open('/ABS/.../photo-to-freecad/lib.py').read())`.
`lib.py` dona: `new_doc(nom, params)`, `body`, `sk_at`, `rect`, `circ`, `hexa`, `bind`, `pad`, `pocket`, `report()`.
Exemple verificat de punta a punta: `example_plate.py` (sortida esperada: `valid True solids 1 vol 6123`).
Model complet real (13 cossos, assemblatge amb juntes, moviment, TechDraw, STEP): `exemple_articulacio/` — **reproduïble de zero**: `entrada/` (encàrrec + historial + especificació final) i `scripts/` 01–14 donen la mateixa figura FreeCAD i els mateixos plànols; `sortida_referencia/` conté el resultat esperat per comparar.

## Reproduir l'exemple (qualsevol usuari)
Amb FreeCAD 1.1+ obert amb CADPilot (RPC a :9875) i un document buit:
```bash
cd ~/.claude/skills/photo-to-freecad/exemple_articulacio
for s in 01_build 02_assy 03_verify; do python3 run.py scripts/$s.py --out ./sortida; done
python3 run.py scripts/04_vistes.py; sleep 15; python3 run.py scripts/05_obrir.py   # repeteix 05 fins veure 3 vistes amb vèrtexs
for s in 06_cotes 07_cotes2 08_layout 09_seccio_caixeti 10_llista_globus 11_pdf 12_export 13_captures; do python3 run.py scripts/$s.py --out ./sortida; done
```
`run.py` substitueix `@@WORK@@`/`@@OUT@@` per rutes reals. Comprovació: 17 sòlids vàlids, volum 154 256,9 mm³, 0 interferències, tuerca castell 668,1 mm³, PDFs idèntics als de `sortida_referencia/`. Les fotos originals no s'inclouen: `entrada/02_especificacio_final.md` conté totes les cotes i posicions (les imatges només aporten la intenció, descrita a `entrada/03_fotos_descripcio.md`). Per a una peça nova, el patró és: historial d'encàrrecs → especificació → scripts numerats executats en ordre. 05 s'ha de repetir fins que TechDraw calculi les vistes (asíncron); 14_pos60.py deixa el braç a 60°.

## Flux
1. **Llegir les fotos amb cura.** Pregunta/confirma quina vista es cada foto (front/right/rear/left) i quins elements son peces separades (el color als croquis indica peça). Un error aqui costa iteracions: l'usuari corregi 5 cops l'estructura del projecte original.
2. **Taula de parametres** (`Params`): un alias per cota, comentari amb origen ("lectura foto", "ESTIMAT", "derivada"). Si l'usuari diu que no cal mesurar mes, fixa valors coherents i marca'ls com a disseny. Unitats ambigues (cm vs mm): declara la hipotesi.
3. **Un `PartDesign::Body` per peça fisica**, esbossos amb restriccions nomenades (`tag_w`, `tag_cx`...) lligades a `Params` amb `bind`. Peces simetriques/repetides: Link a l'assemblatge, no copies.
4. **Verifica cada cos**: `report()` (valid, 1 solid, volum, bbox) i compara volum amb calcul manual.
5. **Assemblatge** (Assembly workbench): `Assembly::AssemblyObject`, `App::Link` per peça, `JointObject.GroundedJoint`, `JointObject.Joint(j,1)` revolute / `(j,0)` fixed amb referencies `(link,["EdgeN","EdgeN"])` d'arestes circulars; resol amb `asm.solve()` (0 = ok). Veure `exemple_articulacio/scripts/02_assy.py`.
6. **Validacio**: interferencies amb `A.distToShape(B)[0]` i `A.common(B).Volume`; limits de moviment per bisecció (`03_verify.py`, `03b_limit_baix.py`). Divideix scripts llargs (limit 90 s).
7. **Lliurables**: `doc.saveAs`, STEP (`Import.export(objs, path)` i reimport per comprovar solids/bbox/volum), TechDraw (`04_vistes.py`…`11_pdf.py`) i PDF.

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
- **Femelles castell DIN 935**: M8 té 6 ranures; es modelen com 4 rectangles girats 30/150/210/330° (peces separades, sense solapar) + la ranura vertical.
- **Secció TechDraw**: `XDirection=(0,-1,0)`, `SectionNormal=Direction=(-1,0,0)`; cotes sobre vistes de secció fallen (projecció de vèrtexs): posa-les a una vista normal.
- **Globus TechDraw**: `OriginX/Y` i `X/Y` són relatius al centre geomètric de la vista.
- **Esbós del braç**: sense restriccions de coincidència (amb elles surt un pajarita i 2 sòlids).
