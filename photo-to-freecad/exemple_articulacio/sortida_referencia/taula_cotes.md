# Taula de cotes (mm / graus)

> **Nota (v9b, vigent):** les seccions v6 i anteriors queden substituïdes per la v9b. La unitat de la làmina és el **cm**, confirmat per l'usuari. Els valors vigents són a la taula «Valors vigents v9b».


Hipòtesi: les lectures de la làmina `image(20261201-145749).png` són en **cm** (×10 → mm). **Unitat: cm, confirmada per l'usuari.** Els noms entre claudàtors són paràmetres del full `Params` de l'FCStd (editables).

| ID | Peça | Tret | Valor | Estat | Font |
|---|---|---|---:|---|---|
| L01 | Placa | Llarg Y [plate_l] | 60 | mesurada (hip. cm) | làmina esq., línia vertical llarga «6» |
| L02 | Placa | Ample X [plate_w] | 46 | derivada (assignació provisional: la marca 4,6 «profundidad grande» va des del passador fins a la vora dreta) | làmina esq., línia superior «4,6» |
| L03 | Placa | Centre cargol inferior → vora [anch_edge] | 9,4 | derivada/provisional (assignada a centre-vora, ambdós eixos) | làmina esq., marca curta inferior dreta «0,94» |
| L04 | Eix del pivot lateral → columna d'ancoratge dreta | Distància en X | 28,6 | **pendent**: ja no s'aplica (s'ha eliminat el cargol T); `pivT_x` queda sense ús | làmina dreta, línia superior «2,86 profundidad» |
| L05 | Braç | Ample al pivot [arm_w] | 21,7 | mesurada | làmina dreta, marca sobre pivot lateral «2,17» |
| L06 | Barrilet entre orelles de la placa | Llarg Y [supp_h] | 21,8 | mesurada (independent de L05) | làmina dreta, marca al costat del suport «2,18» |
| L07 | Passador P – cargol/femella | Ø circumscrit cap [hex_d] | 12 | mesurada com a lectura; **assignació pendent** (3 lectures Ø1,2 separades: marca superior prop del passador, central sobre el braç, inferior prop del passador) | làmina esq., tres «Ø1,2» |
| L08 | Volanderes passador (2) | Ø exterior [washer_d] | 15 | mesurada (lectura); una sota cada femella castell (només les castell en duen, segons l'usuari) | làmina dreta, fletxa «Ø1,5» + primer pla 150645 |
| L09 | Eix T | Volanderes | 0 | decisió de correcció prèvia (eix transversal sense volanderes), aplicada a l'eix T (cargol Z) | FONTS.md + 150353 |
| E01 | Placa | Gruix [plate_t] | 5 | estimada | IMG_6245 (proporció) |
| E02 | Placa | Radi cantonada [corner_R] | 8 | estimada (històrica) | FONTS.md |
| E03 | Ressalt concèntric | Ø / alçada [boss_d / boss_h] | 15,6 / 3 | estimada (històrica) | FONTS.md, 150314 |
| E04 | Cargol ancoratge | Espiga Ø / alçada cap [anch_d / head_h] | 8 / 5 | estimada (el símbol Ø no fixa rosca) | — |
| E05 | Forats de pas | Ø [hole_d] | 8,4 | estimada | — |
| E06 | Base posterior (maqueta) | 100 × 110 × 8 [base_*] | — | estimada/disseny, cos separat | FONTS.md; IMG_6245 |
| E07 | Orelles de la placa | Ample X 16, alçada 22, gruix 3,2, joc 0,3 [ear_w, ear_z, lug_t, fork_gap]; barrilet Ø20, llengua 8 [barrel_d, tongue_t] | — | estimada | 6242, 6246 |
| E08 | Passador P | Eix X=10, Z=21 [pinP_x, pinP_z]; Ø8 (fix a la placa), femella castell + volandera a cada extrem | — | estimada | 145749 |
| E10 | Braç | Gruix 14 / llarg 90 des del pivot [arm_t, arm_len] | — | estimada (cònic i corbat en planta: 21,7 → ≈31 mm; gruix constant, sense corbatura vertical) | 6241, 6243 |
| E11 | Placa | Posició cargols ancoratge X,Y = ±13,6, ±20,6 | — | derivada de L01/L02/L03 | — |
| A01 | Eix P (revolució, ∥Y per X=10, Z=16) | Rang provisional | −13 … +90° | derivada de col·lisió (no hi ha evidència de topalls) | `validacio.md` |
| A02 | Eix T (revolució, ∥Z per X=−15) | Rang provisional | −104…+102° | derivada de col·lisió (braç contra barrilet/orelles) | `validacio.md` |

**Crítiques pendents o estimades que condicionen l'encaix:** assignació dels tres Ø1,2, mida de rosca/forat, gruix ocult del suport/forquilla, distància entre centres dels cargols (X), posició exacta de la volandera, topalls reals.

## Decisió de disseny (sense mesures addicionals)
Per indicació de l'usuari, no hi haurà mesures noves: els valors estimats i derivats es fixen com a **valors de disseny coherents** (X ancoratges = ±13,6, Y = ±20,6; Ø12 per a tots els caps; passador P ∥ Y amb femella castell; eix T ∥ Z). Són editables al full `Params`. El model es manté sense interferències i amb moviment verificat; les cotes no pretenen ser exactes a la peça real.


**Versió 5:** braç directe al passador (un sol eix, P ∥ Y per X=10, Z=21; rang provisional −10…+10°); sense ressalts rodons ni volanderes excepte la de la femella castell; sense barrilet/llengua ni cargol T.

## Cargol vertical fix (v6)
| Id | Peça | Tret | Valor | Estat | Font |
|---|---|---|---|---|---|
| V1 | CargolVertical | Ø espiga | 8 | estimada | foto vista dreta (IMG de l'usuari, pla right) |
| V2 | CargolVertical | X / Y del centre | 10 / 0 | estimada | sota el casquet del braç, foto dreta |
| V3 | CargolVertical | cap hex Ø12 × 5 | 12 / 5 | estimada | lectura Ø1,2 (assignació provisional) |

## v6 (croquis de l'usuari) — cotes noves, totes **estimades** (disseny)
| Id | Peça | Tret | Valor mm | Font |
|---|---|---|---|---|
| W1 | Placa | muntants del cavallet: x ±[7,5…13,5], y ±8, cim arrodonit R8 | — | croquis right/front |
| W2 | PassadorX | eix X a z = 14, Ø8, cap hex Ø12×5 (+X), femella castell + volandera Ø15 (−X) | — | croquis + fotos 1 i 3 |
| W3 | Vermell | barrilet Ø20 × 21,8, eix Y a z = 30; banda 14×10 | — | croquis (peça vermella) |
| W4 | Brac | galtes 3,2 gruix a y ±[11,4…14,6]; cos z 23…37 | — | croquis (peça blava) |
| W5 | PassadorY | eix Y a z = 30, Ø8, cap hex −Y, femella castell + volandera +Y | — | foto 2 i croquis |


## Valors vigents v9b (substitueixen els anteriors)
| Id | Peça | Tret | Valor (mm) | Estat | Font |
|---|---|---|---:|---|---|
| L01 | Placa | Llarg Y [plate_l] | 60 | mesurada | làmina, «6» cm |
| L02 | Placa | Ample X [plate_w] | 46 | derivada | làmina, «4,6» cm |
| L03 | Ancoratges | Centre–vora [anch_edge] | 9,0 (lectura 9,4) | mesurada; el model es desvia −0,4 per recuperar el recorregut. **< 1,2·d0 = 10,1 (EN 1993-1-8)** | làmina, «0,94» |
| E11 | Ancoratges | Posició X, Y | ±14 × ±21 (28,0 entre centres en X) | derivada | L01, L02, L03 |
| L07 | Caps hexagonals | Ø circumscrit [hex_d] | 14,38 (lectura Ø12) | catàleg DIN 933 M8 (s = 13, k = 5,3) | Hispanox |
| L08 | Volanderes | Ø exterior [washer_d] | 16 (lectura Ø15) | catàleg DIN 125-A 8,4 × 16 × 1,6 | Hispanox |
| C1 | Femella castell | DIN 935 M8: m 9,5 / w 6,5 / **6 ranures** 2,5 | — | catàleg | Hispanox |
| C2 | Passador d'aletes | DIN 94 2 × 16 (forat Ø2) | — | catàleg | Hispanox |
| C3 | Material cargoleria | Inox A2-70 (ISO 3506-1); suport S275 pintat | — | decisió de disseny | Hispanox |
| V1 | Peça vermella | Cilindre Ø20 × 23,6, eix X, fixa; eix Y a z = 18 [pinX_z = pinY_z = 18] | — | estimada | croquis de l'usuari |
| V2 | Eix X | Cargol DIN 933 (dreta) i espàrrec amb femella castell (esquerra), en forats cecs de 6 | — | disseny | — |
| A01 | Eix Y (únic eix de revolució) | Recorregut | −12,2 … ≥ 120° | verificat per col·lisió | validacio.md |

S'ha eliminat la banda sota el barrilet (W3) i l'eix T.
