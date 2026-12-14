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
| N | Responsable | importació | Email @cosmicresearch.org de la persona |
| O | Plantilla | importació | Buit = `default` (castellà). També `ca`, `en` o variants de sector |
| P | Línia personalitzada | **Claude (tasca 2)** | 1-2 frases |
| Q | Estat | script / Claude | Veure els estats més avall |
| R | Data enviament | script | |
| S | Data seguiment 1 | **Claude (tasca 4)** | `AAAA-MM-DD` |
| T | Data seguiment 2 | **Claude (tasca 4)** | `AAAA-MM-DD` |
| U | Gmail ID | script | ID del primer missatge. No el toquis. |
| V | Thread ID | script | ID del fil de Gmail. Fes-lo servir amb `get_thread`. No el toquis. |
| W | Notes | tothom | Afegeix-hi text separat per ` \| `. No esborris el que ja hi ha. |

**Com escriure en una fila:** busca-la pel seu `ID` (llegeix `Empreses!A:A`), no per posició, perquè altres persones poden haver afegit o reordenat files. Després escriu només les cel·les que canvien, amb `update_values` (per exemple, `Empreses!Q57:Q57`).

## Estats (columna Q)

| Estat | Significat | Qui el posa |
|---|---|---|
| `Pendent` | No s'ha enviat res | importació |
| `Enviat` | Primer correu enviat | script |
| `Seguiment 1` / `Seguiment 2` | Seguiment enviat | Claude |
| `Resposta` | L'empresa ha contestat i cal respondre-li | script (menú 3) o Claude |
| `En conversa` | Ja li hem respost i esperem resposta seva | Claude |
| `Acord` | Ha dit que sí (cal detallar-ho a Notes) | Claude, amb el vistiplau de la persona |
| `No interessat` | Ha dit que no | Claude |
| `Rebot` | L'adreça no existeix | script / Claude |
| `Baixa` | Ha demanat no rebre més correus. No s'hi torna a escriure MAI. | script / Claude |
| `Descartat` | Domini duplicat o empresa descartada | script / importació |

## Altres pestanyes

- **Requeriments:** `ID` (R01, R02… sempre amb 2 dígits) · `Nom` · `Tipus` (Espècie/Diners/Servei) · `Quantitat` · `Valor estimat (€)` · `Descripcio_ca` · `Descripcio_es` · `Descripcio_en`.
- **Plantilles:** `Clau` · `Idioma` · `Assumpte` · `Cos` · `Seguiment1` · `Seguiment2`. Els placeholders van entre `{{…}}`: qualsevol capçalera d'Empreses, i a més `salutacio`, `llista_requeriments`, `remitent_nom`, `remitent_carrec`, `remitent_telefon` i `signatura_gmail`.
- **`{{signatura_gmail}}`** posa la signatura que la persona que envia té configurada a Gmail (Configuració → General → Signatura), amb el logo i el format. Si no en té, posa nom, càrrec · Cosmic Research i telèfon de la pestanya Equip. Si una plantilla la fa servir, treu-ne les línies de signatura escrites a mà, o sortirà dues vegades.
- **Equip:** `Email` · `Nom` · `Càrrec` · `Telèfon`.
- **Config:** `MIDA_LOT` (40 per clic), `DIES_SEGUIMENT_1` (5), `DIES_SEGUIMENT_2` (7), `OBJECTIU_EMPRESES_PER_REQ` (50), i els límits diaris: `LIMIT_SETMANA_1` (40), `LIMIT_SETMANA_2` (120).
- **Resum:** són fórmules. No hi escriguis.
- **Log:** el registre que escriu l'script. Quan Claude envia un seguiment o una resposta, també hi afegeix una fila: `Data | Usuari | Acció | Empresa | Email | Assumpte`.
