# Exemple reproduïble: articulació de dos eixos (FreeCAD)

- `entrada/` — l'input: encàrrec original, historial d'instruccions, especificació final amb totes les cotes, descripció de les fotos.
- `scripts/` — pipeline numerat 01→14 (model, assemblatge, verificació, plànols TechDraw, PDF, STEP, captures).
- `run.py` — executa un script dins FreeCAD via XML-RPC (:9875).
- `sortida_referencia/` — FCStd, STEP, PDFs i captures esperats.

Instruccions i comprovacions: vegeu `../SKILL.md` § Reproduir l'exemple.
