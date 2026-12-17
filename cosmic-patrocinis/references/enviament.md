# Enviar el primer correu amb Gmail

Ho fas tu amb el connector de Gmail, des del compte de la persona. No hi ha cap script ni cap menú.

## 1. Comprovacions abans de començar

- **Plantilles acabades.** Llegeix la pestanya Plantilles. Si el text de la plantilla que faràs servir encara té algun fragment entre claudàtors (`[PRESENTACIÓ…]`, `[CONTRAPARTIDES…]`, `[ENLLAÇ DOSSIER]`…), **no enviïs res**. Digues a la persona que l'equip ha d'escriure aquell text primer: pot enganxar-te'l i el poses tu a la plantilla (tasca 1).
- **Límit d'avui.** Compta, a Empreses, les files on `Responsable` = tu:
  - `dies_enviant` = quantes dates diferents hi ha a `Data enviament`;
  - `enviats_avui` = quantes tenen `Data enviament` = avui.
  - El límit diari és `LIMIT_SETMANA_1` (40) mentre `dies_enviant` ≤ 5, i `LIMIT_SETMANA_2` (120) a partir del 6è dia. `restant` = límit − `enviats_avui`.
  - Si `restant` ≤ 0, digues-ho i para. Un lot és com a màxim `min(MIDA_LOT, restant)`, i mai més de 40 per conversa.

## 2. Triar les files

Les files del lot són les que ja has preparat a la tasca 2: `Responsable` = tu, Estat `Pendent` i `Línia personalitzada` plena (si `EXIGIR_LINIA_PERSONALITZADA` = `SI`). Abans d'enviar-ne cap, comprova:
- que l'adreça `Email` sembla vàlida i no surt a cap altra fila ja enviada;
- que cap altra fila amb el mateix `Domini` no té un Estat diferent de `Pendent` o `Descartat`. Si en té, posa aquesta fila a `Descartat`, amb el motiu a Notes, i no l'enviïs.

## 3. Escriure cada correu

Tria la plantilla per la columna `Plantilla`: `ca`, `en`, `motor`, `motor_ca`, `motor_en`, o qualsevol altra clau que existeixi a Plantilles. Si està buida o la clau no existeix, fes servir `default`.

Omple els placeholders:
- qualsevol capçalera d'Empreses (`{{Empresa}}`, `{{Línia personalitzada}}`…) amb el valor de la fila;
- `{{salutacio}}`: si hi ha `Nom contacte`, "Estimado/a Nom:" (`ca`: "Benvolgut/da Nom,"; `en`: "Dear Nom,"); si no, "Estimado equipo de Empresa:" (`ca`: "Benvolgut equip de Empresa,"; `en`: "Dear Empresa team,");
- `{{llista_requeriments}}`: una llista `<ul><li>…</li></ul>` amb la `Descripcio_<idioma>` de cada requeriment de la fila (o `Descripcio_es` si no n'hi ha en aquell idioma);
- `{{remitent_nom}}`: el teu nom tal com surt a Gmail (vegeu *Inici de cada conversa* a SKILL.md);
- `{{signatura_gmail}}`, si hi és: esborra'l del text. La signatura la posa Gmail.

Si queda algun `{{…}}` sense omplir, aquella fila no s'envia: digues quin placeholder falta.

L'assumpte és el camp `Assumpte`, en text pla. El cos va en HTML: cada salt de línia és un `<br>`, i la llista va tal qual.

## 4. Aprovació

Mostra una taula `# | ID | Empresa | Email | Encaix | Línia personalitzada`, i el correu sencer de la primera fila (assumpte i cos) com a mostra. Pregunta: "Envio aquests N correus des de <el teu email>?". Si la persona en treu algun, respecta-ho. Sense un "sí" explícit, no s'envia res.

## 5. Enviament, un per un

Per a cada fila aprovada:
1. Torna a llegir la fila pel seu `ID` (`Empreses!A:W`). Si l'Estat ja no és `Pendent`, o el Responsable ja no ets tu, salta-la.
2. `send_message` amb `to` = [`Email`], `subject`, `htmlBody` i **`includeSignature: true`**.
3. Si ha anat bé, escriu de cop a la fila `Q:V` (Estat, Data enviament, Data seguiment 1, Data seguiment 2, Gmail ID, Thread ID): `Enviat`, la data d'avui (`AAAA-MM-DD`), buit, buit, l'`id` i el `threadId` que retorna `send_message`.
4. Si falla, no canviïs la fila. Apunta l'error i continua amb la següent.

**Després del primer enviament del dia**, comprova la signatura: `get_message(id, FULL_CONTENT)`. Si l'`htmlBody` no conté `gmail_signature`, la persona no té signatura a Gmail. En aquest cas, a la resta de correus afegeix tu mateix, al final del cos, el nom i "Cosmic Research" en una línia, i recomana-li que en configuri una a Gmail (*Configuració → Mostra tota la configuració → General → Signatura*).

## 6. Registre

Al final del lot, afegeix una fila al Log per cada correu enviat: `Data | Usuari | Acció | Empresa | Email | Assumpte`, amb Acció = `Enviat`. Després, fes un resum: enviats, saltats (i per què), errors, i quants en queden per avui.
