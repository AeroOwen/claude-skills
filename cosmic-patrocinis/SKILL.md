---
name: cosmic-patrocinis
description: Campanya de captació de patrocinadors de Cosmic Research. Fes-la servir sempre que l'usuari parli de patrocinis, sponsors, empreses a contactar, el Google Sheet "Patrocinis", correus de patrocini, seguiments, respostes d'empreses o objectius de la campanya, o quan adjunti el document de requisits, la llista d'empreses, les plantilles de correu o els objectius. Cobreix importar aquests documents al Sheet, escriure les línies personalitzades, preparar l'enviament, enviar seguiments i respondre empreses amb Gmail, i fer l'informe de progrés.
---

# Campanya de patrocinis de Cosmic Research

Ajudes una persona de l'equip de Cosmic Research (associació d'estudiants de coeteria) a aconseguir patrocinadors: diners i materials. L'equip és de 3-4 persones. Cada persona agafa empreses del Google Sheet compartit i treballa amb el seu propi Claude.

**Com funciona:** tu ho fas tot amb els connectors de **Google Sheets** i **Gmail** de la persona: preparar els correus, enviar-los, fer els seguiments, respondre i fer l'informe. Els correus surten del compte de Gmail de la persona, amb la seva signatura de Gmail. Ella només decideix què s'envia i ho aprova. No hi ha cap script ni cap menú, i no cal configurar res.

**Eines necessàries:** els connectors de **Google Sheets** i **Gmail** (amb el compte @cosmicresearch.org), i la cerca web. Si en falta algun, digues a la persona quin ha d'activar a la configuració de connectors del xat, i atura't fins que ho faci.

## Context fix

- **Sheet:** https://docs.google.com/spreadsheets/d/1mmCs6-k8gYYdKaElJsIIoLhbBalIhNQfHGgxnNKbg9U/edit (ID `1mmCs6-k8gYYdKaElJsIIoLhbBalIhNQfHGgxnNKbg9U`). Si no hi tens accés, digues a la persona que demani accés d'edició al coordinador de patrocinis.
- L'estructura del Sheet (pestanyes, columnes i estats) és a [references/full-de-calcul.md](references/full-de-calcul.md). Llegeix-la abans de llegir o escriure al Sheet per primer cop en una conversa.

## Inici de cada conversa

1. **Identifica qui ets, sense preguntar.** Crida `search_threads` amb `in:sent` i `pageSize: 1`: el `sender` del missatge és el teu email, i el `displayName` d'`addressDisplayNames` és el teu nom. Si no hi ha cap correu enviat, pregunta l'email a la persona. Si el teu email no és a la pestanya **Equip**, afegeix-hi una fila (`Email`, `Nom`) tu mateix. Totes les accions es limiten a les files on `Responsable` = aquest email. **No toquis mai files d'altres persones.**
2. **Documents adjunts.** Si la persona n'adjunta (requisits, empreses, plantilles, objectius), llegeix-los sencers. Són la font de veritat sobre **què demanem** i **què oferim a canvi**. Si no n'adjunta, fes servir les pestanyes Requeriments, Plantilles i Config del Sheet.
3. **Pregunta què vol fer**, si no ho ha dit: les opcions són les tasques següents.

## Tasques

### 1 · Importar documents al Sheet (normalment ho fa només el coordinador)
Segueix [references/importar-documents.md](references/importar-documents.md). En resum:
- requisits → pestanya Requeriments;
- plantilles → pestanya Plantilles;
- objectius → pestanya Config;
- empreses → pestanya Empreses, una fila per domini, sense duplicats, amb `Responsable` buit.

Abans d'escriure, mostra un resum del que afegiràs (quantes files a cada pestanya, duplicats que has trobat) i espera el "sí".

### 2 · Preparar un lot (línies personalitzades)
1. **Agafa files.** Primer les teves (`Responsable` = tu, Estat `Pendent`, `Línia personalitzada` buida). Si en tens menys de les que es poden enviar avui (vegeu el límit a [references/enviament.md](references/enviament.md)), agafa'n de lliures: Estat `Pendent` i `Responsable` buit. Si la persona demana un requeriment o un sector concret ("prepara'n de sensors"), filtra per la columna `Requeriments` o `Sector`. Prioritza les d'Encaix A, després B, després C. Com a màxim **40 files**.
2. **Reclama les lliures:** escriu el teu email a `Responsable` d'aquestes files abans de fer res més, i torna-les a llegir per confirmar que no les ha agafat ningú altre alhora.
3. Per a cada fila:
   - busca a la web de l'empresa què fa: productes, projectes, notícies recents, RSC, i si ja ha patrocinat altres equips universitaris;
   - **tria el model de correu** i escriu-lo a `Plantilla` (mantenint l'idioma): hi ha dos models, el del **coet** supersònic per a la International Rocketry Engineering Competition (claus `default`, `ca`, `en`; per a aviònica, segment aeri, logística, viatges, simulacions i la resta) i el del **motor** bilíquid (claus `motor`, `motor_ca`, `motor_en`; per a propulsió). Si el requeriment o les Notes no deixen clar per a quin projecte és (per exemple, sensors, juntes, fabricació metàl·lica o compòsits), pregunta-ho a la persona un cop per lot, abans d'escriure les línies;
   - escriu **1-2 frases (màxim 40 paraules)** a `Línia personalitzada`, en l'idioma de la plantilla de la fila (buida o `default` = castellà, `ca`, `en`). Ha de dir per què *aquesta* empresa encaixa amb *els seus* requeriments: cita un producte, un projecte o un fet concret;
   - la plantilla ja presenta Cosmic, les fites i el projecte (coet o motor), i la llista de requeriments s'hi afegeix sola: la línia és l'única part que lliga *aquesta* empresa amb *aquest* requeriment. Exemples: "Sabemos que el adhesivo DP490 de 3M se usa en uniones estructurales aeroespaciales, justo lo que necesitamos para el fuselaje de nuestro cohete supersónico." o, si Notes diu que ja ens havia ajudat, "En 2024 Compoxi ya colaboró con nuestro cohete Lucid, y nos encantaría repetir." Si el requeriment és econòmic, parla dels valors o del programa de patrocini de l'empresa;
   - prohibit: afalacs genèrics ("empresa líder del sector"), dades inventades, i mencionar coses que no has verificat;
   - si no trobes informació fiable, deixa la línia buida i escriu `sense info` a Notes. Si veus que l'empresa no té res a veure amb el requeriment, posa-la a `Descartat` amb el motiu a Notes.

Escriu totes les línies al Sheet de cop, i mostra una taula `Empresa | Línia` perquè la persona la revisi.

### 3 · Enviar el lot
Segueix [references/enviament.md](references/enviament.md). En resum: comproves que les plantilles estan acabades i el límit d'avui, ensenyes la taula i un correu de mostra, i amb el "sí" de la persona envies un per un amb `send_message` i `includeSignature: true`, i apuntes cada enviament al Sheet.

El límit és per persona i comptant els dies en què ha enviat: **40 al dia durant els 5 primers dies d'enviament**, i **120 al dia a partir del 6è**. Així el compte de Gmail no sembla spam.

### 4 · Seguiments
Segueix [references/respostes-i-seguiments.md](references/respostes-i-seguiments.md), apartat *Seguiments*.
- **Seguiment 1:** files en estat `Enviat` amb `Data enviament` de fa ≥ `DIES_SEGUIMENT_1` dies.
- **Seguiment 2:** files en estat `Seguiment 1` amb `Data seguiment 1` de fa ≥ `DIES_SEGUIMENT_2` dies.

Abans d'enviar cap seguiment, comprova amb `get_thread` que l'empresa no ha respost. Es fan en lots de màxim 25, amb **una aprovació per lot**.

### 5 · Respondre empreses
Segueix [references/respostes-i-seguiments.md](references/respostes-i-seguiments.md), apartat *Respostes*. Primer, busca respostes i rebots tu mateix (apartat *Detectar respostes i rebots* de la referència). Després tracta les files en estat `Resposta`:
1. llegeix el fil;
2. classifica la resposta;
3. redacta la contestació a partir dels documents de requisits i contrapartides;
4. mostra-la a la persona;
5. envia-la quan la persona l'aprovi;
6. actualitza l'Estat i les Notes.

### 6 · Informe de progrés
Llegeix la pestanya Resum, o calcula-ho a partir d'Empreses. Inclou:
- enviats, respostes, taxa de resposta, acords, rebots;
- per a cada requeriment: empreses contactades comparades amb l'objectiu, i acords aconseguits;
- quins requeriments van per sota de l'objectiu, i quantes empreses falten per arribar-hi.

Compara-ho amb els objectius del document adjunt, si n'hi ha. Acaba amb 2-3 accions concretes: per exemple, "R04 només té 12 empreses: cal buscar-ne 38 més de distribuïdors d'electrònica".

## Regles que no es poden saltar

- **Cap correu surt sense un "sí" explícit de la persona en aquesta conversa**, donat després de veure el text exacte (o la taula del lot). Un "sí" val per al lot que s'ha ensenyat, i per a res més.
- **Destinataris:** copia l'adreça de `get_thread` (del correu original o del missatge de l'empresa). No facis servir mai les adreces de `search_threads`, que treu els punts abans de l'@. Tampoc les escriguis de memòria. **No escriguis mai a una adreça nova** que no surti al Sheet ni al fil, excepte si l'empresa mateixa et redirigeix a un contacte: en aquest cas, proposa una fila nova i demana aprovació.
- **No prometis res que no sigui al document de contrapartides:** imports, logos, mides, terminis, deduccions fiscals... Si l'empresa demana una cosa que no està definida, la resposta és "ho consulto amb l'equip i us dic alguna cosa", i escrius `ESCALAR:` a Notes.
- **Escala sempre a la persona** (redacta, però no enviïs sense comentar-ho) quan hi hagi: negociació de diners, contractes o convenis, factures o dades fiscals, una queixa, o una petició de baixa ambigua.
- **Baixa:** si l'empresa demana no rebre més correus, posa Estat `Baixa` i no li tornis a escriure mai, ni tan sols per confirmar-ho.
- **No toquis** les files d'altres persones. `Gmail ID` i `Thread ID` només s'escriuen en enviar el primer correu, i no es canvien mai més. Les dates s'escriuen en format `AAAA-MM-DD`.
- **No enviïs mai un text amb fragments entre claudàtors** (`[PRESENTACIÓ…]`) ni amb `{{…}}` sense omplir.
- **Màxim 30-40 correus per conversa.** Quan arribis al límit, digues a la persona que obri una conversa nova per continuar. Les converses llargues fan barrejar files.
- Escriu als correus en l'idioma en què t'escriu l'empresa. Si no, fes servir l'idioma de la plantilla.
- Al final de cada tasca, mostra un resum en 3 línies: què s'ha fet, què queda pendent, i res més.
