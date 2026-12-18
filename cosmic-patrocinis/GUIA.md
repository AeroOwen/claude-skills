# Guia de la campanya de patrocinis

Claude ho fa tot: prepara els correus, els envia des del vostre Gmail @cosmicresearch.org (amb la vostra signatura de Gmail), fa els seguiments, detecta respostes i rebots, i us redacta les contestacions. Vosaltres només decidiu què s'envia i ho aproveu. No hi ha cap script ni cap menú.

## 1. Posar-s'hi (cada persona, 3 min)

1. Obriu amb el compte @cosmicresearch.org el Sheet [Patrocinis Cosmic Research](https://docs.google.com/spreadsheets/d/1mmCs6-k8gYYdKaElJsIIoLhbBalIhNQfHGgxnNKbg9U/edit) (carpeta *Administració i marketing → Dept Sponsors → Claudia*; tothom de Cosmic el pot editar).
2. A claude.ai: *Plugins* a la barra lateral (claude.ai/plugins) → *Add* → *Upload plugin*. Si encara surt *Customize*: *Customize → Skills* (claude.ai/customize/skills) → *+* → *Create skill* → *Upload a skill*. Cal tenir activat *Settings → Capabilities → Code execution and file creation* → `cosmic-patrocinis.zip`.
3. A *Settings → Connectors*, activeu **Gmail** i **Google Sheets** amb el compte @cosmicresearch.org.
4. Configureu la signatura a Gmail (*Configuració → Mostra tota la configuració → General → Signatura*). Claude l'afegeix a tots els correus.

Claude sap qui sou pel vostre Gmail: no cal que li digueu el nom ni l'email.

## 2. Abans del primer enviament (el coordinador, un cop)

Les plantilles (pestanya Plantilles) ja estan escrites, a partir del document "Plantilla Correos" de l'equip. N'hi ha dos models: el del **coet** (claus `default`, `ca`, `en`: aviònica, segment aeri, logística, simulacions) i el del **motor** (claus `motor`, `motor_ca`, `motor_en`: propulsió). Claude tria el model a la columna `Plantilla` de cada empresa. Si alguna dada canvia (nombre de coets, dates), actualitzeu-la al Sheet o demaneu-ho a Claude.

## 3. Què demanar a Claude

| Què | Què escriure |
|---|---|
| Preparar un lot | "Prepara'm el següent lot de patrocinis" (o "…de sensors") |
| Enviar-lo | "Envia el lot" → us ensenya la taula i un correu de mostra, i envia quan dieu "sí" |
| Seguiments | "Fes els seguiments que toquin" |
| Respostes | "Mira si han respost i prepara les respostes" |
| Informe | "Com va la campanya?" |
| Importar empreses o requisits nous | "Importa aquests documents al Sheet de patrocinis" (adjunteu-los) |

**Límit d'enviament:** 40 correus al dia durant els vostres 5 primers dies d'enviament, i 120 al dia després. Claude ho compta sol. Feu una conversa nova cada 30-40 correus.

## 4. Estats

`Pendent → Enviat → Seguiment 1 → Seguiment 2`, i en qualsevol moment poden passar a `Resposta` / `Rebot` / `Baixa`.
Quan una empresa respon: `Resposta` → (Claude contesta) → `En conversa` → `Acord` / `No interessat`.
La pestanya **Resum** mostra els comptadors per persona i per requeriment.

## 5. Avisos legals mínims (RGPD/LSSI)

- Prioritzeu les adreces genèriques (`info@`, `patrocinio@`, `rsc@`, `marketing@`).
- La plantilla inclou una línia per donar-se de baixa. Una fila marcada `Baixa` no es torna a contactar mai.
- La columna `Font` diu d'on surt cada contacte.
