/**
 * Cosmic Research — Mail merge de patrocinis
 * Google Apps Script lligat al Google Sheet compartit.
 *
 * Cada persona de l'equip:
 *   1. Obre el Sheet amb el seu compte @cosmicresearch.org
 *   2. Menú "🚀 Cosmic Mailing" → envia NOMÉS les files on Responsable = el seu email
 *
 * Els SEGUIMENTS i les RESPOSTES no els fa aquest script: els fa el Claude de cada persona
 * amb el connector de Gmail (skill "cosmic-patrocinis"), fent servir la columna Thread ID.
 *
 * Pestanyes que fa servir (es creen amb "Configurar full"):
 *   Empreses       → una fila per empresa (clau = Domini)
 *   Plantilles     → Clau | Idioma | Assumpte | Cos (HTML amb {{placeholders}}) | Seguiment1 | Seguiment2
 *   Requeriments   → ID | Nom | Descripcio_ca | Descripcio_es | Descripcio_en
 *   Equip          → Email | Nom | Càrrec | Telèfon
 *   Config         → Clau | Valor
 *   Log            → registre de cada enviament
 * {{signatura_gmail}} → signatura del compte de Gmail o de la pestanya Equip.
 */

// ───────────────────────── Constants ─────────────────────────

const SHEET = {
  EMPRESES: 'Empreses',
  PLANTILLES: 'Plantilles',
  REQS: 'Requeriments',
  EQUIP: 'Equip',
  CONFIG: 'Config',
  LOG: 'Log',
};

const COLS_EMPRESES = [
  'ID', 'Empresa', 'Domini', 'País', 'Àmbit', 'Sector', 'Requeriments', 'Encaix',
  'Nom contacte', 'Càrrec contacte', 'Email', 'Tipus email', 'Font',
  'Responsable', 'Plantilla', 'Línia personalitzada',
  'Estat', 'Data enviament', 'Data seguiment 1', 'Data seguiment 2', 'Gmail ID', 'Thread ID', 'Notes',
];

const ESTAT = {
  PENDENT: 'Pendent',
  ENVIAT: 'Enviat',
  SEG1: 'Seguiment 1',
  SEG2: 'Seguiment 2',
  RESPOSTA: 'Resposta',
  EN_CONVERSA: 'En conversa',
  REBOT: 'Rebot',
  BAIXA: 'Baixa',
  ACORD: 'Acord',
  NO: 'No interessat',
  DESCARTAT: 'Descartat',
};

const CONFIG_DEFAULTS = [
  ['MIDA_LOT', 40, 'Correus màxims per clic d\'"Enviar lot"'],
  ['DIES_SEGUIMENT_1', 5, 'Dies sense resposta abans del 1r seguiment'],
  ['DIES_SEGUIMENT_2', 7, 'Dies després del 1r seguiment abans del 2n'],
  ['PAUSA_MIN_S', 2, 'Pausa mínima entre correus (s)'],
  ['PAUSA_MAX_S', 5, 'Pausa màxima entre correus (s). Amb lots de 40, no la pugis o el lot no acabarà en 5 min'],
  ['NOM_REMITENT_SUFIX', ' | Cosmic Research', 'S\'afegeix al nom de remitent'],
  ['EXIGIR_LINIA_PERSONALITZADA', 'SI', 'SI = no envia files sense línia personalitzada'],
  ['LIMIT_SETMANA_1', 40, 'Màxim diari els 5 primers dies d\'enviament (1 lot de 40)'],
  ['LIMIT_SETMANA_2', 120, 'Màxim diari a partir del 6è dia d\'enviament (3 lots de 40)'],
];

const MAX_EXECUTION_MS = 5 * 60 * 1000; // Apps Script talla a 6 min; parem abans

// ───────────────────────── Menú ─────────────────────────

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('🚀 Cosmic Mailing')
    .addItem('1 · Previsualitzar lot (crea esborranys a Gmail)', 'previsualitzarLot')
    .addItem('2 · Enviar lot', 'enviarLot')
    .addSeparator()
    .addItem('3 · Actualitzar respostes i rebots', 'actualitzarRespostes')
    .addSeparator()
    .addItem('Les meves estadístiques', 'mostrarEstadistiques')
    .addItem('Quants en puc enviar avui?', 'mostrarQuota')
    .addSeparator()
    .addItem('⚙️ Configurar full (només el primer cop)', 'configurarFull')
    .addToUi();
}

// ───────────────────────── Accions principals ─────────────────────────

function previsualitzarLot() { processarLot_(true); }
function enviarLot() {
  const ui = SpreadsheetApp.getUi();
  const files = filesPendents_();
  if (!files.length) { ui.alert('No tens cap fila "Pendent" llesta per enviar.'); return; }
  const q = quotaAvui_();
  if (q.restant <= 0) {
    ui.alert(`Ja has enviat els ${q.limit} correus d'avui (dia ${q.dia} de la rampa). Torna-hi demà.`);
    return;
  }
  const mida = Math.min(files.length, Number(cfg_('MIDA_LOT')), q.restant);
  const r = ui.alert(
    'Confirmar enviament',
    `S'enviaran ${mida} correus des de ${jo_()}.\n` +
    `Avui (dia ${q.dia} de la rampa): ${q.enviatsAvui} enviats de ${q.limit} permesos.\n\n` +
    `Primeres empreses: ${files.slice(0, 5).map(f => f.row['Empresa']).join(', ')}…\n\nContinuar?`,
    ui.ButtonSet.YES_NO);
  if (r === ui.Button.YES) processarLot_(false);
}

/**
 * @param {boolean} nomesEsborrany  true = crea esborranys a Gmail sense enviar
 */
function processarLot_(nomesEsborrany) {
  const t0 = Date.now();
  const lock = LockService.getUserLock();
  if (!lock.tryLock(5000)) { toast_('Ja hi ha un enviament en curs.'); return; }
  try {
    const sh = sheet_(SHEET.EMPRESES);
    const idx = headerIndex_(sh);
    const plantilles = carregarPlantilles_();
    const reqs = carregarRequeriments_();
    const remitent = carregarRemitent_();
    const jo = jo_();

    // Previsualitzar: 3 esborranys per revisar a Gmail, sense canviar cap Estat
    const mida = nomesEsborrany ? 3 : Math.min(Number(cfg_('MIDA_LOT')), quotaAvui_().restant);
    const files = filesPendents_().slice(0, mida);

    let ok = 0, saltades = 0;
    const errors = [];
    for (const f of files) {
      if (Date.now() - t0 > MAX_EXECUTION_MS) { errors.push('Temps esgotat: torna a clicar per continuar.'); break; }
      const r = f.row;
      const id = String(r['ID']).trim();
      try {
        const p = triarPlantilla_(plantilles, r);
        const vars = construirVariables_(r, p, reqs, remitent);
        const subject = omplirText_(p['Assumpte'], vars);
        const html = omplir_(p['Cos'], vars);
        const opts = { htmlBody: html, name: remitent.nom + cfg_('NOM_REMITENT_SUFIX') };

        if (nomesEsborrany) {
          GmailApp.createDraft(r['Email'], subject, htmlToText_(html), opts);
          ok++; continue;
        }

        // 1) Reclamar la fila (bloqueig de document): revalida i marca "Enviat" ABANS d'enviar,
        //    perquè un error o un tall d'execució no provoqui mai un segon enviament.
        const claim = reclamarFila_(sh, idx, id, jo, r['Email']);
        if (claim.skip) {
          if (claim.descartar) {
            setCell_(sh, claim.rowNum, idx, 'Estat', ESTAT.DESCARTAT);
            setCell_(sh, claim.rowNum, idx, 'Notes', append_(claim.row['Notes'], claim.skip));
            saltades++;
          }
          continue;
        }

        // 2) Enviar
        let msg;
        try {
          msg = GmailApp.createDraft(claim.row['Email'], subject, htmlToText_(html), opts).send();
        } catch (e) {
          const rn = trobarFilaPerId_(sh, idx, id);
          if (rn) {
            setCell_(sh, rn, idx, 'Estat', ESTAT.PENDENT);
            setCell_(sh, rn, idx, 'Data enviament', '');
          }
          throw e;
        }

        // 3) Registrar l'ID del missatge (es torna a buscar la fila per ID, per si s'ha reordenat)
        const rn = trobarFilaPerId_(sh, idx, id);
        if (rn) {
          setCell_(sh, rn, idx, 'Gmail ID', msg.getId());
          setCell_(sh, rn, idx, 'Thread ID', msg.getThread().getId());
        }
        SpreadsheetApp.flush();
        log_('enviat', r, subject);
        ok++;
        pausa_();
      } catch (e) {
        errors.push(`${r['Empresa']}: ${e.message}`);
        const rn = trobarFilaPerId_(sh, idx, id);
        if (rn) setCell_(sh, rn, idx, 'Notes', append_(r['Notes'], 'ERROR: ' + e.message));
        if (/limit|quota|too many|rate/i.test(e.message)) { errors.push('Límit d\'enviament de Gmail: atura\'t fins demà.'); break; }
      }
    }
    const verb = nomesEsborrany
      ? 'esborranys de prova creats a Gmail → Esborranys. Revisa\'ls i esborra\'ls; les files segueixen "Pendent"'
      : 'correus enviats';
    let msg = `${ok} ${verb}.`;
    if (saltades) msg += `\n${saltades} files descartades per domini duplicat.`;
    if (errors.length) msg += `\n\nIncidències:\n- ${errors.join('\n- ')}`;
    SpreadsheetApp.flush();
    SpreadsheetApp.getUi().alert(msg);
  } finally {
    lock.releaseLock();
  }
}

function filesPendents_() {
  const sh = sheet_(SHEET.EMPRESES);
  const data = sh.getDataRange().getValues();
  const head = data[0];
  const jo = jo_();
  const exigirLinia = String(cfg_('EXIGIR_LINIA_PERSONALITZADA')).toUpperCase() === 'SI';
  const out = [];
  for (let i = 1; i < data.length; i++) {
    const row = objecte_(head, data[i]);
    if (String(row['Responsable']).toLowerCase().trim() !== jo) continue;
    if (![ESTAT.PENDENT, ''].includes(String(row['Estat']).trim())) continue;
    if (!emailValid_(row['Email'])) continue;
    if (!String(row['ID']).trim()) continue;
    if (exigirLinia && !String(row['Línia personalitzada']).trim()) continue;
    out.push({ rowNum: i + 1, row });
  }
  // Prioritat: Encaix A abans que B abans que C
  out.sort((a, b) => String(a.row['Encaix'] || 'Z').localeCompare(String(b.row['Encaix'] || 'Z')));
  return out;
}

// ───────────────────────── Reclamar files (anti-duplicats) ─────────────────────────

const ESTATS_CONTACTAT = [ESTAT.ENVIAT, ESTAT.SEG1, ESTAT.SEG2, ESTAT.RESPOSTA, ESTAT.EN_CONVERSA,
  ESTAT.REBOT, ESTAT.BAIXA, ESTAT.ACORD, ESTAT.NO];

function trobarFilaPerId_(sh, idx, id) {
  if (!id) return null;
  const ids = sh.getRange(2, idx['ID'] + 1, Math.max(sh.getLastRow() - 1, 1), 1).getValues();
  const found = [];
  ids.forEach((v, i) => { if (String(v[0]).trim() === id) found.push(i + 2); });
  if (found.length > 1) throw new Error(`ID ${id} duplicat a les files ${found.join(', ')}`);
  return found[0] || null;
}

/**
 * Sota bloqueig de DOCUMENT (comú a tot l'equip): rellegeix la fila per ID, comprova que
 * segueix sent teva, Pendent i amb el mateix email, i que cap altra fila del mateix domini
 * ja s'hagi contactat o sigui anterior. Si tot és correcte, la marca Enviat + data i desbloqueja.
 */
function reclamarFila_(sh, idx, id, jo, emailEsperat) {
  const lock = LockService.getDocumentLock();
  lock.waitLock(30000);
  try {
    const data = sh.getDataRange().getValues();
    const head = data[0];
    let rowNum = null, row = null;
    for (let i = 1; i < data.length; i++) {
      if (String(data[i][idx['ID']]).trim() === id) {
        if (rowNum) return { skip: `ID ${id} duplicat` };
        rowNum = i + 1; row = objecte_(head, data[i]);
      }
    }
    if (!rowNum) return { skip: 'fila no trobada' };
    if (String(row['Responsable']).toLowerCase().trim() !== jo) return { skip: 'ja no és teva' };
    if (![ESTAT.PENDENT, ''].includes(String(row['Estat']).trim())) return { skip: 'ja no és Pendent' };
    if (String(row['Email']).trim().toLowerCase() !== String(emailEsperat).trim().toLowerCase()) {
      return { skip: 'l\'email ha canviat durant l\'enviament' };
    }
    const domini = normDomini_(row['Domini'] || String(row['Email']).split('@')[1]);
    for (let i = 1; i < data.length; i++) {
      if (i + 1 === rowNum) continue;
      const o = objecte_(head, data[i]);
      if (normDomini_(o['Domini'] || String(o['Email'] || '').split('@')[1]) !== domini) continue;
      const estat = String(o['Estat']).trim();
      if (ESTATS_CONTACTAT.includes(estat) || o['Data enviament']) {
        return { skip: `Domini ja contactat (fila ${i + 1})`, descartar: true, rowNum, row };
      }
      if (estat !== ESTAT.DESCARTAT && i + 1 < rowNum) {
        return { skip: `Domini duplicat amb la fila ${i + 1}, que té prioritat`, descartar: true, rowNum, row };
      }
    }
    setCell_(sh, rowNum, idx, 'Estat', ESTAT.ENVIAT);
    setCell_(sh, rowNum, idx, 'Data enviament', new Date());
    SpreadsheetApp.flush();
    return { rowNum, row };
  } finally {
    lock.releaseLock();
  }
}

function normDomini_(d) {
  return String(d || '').toLowerCase().trim().replace(/^https?:\/\//, '').replace(/^www\./, '').replace(/\/.*$/, '');
}

// ───────────────────────── Respostes i rebots ─────────────────────────

function actualitzarRespostes() {
  const n = actualitzarRespostes_(Date.now());
  let msg = `Actualitzat. ${n.resp} respostes noves, ${n.rebots} rebots, ${n.baixes} baixes.`;
  if (!n.complet) msg += '\nNo ha donat temps a revisar-ho tot: torna a clicar.';
  SpreadsheetApp.getUi().alert(msg);
}

/** Retorna {resp, rebots, baixes, complet}. Respecta el límit de temps des de t0. */
function actualitzarRespostes_(t0) {
  const sh = sheet_(SHEET.EMPRESES);
  const idx = headerIndex_(sh);
  const data = sh.getDataRange().getValues();
  const head = data[0];
  const jo = jo_();
  const actius = [ESTAT.ENVIAT, ESTAT.SEG1, ESTAT.SEG2, ESTAT.EN_CONVERSA];
  const n = { resp: 0, rebots: 0, baixes: 0, complet: true };
  const meves = [];
  for (let i = 1; i < data.length; i++) {
    const r = objecte_(head, data[i]);
    if (String(r['Responsable']).toLowerCase().trim() !== jo) continue;
    if (!actius.includes(String(r['Estat']).trim())) continue;
    meves.push({ i, r });
  }
  if (!meves.length) return n;

  // Rebots que Gmail posa fora del fil: només notificacions de FALLADA definitiva
  const rebotats = rebotsDefinitius_(new Set(meves.map(m => String(m.r['Email']).toLowerCase().trim())), t0);
  if (rebotats === null) { n.complet = false; return n; }

  for (const { r } of meves) {
    if (Date.now() - t0 > MAX_EXECUTION_MS * 0.6) { n.complet = false; break; }
    const email = String(r['Email']).toLowerCase().trim();
    const id = String(r['ID']).trim();
    let nouEstat = null;
    if (rebotats.has(email)) nouEstat = ESTAT.REBOT;
    else if (r['Gmail ID']) {
      let thread;
      try { thread = GmailApp.getMessageById(String(r['Gmail ID'])).getThread(); } catch (e) { continue; }
      const externs = missatgesExterns_(thread, jo);
      if (!externs.length) continue;
      if (externs.some(m => esRebot_(m))) nouEstat = ESTAT.REBOT;
      else {
        const humans = externs.filter(m => !esAutoresposta_(m));
        if (!humans.length) continue;
        // En conversa: només si l'últim missatge del fil és de l'empresa (encara no li hem contestat)
        const tots = thread.getMessages().filter(m => !m.isDraft());
        if (String(r['Estat']).trim() === ESTAT.EN_CONVERSA && adreca_(tots[tots.length - 1].getFrom()) === jo) continue;
        const nou = humans.map(m => textNou_(m.getPlainBody())).join('\n');
        nouEstat = /\b(baixa|baja|unsubscribe|remove me|stop emailing|no (?:m[aáé]s|more) (?:correos?|correus?|e-?mails?|mails?)|no (?:nos|ens|us) (?:escrib|escriv|contact)|(?:don'?t|do not) (?:write|contact|e-?mail))/i.test(nou)
          ? ESTAT.BAIXA : ESTAT.RESPOSTA;
      }
    }
    if (!nouEstat) continue;
    const rn = trobarFilaPerId_(sh, idx, id);
    if (!rn) continue;
    setCell_(sh, rn, idx, 'Estat', nouEstat);
    if (nouEstat === ESTAT.REBOT) n.rebots++;
    else if (nouEstat === ESTAT.BAIXA) n.baixes++;
    else n.resp++;
  }
  SpreadsheetApp.flush();
  return n;
}

/** Adreces (d'entre `candidats`) amb notificació de fallada definitiva. null si s'esgota el temps. */
function rebotsDefinitius_(candidats, t0) {
  const out = new Set();
  const q = 'from:(mailer-daemon OR postmaster) newer_than:45d';
  for (let start = 0; ; start += 100) {
    if (Date.now() - t0 > MAX_EXECUTION_MS * 0.3) return null;
    const threads = GmailApp.search(q, start, 100);
    threads.forEach(t => t.getMessages().forEach(m => {
      if (!esRebot_(m)) return;
      const body = m.getPlainBody();
      const finals = [];
      // DSN estàndard (RFC 3464): Final-Recipient: rfc822; x@y.com + Action: failed
      const re = /(?:Final|Original)-Recipient:\s*rfc822;\s*<?([^\s>]+)>?/gi;
      let mm;
      while ((mm = re.exec(body))) finals.push(mm[1].toLowerCase());
      // Gmail: "Your message wasn't delivered to x@y.com"
      const g = body.match(/(?:wasn't delivered to|no se ha entregado (?:el mensaje )?a|could not be delivered to)\s+<?([^\s>]+@[^\s>]+?)>?[\s.,]/i);
      if (g) finals.push(g[1].toLowerCase());
      finals.forEach(e => { if (candidats.has(e)) out.add(e); });
    }));
    if (threads.length < 100) break;
  }
  return out;
}

function esRebot_(m) {
  if (!/mailer-daemon|postmaster/i.test(m.getFrom())) return false;
  const s = (m.getSubject() + ' ' + m.getPlainBody().slice(0, 1500)).toLowerCase();
  if (/delay|delayed|retrasad|will retry|seguirá intentando|warning/.test(s) && !/action:\s*failed/.test(s)) return false;
  return /action:\s*failed|failure|undeliverable|not delivered|wasn't delivered|no se ha entregado|address not found|no s'ha lliurat|5\.\d\.\d/.test(s);
}

function esAutoresposta_(m) {
  const auto = m.getHeader('Auto-Submitted');
  if (auto && !/^no$/i.test(auto.trim())) return true;
  if (m.getHeader('X-Autoreply') || m.getHeader('X-Autorespond')) return true;
  return /out of office|fuera de la oficina|fora de l'oficina|automatic reply|respuesta autom|resposta autom|auto[- ]?reply|absence|vacaciones/i
    .test(m.getSubject());
}

function missatgesExterns_(thread, jo) {
  return thread.getMessages().filter(m => !m.isDraft() && adreca_(m.getFrom()) !== jo);
}

/** Text escrit de nou en una resposta, sense la part citada. */
function textNou_(body) {
  const lines = String(body).split(/\r?\n/);
  const out = [];
  for (const l of lines) {
    if (/^\s*>/.test(l)) break;
    if (/^(On|El|Le|Am)\s.+(wrote|escribió|va escriure|a écrit|schrieb):?\s*$/i.test(l.trim())) break;
    if (/^-{2,}\s*(Original Message|Mensaje original|Missatge original)/i.test(l.trim())) break;
    if (/^(From|De):\s/i.test(l.trim())) break;
    out.push(l);
  }
  return out.join('\n');
}

function adreca_(from) {
  const m = String(from).match(/<([^>]+)>/);
  return (m ? m[1] : String(from)).trim().toLowerCase();
}

// ───────────────────────── Plantilles i variables ─────────────────────────

function carregarPlantilles_() {
  const rows = taula_(SHEET.PLANTILLES);
  const map = {};
  rows.forEach(r => { if (r['Clau']) map[String(r['Clau']).trim()] = r; });
  if (!map['default']) throw new Error('Falta la plantilla amb Clau "default" a la pestanya Plantilles');
  return map;
}

function triarPlantilla_(plantilles, r) {
  const clau = String(r['Plantilla'] || '').trim();
  if (clau && plantilles[clau]) return plantilles[clau];
  if (clau) throw new Error(`Plantilla "${clau}" no existeix`);
  return plantilles['default'];
}

function carregarRequeriments_() {
  const map = {};
  taula_(SHEET.REQS).forEach(r => { if (r['ID']) map[String(r['ID']).trim()] = r; });
  return map;
}

function carregarRemitent_() {
  const jo = jo_();
  const r = taula_(SHEET.EQUIP).find(x => String(x['Email']).toLowerCase().trim() === jo);
  if (!r) throw new Error(`El teu email (${jo}) no és a la pestanya Equip`);
  return { nom: r['Nom'], carrec: r['Càrrec'], telefon: r['Telèfon'], email: jo };
}

let SIGNATURA_GMAIL_CACHE = null;
function signaturaGmail_(remitent) {
  if (SIGNATURA_GMAIL_CACHE !== null) return SIGNATURA_GMAIL_CACHE;
  let signatura = '';
  try {
    const adreces = Gmail.Users.Settings.SendAs.list('me').sendAs || [];
    const jo = jo_();
    const adreca = adreces.find(a => String(a.sendAsEmail).toLowerCase() === jo)
      || adreces.find(a => a.isDefault) || adreces.find(a => a.isPrimary);
    signatura = (adreca?.signature || '').replace(/[\r\n]/g, '');
  } catch (e) {
    console.warn(`No s'ha pogut llegir la signatura de Gmail: ${e.message}`);
  }
  if (!signatura.trim()) {
    console.warn('Signatura de Gmail buida: faig servir la de la pestanya Equip.');
    const telefon = String(remitent.telefon ?? '').trim();
    signatura = `${escapeHtml_(remitent.nom ?? '')}<br>${escapeHtml_(remitent.carrec ?? '')} · Cosmic Research`;
    if (telefon) signatura += `<br>${escapeHtml_(telefon)}`;
    signatura = signatura.replace(/[\r\n]/g, '');
  }
  SIGNATURA_GMAIL_CACHE = signatura;
  return signatura;
}

function construirVariables_(r, plantilla, reqs, remitent) {
  const idioma = String(plantilla['Idioma'] || 'es').toLowerCase();
  const ids = String(r['Requeriments'] || '').split(/[,;\s]+/).map(s => s.trim()).filter(Boolean);
  const items = ids.map(id => {
    const q = reqs[id];
    if (!q) throw new Error(`Requeriment ${id} no existeix a la pestanya Requeriments`);
    return q['Descripcio_' + idioma] || q['Descripcio_es'] || q['Nom'];
  });
  const nom = String(r['Nom contacte'] || '').trim();
  const salutacio = {
    ca: nom ? `Benvolgut/da ${nom},` : `Benvolgut equip de ${r['Empresa']},`,
    es: nom ? `Estimado/a ${nom}:` : `Estimado equipo de ${r['Empresa']}:`,
    en: nom ? `Dear ${nom},` : `Dear ${r['Empresa']} team,`,
  }[idioma] || `Hola,`;

  const vars = {};
  Object.keys(r).forEach(k => { vars[k] = r[k]; });
  Object.assign(vars, {
    salutacio: salutacio,
    llista_requeriments: items.length ? '<ul>' + items.map(t => `<li>${escapeHtml_(t)}</li>`).join('') + '</ul>' : '',
    remitent_nom: remitent.nom,
    remitent_carrec: remitent.carrec,
    remitent_telefon: remitent.telefon,
    remitent_email: remitent.email,
  });
  const marcaSignatura = /\{\{\s*signatura_gmail\s*\}\}/;
  if (marcaSignatura.test(plantilla['Cos']) || marcaSignatura.test(plantilla['Assumpte'])) {
    vars.signatura_gmail = signaturaGmail_(remitent);
  }
  return vars;
}

/** Substitueix {{Clau}} per vars[Clau]. Llença error si en queda alguna sense omplir. */
function omplir_(text, vars) {
  const out = String(text || '').replace(/\{\{\s*([^}]+?)\s*\}\}/g, (m, k) => {
    if (!(k in vars)) throw new Error(`Placeholder desconegut: {{${k}}}`);
    const v = vars[k];
    if (k === 'llista_requeriments' || k === 'signatura_gmail') return v;
    return escapeHtml_(v instanceof Date ? v.toLocaleDateString() : String(v ?? ''));
  });
  return out.replace(/\n/g, '<br>').replace(/<br>(<ul>)/g, '$1').replace(/(<\/ul>)<br>/g, '$1');
}

/** Igual que omplir_ però per a text pla (assumpte): sense HTML. */
function omplirText_(text, vars) {
  return String(text || '').replace(/\{\{\s*([^}]+?)\s*\}\}/g, (m, k) => {
    if (!(k in vars)) throw new Error(`Placeholder desconegut: {{${k}}}`);
    if (k === 'signatura_gmail') return htmlToText_(vars[k]);
    return String(vars[k] ?? '');
  }).replace(/[\r\n]+/g, ' ').trim();
}

// ───────────────────────── Rampa d'escalfament ─────────────────────────

/**
 * Límit diari per persona segons quants DIES ha enviat abans (no dies naturals:
 * els caps de setmana o dies sense enviar no compten).
 *   dies 1-5 (setmana 1): LIMIT_SETMANA_1  → 40 (1 lot)
 *   dia 6 en endavant:    LIMIT_SETMANA_2  → 120 (3 lots de 40)
 */
function limitRampa_(diaIdx) { // diaIdx = dies d'enviament anteriors (0 = primer dia)
  return diaIdx < 5 ? Number(cfg_('LIMIT_SETMANA_1')) : Number(cfg_('LIMIT_SETMANA_2'));
}

function quotaAvui_() {
  const jo = jo_();
  const tz = Session.getScriptTimeZone();
  const avui = Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd');
  const dies = new Set();
  let enviatsAvui = 0;
  taula_(SHEET.LOG).forEach(r => {
    if (String(r['Usuari']).toLowerCase().trim() !== jo || r['Acció'] !== 'enviat') return;
    if (!(r['Data'] instanceof Date)) return;
    const d = Utilities.formatDate(r['Data'], tz, 'yyyy-MM-dd');
    if (d === avui) enviatsAvui++; else if (d < avui) dies.add(d);
  });
  const limit = limitRampa_(dies.size);
  return { dia: dies.size + 1, limit, enviatsAvui, restant: Math.max(0, limit - enviatsAvui) };
}

// ───────────────────────── Estadístiques ─────────────────────────

function mostrarEstadistiques() {
  const jo = jo_();
  const rows = taula_(SHEET.EMPRESES).filter(r => String(r['Responsable']).toLowerCase().trim() === jo);
  const c = {};
  rows.forEach(r => { const e = r['Estat'] || ESTAT.PENDENT; c[e] = (c[e] || 0) + 1; });
  const enviats = rows.filter(r => r['Data enviament']).length;
  const resp = (c[ESTAT.RESPOSTA] || 0) + (c[ESTAT.EN_CONVERSA] || 0) + (c[ESTAT.ACORD] || 0) + (c[ESTAT.NO] || 0);
  const taxa = enviats ? (100 * resp / enviats).toFixed(1) : '0';
  SpreadsheetApp.getUi().alert(
    `${jo}\n\nFiles assignades: ${rows.length}\n` +
    Object.entries(c).map(([k, v]) => `${k}: ${v}`).join('\n') +
    `\n\nTaxa de resposta: ${taxa}%`);
}

function mostrarQuota() {
  const q = quotaAvui_();
  SpreadsheetApp.getUi().alert(
    `Dia ${q.dia} de la rampa d'escalfament.\n` +
    `Avui: ${q.enviatsAvui} enviats de ${q.limit} permesos → en queden ${q.restant}.\n` +
    `Demà el límit serà ${limitRampa_(q.dia)}.\n\n` +
    `(Quota tècnica d'Apps Script: ${MailApp.getRemainingDailyQuota()} destinataris.)`);
}

// ───────────────────────── Configuració inicial ─────────────────────────

function configurarFull() {
  const ss = SpreadsheetApp.getActive();
  const ensure = (name, headers) => {
    let sh = ss.getSheetByName(name);
    if (!sh) sh = ss.insertSheet(name);
    if (sh.getLastRow() === 0) {
      sh.getRange(1, 1, 1, headers.length).setValues([headers]).setFontWeight('bold');
      sh.setFrozenRows(1);
    }
    return sh;
  };

  const emp = ensure(SHEET.EMPRESES, COLS_EMPRESES);
  const idx = headerIndex_(emp);
  const estatRule = SpreadsheetApp.newDataValidation().requireValueInList(Object.values(ESTAT), true).build();
  emp.getRange(2, idx['Estat'] + 1, emp.getMaxRows() - 1, 1).setDataValidation(estatRule);
  emp.getRange(2, idx['Encaix'] + 1, emp.getMaxRows() - 1, 1)
    .setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['A', 'B', 'C'], true).build());
  emp.getRange(2, idx['Àmbit'] + 1, emp.getMaxRows() - 1, 1)
    .setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['Nacional', 'Global'], true).build());
  emp.getRange(2, idx['Tipus email'] + 1, emp.getMaxRows() - 1, 1)
    .setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(['Genèric', 'Personal', 'Formulari'], true).build());

  // Colors per estat
  const colors = {
    [ESTAT.ENVIAT]: '#dbeafe', [ESTAT.SEG1]: '#e0e7ff', [ESTAT.SEG2]: '#ede9fe',
    [ESTAT.RESPOSTA]: '#fef3c7', [ESTAT.EN_CONVERSA]: '#fde68a', [ESTAT.ACORD]: '#bbf7d0', [ESTAT.REBOT]: '#fecaca',
    [ESTAT.BAIXA]: '#e5e7eb', [ESTAT.NO]: '#e5e7eb', [ESTAT.DESCARTAT]: '#f3f4f6',
  };
  const rangeAll = emp.getRange(2, 1, emp.getMaxRows() - 1, COLS_EMPRESES.length);
  const colLetter = columnLetter_(idx['Estat'] + 1);
  emp.setConditionalFormatRules(Object.entries(colors).map(([e, c]) =>
    SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied(`=$${colLetter}2="${e}"`).setBackground(c).setRanges([rangeAll]).build()));

  ensure(SHEET.PLANTILLES, ['Clau', 'Idioma', 'Assumpte', 'Cos', 'Seguiment1', 'Seguiment2']);
  ensure(SHEET.REQS, ['ID', 'Nom', 'Tipus', 'Quantitat', 'Valor estimat (€)', 'Descripcio_ca', 'Descripcio_es', 'Descripcio_en']);
  ensure(SHEET.EQUIP, ['Email', 'Nom', 'Càrrec', 'Telèfon']);
  const conf = ensure(SHEET.CONFIG, ['Clau', 'Valor', 'Descripció']);
  if (conf.getLastRow() === 1) conf.getRange(2, 1, CONFIG_DEFAULTS.length, 3).setValues(CONFIG_DEFAULTS);
  ensure(SHEET.LOG, ['Data', 'Usuari', 'Acció', 'Empresa', 'Email', 'Assumpte']);

  SpreadsheetApp.getUi().alert('Full configurat. Omple Plantilles (cal una fila amb Clau "default"), Requeriments i Equip.');
}

// ───────────────────────── Utilitats ─────────────────────────

function jo_() {
  const e = Session.getActiveUser().getEmail() || Session.getEffectiveUser().getEmail();
  if (!e) throw new Error('No puc identificar el teu compte de Google');
  return e.toLowerCase().trim();
}
function sheet_(name) {
  const sh = SpreadsheetApp.getActive().getSheetByName(name);
  if (!sh) throw new Error(`Falta la pestanya "${name}". Executa "Configurar full".`);
  return sh;
}
function headerIndex_(sh) {
  const head = sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0];
  const idx = {};
  head.forEach((h, i) => { idx[String(h).trim()] = i; });
  return idx;
}
function objecte_(head, values) {
  const o = {};
  head.forEach((h, i) => { o[String(h).trim()] = values[i]; });
  return o;
}
function taula_(name) {
  const v = sheet_(name).getDataRange().getValues();
  return v.slice(1).filter(r => r.some(x => x !== '')).map(r => objecte_(v[0], r));
}
function setCell_(sh, rowNum, idx, col, value) {
  if (!(col in idx)) throw new Error(`Falta la columna "${col}"`);
  sh.getRange(rowNum, idx[col] + 1).setValue(value);
}
let CFG_CACHE = null;
function cfg_(k) {
  if (!CFG_CACHE) {
    CFG_CACHE = {};
    CONFIG_DEFAULTS.forEach(([key, val]) => { CFG_CACHE[key] = val; });
    const sh = SpreadsheetApp.getActive().getSheetByName(SHEET.CONFIG);
    if (sh) sh.getDataRange().getValues().slice(1).forEach(r => { if (r[0] !== '') CFG_CACHE[r[0]] = r[1]; });
  }
  return CFG_CACHE[k];
}
function emailValid_(e) {
  const s = String(e || '').trim().toLowerCase();
  return /^[^\s@,;<>]+@[^\s@,;<>]+\.[a-z]{2,}$/.test(s) && !/^(no-?reply|donotreply|mailer-daemon)@/.test(s);
}
function diesDes_(d) {
  if (!(d instanceof Date)) return -1;
  return (Date.now() - d.getTime()) / 86400000;
}
function pausa_() {
  const min = Number(cfg_('PAUSA_MIN_S')), max = Number(cfg_('PAUSA_MAX_S'));
  Utilities.sleep(1000 * (min + Math.random() * (max - min)));
}
function log_(accio, r, subject) {
  sheet_(SHEET.LOG).appendRow([new Date(), jo_(), accio, r['Empresa'], r['Email'], subject]);
}
function append_(prev, txt) { return prev ? `${prev} | ${txt}` : txt; }
function toast_(m) { SpreadsheetApp.getActive().toast(m, 'Cosmic Mailing', 5); }
function escapeHtml_(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}
function htmlToText_(html) {
  return String(html)
    .replace(/<br\s*\/?>/gi, '\n').replace(/<\/p>/gi, '\n\n').replace(/<ul>/gi, '\n').replace(/<li>/gi, ' - ').replace(/<\/li>/gi, '\n')
    .replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"')
    .replace(/\n{3,}/g, '\n\n').trim();
}
function columnLetter_(n) {
  let s = '';
  while (n > 0) { const m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = Math.floor((n - 1) / 26); }
  return s;
}
