# Estructura del Google Sheet

## Pestanya Empreses (una fila per empresa)

| Col | Capçalera | Qui l'omple | Notes |
|---|---|---|---|
| A | ID | importació | Únic, format `E0001`. No el canviïs mai. |
| B | Empresa | importació | |
| C | Domini | importació | `empresa.com`, sense `www` ni `https`. Clau anti-duplicats. |
| D | País | importació | |
| E | Àmbit | importació | `Nacional` / `Global` |
| F | Sector | importació | |
| G | Requeriments | importació | IDs separats per comes: `R03, R07` |
| H | Encaix | importació | `A` (molt probable) / `B` / `C` |
| I | Nom contacte | importació | Buit si l'adreça és genèrica |
| J | Càrrec contacte | importació | |
| K | Email | importació | Una sola adreça |
| L | Tipus email | importació | `Genèric` / `Personal` / `Formulari` |
| M | Font | importació | URL d'on s'ha tret el contacte |
| N | Responsable | Claude (tasca 2) | Email @cosmicresearch.org de la persona. Buit = lliure: qualsevol persona la pot agafar |
| O | Plantilla | importació | Buit = `default` (model coet, castellà). També `ca`, `en` (coet) i `motor`, `motor_ca`, `motor_en` (model motor, per a propulsió) |
| P | Línia personalitzada | **Claude (tasca 2)** | 1-2 frases |
| Q | Estat | Claude | Veure els estats més avall |
| R | Data enviament | **Claude (tasca 3)** | `AAAA-MM-DD` |
| S | Data seguiment 1 | **Claude (tasca 4)** | `AAAA-MM-DD` |
| T | Data seguiment 2 | **Claude (tasca 4)** | `AAAA-MM-DD` |
| U | Gmail ID | **Claude (tasca 3)** | ID del primer missatge. Després no el canviïs. |
| V | Thread ID | **Claude (tasca 3)** | ID del fil de Gmail. Fes-lo servir amb `get_thread`. Després no el canviïs. |
| W | Notes | tothom | Afegeix-hi text separat per ` \| `. No esborris el que ja hi ha. |

**Com escriure en una fila:** busca-la pel seu `ID` (llegeix `Empreses!A:A`), no per posició, perquè altres persones poden haver afegit o reordenat files. Després escriu només les cel·les que canvien, amb `update_values` (per exemple, `Empreses!Q57:Q57`). Per afegir files noves (empreses, Log, Equip), fes servir `append_values` amb el rang `Pestanya!A1`: `update_values` falla si escrius més enllà de l'última fila de la quadrícula.

## Estats (columna Q)

| Estat | Significat | Qui el posa |
|---|---|---|
| `Pendent` | No s'ha enviat res | importació |
| `Enviat` | Primer correu enviat | Claude |
| `Seguiment 1` / `Seguiment 2` | Seguiment enviat | Claude |
| `Resposta` | L'empresa ha contestat i cal respondre-li | Claude |
| `En conversa` | Ja li hem respost i esperem resposta seva | Claude |
| `Acord` | Ha dit que sí (cal detallar-ho a Notes) | Claude, amb el vistiplau de la persona |
| `No interessat` | Ha dit que no | Claude |
| `Rebot` | L'adreça no existeix | Claude |
| `Baixa` | Ha demanat no rebre més correus. No s'hi torna a escriure MAI. | Claude |
| `Descartat` | Domini duplicat o empresa descartada | Claude / importació |

## Altres pestanyes

- **Requeriments:** `ID` (R01, R02… sempre amb 2 dígits) · `Nom` · `Tipus` (Espècie/Diners/Servei) · `Quantitat` · `Valor estimat (€)` · `Descripcio_ca` · `Descripcio_es` · `Descripcio_en`.
- **Plantilles:** `Clau` · `Idioma` · `Assumpte` · `Cos` · `Seguiment1` · `Seguiment2`. Els placeholders van entre `{{…}}`: qualsevol capçalera d'Empreses, i a més `salutacio`, `llista_requeriments`, `remitent_nom` (el nom de la persona a Gmail) i `signatura_gmail`.
- **Signatura:** les plantilles acaben amb la salutació final ("Un saludo,") i prou. Tots els correus s'envien amb `includeSignature: true`, i Gmail hi afegeix la signatura de la persona, amb el logo i el format. No escriguis la signatura a les plantilles, o sortirà dues vegades. `{{signatura_gmail}}`, si hi és, s'esborra.
- **Equip:** `Email` · `Nom` · `Càrrec` · `Telèfon`. Claude hi afegeix cada persona el primer cop que fa servir la skill; Resum en treu els noms.
- **Config:** `MIDA_LOT` (40 per lot), `DIES_SEGUIMENT_1` (5), `DIES_SEGUIMENT_2` (7), `OBJECTIU_EMPRESES_PER_REQ` (50), i els límits diaris: `LIMIT_SETMANA_1` (40), `LIMIT_SETMANA_2` (120).
- **Resum:** són fórmules. No hi escriguis.
- **Log:** Claude hi afegeix una fila per cada correu que envia (primer correu, seguiment o resposta): `Data | Usuari | Acció | Empresa | Email | Assumpte`.
