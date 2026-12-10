# Especificació final (v10) — tot el que cal per obtenir el mateix model

Eixos globals: X dreta–esquerra, Y davant–darrere, Z amunt. Unitats mm. Origen al centre de la placa, z = 0 a la cara inferior de la placa. Tots els valors són editables al full `Params` (alias entre parèntesis).

## Paràmetres (`Params`)
| Alias | Valor | Origen |
|---|---:|---|
| plate_w / plate_l / plate_t | 46 / 60 / 5 | làmina (4,6 i 6 cm); gruix estimat |
| corner_R | 8 | estimat |
| anch_edge | 9,0 | lectura 9,4 (0,94 cm) −0,4 per recuperar recorregut |
| anch_d / hole_d | 8 / 8,4 | M8 / forat de pas |
| hex_d / head_h | 14,38 / 5,3 | DIN 933 M8 (e, k) catàleg Hispanox |
| washer_d / washer_t | 16 / 1,6 | DIN 125-A 8,4×16×1,6 |
| nut_m / nut_w / slot_n | 9,5 / 6,5 / 2,5 | DIN 935 M8 (m, w); n estàndard |
| cot_hole / cot_d / cot_c / cot_L | 2 / 1,8 / 3,6 / 16 | DIN 94 2×16 |
| base_w / base_l / base_t | 100 / 110 / 8 | maqueta de disseny |
| supp_h, ear_w, ear_z, barrel_d, lug_t, fork_gap, arm_w | 21,8; 16; 27; 20; 3,2; 0,3; 21,7 | làmina (2,18; 2,17) i estimacions |
| pinX_z, pinY_z | 18 | alçada dels eixos |
(`pivT_x`, `pinP_x`, `pinP_z`, `boss_*`, `tongue_t`, `arm_t`, `arm_len` queden sense ús o heretats.)

## Cossos (13 `PartDesign::Body`) i posicions
- **Placa** 46×60×5, cantonades R8, amb dos muntants (orelles) del cavallet; **BasePosterior** 100×110×8 sota la placa (z −8…0), cos separat (maqueta).
- **CargolAncoratge** (1 cos, 4 enllaços) a (±14, ±21): espiga Ø8 per sota, cap DIN 933 de z = 5 a 10,3 **girat 30°** amb cara plana cap al braç.
- **Vermell** (peça intermèdia, fixa): cilindre Ø20 × 23,6 d'eix X a z = 18 entre els muntants (x ±12…±18), forats cecs Ø8×6 a cada extrem, forat travesser Y Ø8,4. No hi ha cap banda inferior.
- **Eix X (fix, forats cecs):** dreta, PassadorX = DIN 933 M8 (espiga x 5,8→18, cap 18→23,3). Esquerra, EspigaX (espàrrec) + VolanderaX (x −18…−19,6) + TuercaX DIN 935 (x −19,6…−29,1); l'espàrrec sobresurt fins a x = −32,1; forat transversal per al passador d'aletes a x = −27,6.
- **Eix Y (únic eix de revolució):** PassadorY DIN 933 M8 amb cap hexagonal a y −14,6…−19,9; VolanderaY y 14,6…16,2; TuercaY y 16,2…25,7; extrem de l'espiga y = 28,7; forat per al passador d'aletes a y = 24,2.
- **PassadorAletes** (cos DIN 94 simplificat, recte): espiga Ø1,8×16 + ull Ø3,6, vertical (+Z). Dos enllaços (a x = −27,6 i y = 24,2); extraïbles 20 mm cap amunt.
- **Brac:** dues galtes de 3,2 mm a y ±[11,4…14,6] amb anell Ø24 al voltant de l'eix Y, allargades fins a x = −37; cos que va de x = −36 a −105 amb perfil cònic i corbat en planta ((−36, 14,6)→(−70, 18,5)→(−105, 22) i simètric (−36,−14,6)→(−70,−12,5)→(−105,−9)); gruix 14 (z 11…25). La geometria de l'esbós es crea **sense restriccions de coincidència** (amb elles surt un pajarita autointersecant i dos sòlids).

## Assemblatge
`Assembly::AssemblyObject`, un `App::Link` per peça. **Tot fix (GroundedJoint)** excepte el braç. Una sola junta de revolució `J_Passador_Y` entre el braç i el PassadorY (eix Y a z = 18). Moviment: `J_Passador_Y.Offset1 = Rotation(Z, angle)`.

## Resultats esperats (comprovació)
- 18 objectes, **17 sòlids vàlids**, volum total **154 256,9 mm³**, bbox X[−105,50] Y[−55,55] Z[−8,30]; STEP reimportat idèntic.
- Posició inicial: **0 interferències**, 15 contactes previstos, joc mínim 0,1 mm.
- Passadors d'aletes: surten +Z 20 mm sense col·lisió.
- Braç: sense col·lisió a −12°, 30°, 60°, 90°, 120°; límit inferior ≈ **−12,2°** (la punta toca la base posterior).
- Plànols A3: Pla 1 (planta, alçat, perfil + 8 cotes + llista de 11 peces amb globus + notes) i Pla 2 (posterior, esquerra, iso + secció A-A).
