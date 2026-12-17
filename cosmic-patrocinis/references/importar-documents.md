# Importar els documents adjunts al Sheet

La persona adjuntarà fins a 4 documents. Poden estar en qualsevol format (PDF, Word, Excel, CSV, text) i qualsevol estructura. Has d'interpretar-los i omplir el Sheet. **Abans d'escriure res**, mostra el pla d'importació i espera l'aprovació.

## 1. Document de requisits → pestanya Requeriments

- Un requeriment per necessitat concreta. Si el document agrupa necessitats ("electrònica"), separa-les quan un mateix tipus d'empresa no les pugui cobrir totes (per exemple, "sensors IMU" i "cablejat" van a empreses diferents).
- `ID`: R01, R02… Si la pestanya ja té requeriments, **no renumeris** els existents: continua la numeració.
- `Tipus`: Espècie, Diners o Servei.
- `Descripcio_es/ca/en`: una línia curta (màxim 15 paraules), concreta i comprensible per a algú de fora. Per exemple, "Planxes de fibra de carboni de 2 mm (unes 4 de 1×1 m) per a l'estructura del coet". Aquest és el text que apareixerà a la llista del correu.
- Si el document diu què oferim a canvi (contrapartides, nivells de patrocini, beneficis fiscals), **no ho posis al Sheet**: llegeix-ho, i fes-ho servir a les tasques 5 i 6.

## 2. Plantilles de correu → pestanya Plantilles

- Cada plantilla és una fila amb `Clau`, `Idioma`, `Assumpte`, `Cos`, `Seguiment1` i `Seguiment2`.
- Converteix les dades variables del text als placeholders: el nom de l'empresa → `{{Empresa}}`, la salutació → `{{salutacio}}`, la llista de necessitats → `{{llista_requeriments}}`, la frase personalitzada → `{{Línia personalitzada}}`, el nom de qui envia → `{{remitent_nom}}`. Treu la signatura escrita a mà: la posa Gmail.
- Hi ha d'haver sempre una plantilla amb Clau `default`. Si el document només en té una, aquella és la `default`.
- Si no hi ha seguiments, redacta'n 2 curts (màxim 60 paraules cadascun), amb el mateix to que la plantilla. Mostra'ls a la persona.
- El cos ha de mantenir la línia final de baixa ("si prefereix que no li escrivim més, respongui 'no més correus'"; en castellà 'no más correos', en anglès 'no more emails'. Evita paraules com 'baixa' o 'unsubscribe', que sonen a subscripció). Si el document no la porta, afegeix-la i avisa la persona.

## 3. Objectius → pestanya Config

- `OBJECTIU_EMPRESES_PER_REQ`: el mínim d'empreses per requeriment (per defecte, 50).
- Els objectius de diners, de materials o de dates no tenen columna al Sheet: recorda'ls per a l'informe (tasca 6) i menciona'ls quan facis el pla.

## 4. Llista d'empreses → pestanya Empreses

1. **Normalitza** cada empresa: `Domini` en minúscules, sense `www.` ni `https://`; `Email` amb una sola adreça; `Àmbit` igual a Nacional (Espanya) o Global.
2. **Elimina els duplicats per domini**, tant dins del document com contra les files que ja hi ha al Sheet. Si una empresa apareix per diversos requeriments, ajunta'ls en una sola fila: `Requeriments: R03, R07`.
3. **Descarta** les adreces `noreply@`, les que tenen més d'una adreça a la mateixa cel·la, i les empreses sense email. Aquestes últimes es poden quedar amb Tipus email = `Formulari` si hi ha un formulari de contacte (l'URL va a Font).
4. **Assigna els IDs** continuant la numeració que ja hi ha (`E0001`, `E0002`…).
5. **No cal repartir-les:** deixa `Responsable` buit i cada persona n'agafa de lliures quan prepara un lot. Si el coordinador vol repartir-les igualment, fes-ho entre les persones de la pestanya Equip **per sector**, perquè cada persona porti uns sectors i aprengui el to adequat. Equilibra el nombre de files per persona (±10%). Si el document ja porta una persona assignada a cada empresa, respecta-la.
6. Posa `Plantilla` segons l'idioma: `default` per a Espanya i Llatinoamèrica, `ca` si l'empresa és catalana i petita/local (en cas de dubte, `default`), i `en` per a la resta. Si el requeriment és de propulsió, fes servir la variant del motor: `motor`, `motor_ca` o `motor_en`.
7. `Encaix`:
   - **A**: l'empresa fabrica o distribueix exactament el que necessitem, o ja ha patrocinat equips universitaris.
   - **B**: sector relacionat.
   - **C**: empresa gran amb RSC genèrica.
8. `Estat` = `Pendent`.

**Pla que has de mostrar abans d'escriure** (exemple):
```
Requeriments: 14 nous (R01–R14)
Plantilles: default, ca, en (+ 2 seguiments redactats per mi a "en")
Empreses: 812 al document → 47 duplicats ajuntats, 9 sense email descartats → 756 files noves
Repartiment: anna@ 190 (aeroespacial, materials) · joan@ 188 (electrònica) · …
Requeriments per sota de l'objectiu de 50: R09 (23), R12 (31)
```

**Com escriure-ho:** fes-ho per blocs de màxim 200 files amb `update_values`, a partir de la primera fila buida. Quan acabis, rellegeix el recompte de files per confirmar-lo.
