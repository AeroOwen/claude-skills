# Seguiments i respostes amb Gmail

Eines del connector de Gmail que fas servir aquí: `get_thread`, `reply`, `search_threads` i `create_draft`. Sempre amb `includeSignature: true`: la signatura la posa Gmail. Totes les adreces s'han de copiar de `get_thread`.

## Seguiments

**1. Selecció.** Llegeix les teves files i quedat amb:
- `Enviat`, si avui − `Data enviament` ≥ `DIES_SEGUIMENT_1` → li toca el **Seguiment 1**;
- `Seguiment 1`, si avui − `Data seguiment 1` ≥ `DIES_SEGUIMENT_2` → li toca el **Seguiment 2**.

Agafa'n com a màxim 25 i ordena-les per Encaix (A primer). Les files en estat `Seguiment 2` ja no reben més seguiments.

**2. Comprovació.** Per a cada fila, crida `get_thread(Thread ID, messageFormat: METADATA_ONLY)`.
- Si hi ha algun missatge d'un remitent que no és la persona:
  - si és un rebot (`mailer-daemon`, `postmaster`), posa Estat `Rebot`;
  - si és una resposta automàtica ("fora de l'oficina"), continua amb el seguiment igualment;
  - si és una resposta humana, posa Estat `Resposta` i **no enviïs cap seguiment**.
- Si no tens el Thread ID, busca el fil amb `search_threads` (`to:<domini> in:sent subject:"Cosmic Research"`) i després confirma'l amb `get_thread`.

**3. Redacció.** Pren el text `Seguiment1` o `Seguiment2` de la plantilla de la fila i omple els placeholders:
- `{{salutacio}}` = "Estimado/a Nom:", o "Estimado equipo de Empresa:" (adapta-ho a l'idioma);
- `{{llista_requeriments}}` = una llista amb les descripcions dels requeriments de la fila.

No hi afegeixis contingut nou que no sigui a la plantilla. Com a màxim pots fer un retoc perquè soni natural.

**4. Aprovació.** Mostra una taula `# | Empresa | Email | Seguiment | Primera línia`, i també el text complet d'un dels correus com a mostra. Pregunta: "Envio aquests N seguiments?". Si la persona en treu algun ("tots menys el 3"), respecta-ho.

**5. Enviament**, un per un:
- `reply` amb `messageId` = l'ID de l'**últim missatge que vam enviar nosaltres** dins del fil (obtingut amb `get_thread`);
- `to` = l'adreça del destinatari del correu original, copiada de `toRecipients`;
- `body` amb el text pla, o `htmlBody` si hi ha llista;
- `includeSignature: true`. Si la plantilla té `{{signatura_gmail}}`, esborra'l del text.

**6. Registre.** Després de cada enviament que surti bé:
- Estat → `Seguiment 1` o `Seguiment 2`;
- `Data seguiment N` = la data d'avui (`AAAA-MM-DD`);
- una fila al Log.

Si un enviament falla, no canviïs l'estat d'aquella fila. Explica l'error i continua amb la següent.

## Detectar respostes i rebots

Fes-ho a l'inici de les tasques 4 i 5. Per a cada fila teva en estat `Enviat`, `Seguiment 1`, `Seguiment 2` o `En conversa`, crida `get_thread(Thread ID, messageFormat: METADATA_ONLY)`:
- missatge de `mailer-daemon` o `postmaster` (rebot) → Estat `Rebot`, i a Notes el motiu si surt;
- missatge humà de l'empresa posterior al nostre últim → Estat `Resposta`;
- resposta automàtica ("fora de l'oficina") → no canviïs res.

Els rebots sovint arriben en un fil a part: busca també `search_threads` amb `from:mailer-daemon newer_than:30d` i creua l'adreça rebotada amb la columna `Email`. Fes-ho en blocs de 25 files per no allargar la conversa.

## Respostes

**1. Selecció.** Agafa les teves files en estat `Resposta`, i també les `En conversa` on l'últim missatge del fil sigui de l'empresa.

**2. Lectura.** Fes `get_thread(Thread ID)` en format PLAIN_TEXT i llegeix el fil sencer.

**3. Classificació** de l'últim missatge de l'empresa:

| Tipus | Què fer | Estat final |
|---|---|---|
| **Interessada, demana més informació** | Respon les preguntes amb dades del document de requisits i contrapartides. Proposa 2-3 franges per a una trucada, o adjunta l'enllaç del dossier. | `En conversa` |
| **Diu que sí** (materials o diners) | Agraeix-ho i concreta el següent pas: qui és el contacte, l'adreça d'enviament o el conveni. Si hi ha diners, un contracte o dades fiscals: **ESCALAR**. | `En conversa`; `Acord` només quan la persona ho confirmi |
| **Redirigeix a un altre contacte** | Agraeix-ho. Proposa una fila nova (o canviar l'email) i demana aprovació abans d'escriure al nou contacte. | `En conversa` |
| **Ara no / no tenim pressupost** | Agraeix-ho breument i pregunta si podem tornar a escriure més endavant (per exemple, el pròxim exercici). Apunta-ho a Notes. | `No interessat` |
| **No ens interessa** | Agraeix-ho en una frase, o no responguis si el to és sec. | `No interessat` |
| **Baixa / no escriure més** | No responguis. | `Baixa` |
| **Resposta automàtica** | Res. Torna l'Estat a l'anterior (`Enviat` o `Seguiment N`). | — |

**4. Redacció.** Unes regles per a cada resposta:
- Llarg: màxim 120 paraules, excepte si l'empresa fa preguntes detallades.
- Idioma: el de l'empresa. To: proper i professional.
- Signatura: envia amb `includeSignature: true` perquè surti la signatura de Gmail. Només si la persona no té signatura a Gmail, acaba amb el seu nom i "Cosmic Research".
- Les xifres, quantitats, especificacions i contrapartides **només poden sortir dels documents adjunts o del Sheet**. Si l'empresa pregunta una cosa que no hi és, respon que ho consultes amb l'equip, i escriu `ESCALAR: <pregunta>` a Notes.

**5. Aprovació.** Mostra cada resposta així:
```
[E0123] Acme Composites — Interessada, demana més informació
Ells: "¿Qué cantidad de fibra necesitáis y para cuándo?"
Proposta:
<text complet>
```
Pots ensenyar-ne diverses alhora, però numerades. La persona pot aprovar-les totes ("envia-les"), només algunes ("envia 1 i 3"), o demanar canvis.

**6. Enviament** de cada resposta aprovada:
- `reply` amb `messageId` = l'**últim missatge de l'empresa**;
- `replyAll: true` només si l'empresa hi tenia altres persones en còpia;
- després, actualitza l'Estat i afegeix una nota curta: per exemple, `2026-12-14 Demanen quantitats; enviat dossier i proposat trucada`.

**7. Escalats.** Al final, fes una llista de tots els `ESCALAR` pendents perquè la persona els porti a l'equip.

## Si alguna cosa no quadra

- El Thread ID no existeix, o el fil és d'una altra empresa: no enviïs res. Escriu a Notes `REVISAR fil` i avisa la persona.
- L'adreça del fil i la del Sheet no coincideixen: fes servir la del fil, i avisa la persona.
- L'empresa respon des d'una adreça diferent (un altre departament): és correcte respondre-hi, perquè és dins del fil.
