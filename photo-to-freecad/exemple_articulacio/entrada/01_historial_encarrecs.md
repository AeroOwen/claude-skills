# Historial d'encàrrecs de l'usuari (ordre cronològic) i com s'han traduït al model

Aquest és l'"input" real que va dirigir el model. Cada pas és acumulatiu. L'estat final és a `02_especificacio_final.md`.

1. **Encàrrec inicial** (`00_encarrec_original.md`): reconstruir una articulació de dos eixos a partir de 9 imatges (5 fotos + làmina de cotes + 3 primers plans). PartDesign, esbossos restringits, full `Params`, assemblatge amb juntes de revolució, STEP, plànols TechDraw en PDF, taula de cotes i validació.
2. **«No vull mesures noves, fes servir valors de disseny coherents».** Tot el que no surt a la làmina es marca com a *estimat/disseny* i queda editable a `Params`.
3. **Croquis de l'usuari amb les vistes front/right/rear/left (v6):** dos eixos horitzontals perpendiculars. La peça pintada de vermell és fixa; la peça blava (el braç) és la mòbil. Només les femelles castell duen volandera.
4. **Cargoleria de catàleg** (tres PDF: Fator 2007, Fator EN 14399, catàleg Hispanox): «fes que els cargols i volanderes siguin els del PDF que quadren amb la descripció». Resultat: DIN 933 M8, DIN 935 M8, DIN 125-A 8,4 i DIN 94 2×16. L'EN 14399 (HV estructural, M12 en amunt) no aplica a M8.
5. **Re-arquitectura (v7):** «la peça vermella va ancorada a terra; la mobilitat es fa a través d'ella amb un passador; l'eix horitzontal de dreta a esquerra ha d'anar per dins de la peça vermella; no ha d'existir la banda de sota el barrilet». La vermella és un cilindre Ø20 fix, ancorat pel cargol dret (hexagonal) i l'espàrrec esquerre (estrella), tots dos en forats cecs. El braç gira només sobre el passador Y, que travessa el cilindre pel mig.
6. **«Aixeca el braç a 60° respecte al terra».** Posició verificada sense col·lisions.
7. **Femelles estrella (v8):** «l'espiga ha de sobresortir una mica de la corona, i hi ha d'haver un pin que passi pels forats de la corona per bloquejar-la; el pin s'ha de poder posar i treure». Passadors d'aletes com a cossos separats i extraïbles (DIN 94).
8. **Recuperar el recorregut (v9b):** amb els caps DIN 933 el braç topava als ancoratges a −2,6°. Decisió delegada a l'usuari: «el que consideris oportú». Ancoratges a 9,0 mm de la vora (lectura 9,4) i caps girats 30°.
9. **Captures:** braç a 60°, vistes iso/front/right, sense els cadenats de les unions fixes.
10. **Revisió independent:** femelles DIN 935 amb 6 ranures, caixetí amb material i numeració, secció A-A, llista de peces amb globus, cotes de placa, galta i M8, notes de plànol.

Unitat de la làmina: **centímetres** (confirmat). Els noms de les persones del caixetí no s'inclouen.
