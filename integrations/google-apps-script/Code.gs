/**
 * VOYAVEO – Back-office gratuit (Google Sheets + Apps Script)
 * Articles du blog, demandes clients, newsletter, mesure d'audience et commissions Travelpayouts.
 * À coller dans Google Sheets > Extensions > Apps Script. Voir LISEZMOI.md dans ce dossier.
 *
 * Réglages (Paramètres du projet > Propriétés du script) :
 *   ADMIN_KEY     = une phrase secrète longue, 16 caractères au moins (connexion au tableau de bord)
 *   DEPLOY_HOOK   = l'adresse « Deploy hook » de Cloudflare Pages (bouton « Mettre en ligne » et publication programmée)
 *   TP_TOKEN      = votre jeton API Travelpayouts (facultatif : commissions dans le tableau de bord)
 *   NOTIFY_EMAIL  = votre e-mail pour être prévenu à chaque demande (facultatif)
 * Après chaque modification de ce fichier : Déployer > Gérer les déploiements > Modifier > Nouvelle version.
 */
const SHEET = 'Demandes';
const HEAD = ['id', 'date', 'statut', 'note', 'nom', 'telephone', 'email', 'destination', 'date_depart', 'nuits',
  'voyageurs', 'budget', 'services', 'message', 'lang', 'page', 'maj'];
const STATUTS = ['nouveau', 'en_cours', 'reserve', 'perdu'];
const ART = 'Articles';
const ART_HEAD = ['slug', 'lang', 'statut', 'date', 'title', 'seo_title', 'description', 'category', 'image',
  'cta_partner', 'cta_route', 'cta_city', 'cta_act', 'cta_label', 'body', 'maj'];
const LANGS = ['fr', 'ar', 'en', 'es'];
const CATS = ['cruise', 'destination', 'flights', 'hotels', 'tips'];
const MES = 'Mesures';
const MES_HEAD = ['date', 'type', 'page', 'lang', 'partner', 'item', 'source', 'device'];
const TYPES = ['view', 'click', 'search', 'lead', 'newsletter'];

function ss_() { return SpreadsheetApp.getActiveSpreadsheet(); }
function sheet_() {
  let sh = ss_().getSheetByName(SHEET);
  if (!sh) { sh = ss_().insertSheet(SHEET); sh.appendRow(HEAD); sh.setFrozenRows(1); }
  return sh;
}
// Onglet en « texte brut » : Sheets ne transforme pas les dates ni les nombres
function textSheet_(name, head) {
  let sh = ss_().getSheetByName(name);
  if (!sh) { sh = ss_().insertSheet(name); sh.getRange('A:Z').setNumberFormat('@'); sh.appendRow(head); sh.setFrozenRows(1); }
  return sh;
}
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
// Empêche qu'un texte soit interprété comme une formule dans Sheets
function clean_(v, max) { return String(v == null ? '' : v).slice(0, max || 1000).replace(/^[=+\-@]/, "'$&"); }
function str_(v) { return v instanceof Date ? v.toISOString() : String(v == null ? '' : v); }
function day_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd');
  return String(v || '').slice(0, 10);
}
function rows_(sh) {
  const v = sh.getDataRange().getValues(), head = v.shift().map(String);
  return { head: head, list: v.map((r, i) => { const o = { _row: i + 2 }; head.forEach((k, j) => { o[k] = r[j]; }); return o; }) };
}

/* ---------- Lecture publique : articles publiés (lus par le site au moment de sa construction) ---------- */
function doGet(e) {
  const a = (e && e.parameter && e.parameter.action) || '';
  if (a === 'articles') return out_({ ok: true, articles: publicArticles_() });
  if (a === 'image') return out_(imageGet_(String(e.parameter.id || '')));
  return out_({ ok: true, service: 'voyagy' });
}
function publicArticles_() {
  const sh = ss_().getSheetByName(ART);
  if (!sh) return [];
  return rows_(sh).list.filter(r => r.statut === 'publie' && r.slug && r.title).map(r => {
    const o = {}; ART_HEAD.forEach(k => { o[k] = k === 'date' ? day_(r[k]) : str_(r[k]); }); return o;
  });
}

// Sécurité de la clé : 16 caractères minimum, comparaison à temps constant,
// et blocage de 15 minutes après 10 clés fausses (protège contre les essais en série).
const MAX_ESSAIS = 10, BLOCAGE_S = 900;
function same_(a, b) {
  a = String(a || ''); b = String(b || '');
  let diff = a.length ^ b.length;
  for (let i = 0; i < Math.max(a.length, b.length); i++) diff |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0);
  return diff === 0;
}
function auth_(d, props) {
  const K = props.getProperty('ADMIN_KEY') || '';
  if (K.length < 16) return 'cle_courte';
  const cache = CacheService.getScriptCache(), n = Number(cache.get('essais') || 0);
  if (n >= MAX_ESSAIS) return 'bloque';
  if (same_(d.key, K)) return 'ok';
  cache.put('essais', String(n + 1), BLOCAGE_S);
  return 'cle';
}

function doPost(e) {
  let d;
  try { d = JSON.parse(e.postData.contents); } catch (x) { return out_({ ok: false, error: 'json' }); }
  const props = PropertiesService.getScriptProperties();

  // ----- Public : mesure d'audience anonyme (aucun cookie, aucune donnée personnelle)
  if (d.action === 'track') {
    const ev = Array.isArray(d.e) ? d.e.slice(0, 5) : [];
    const ok = ev.filter(x => x && TYPES.indexOf(x.t) >= 0);
    if (!ok.length) return out_({ ok: false, error: 'champs' });
    const sh = textSheet_(MES, MES_HEAD), now = new Date().toISOString();
    ok.forEach(x => sh.appendRow([now, x.t, clean_(x.p, 120), clean_(x.l, 2), clean_(x.pa, 40), clean_(x.it, 60), clean_(x.s, 60), x.d === 'm' ? 'mobile' : 'ordinateur']));
    return out_({ ok: true });
  }

  // ----- Public : statistiques Travelpayouts (lecture seule, clé exigée)
  if (d.action === 'stats') {
    const st = auth_(d, props);
    if (st !== 'ok') return out_({ ok: false, error: st });
    const token = props.getProperty('TP_TOKEN');
    if (!token) return out_({ ok: false, error: 'tp_absent' });
    try { return out_(tpStats_(token, [7, 30, 90].indexOf(d.days) < 0 ? 30 : d.days)); }
    catch (x) { return out_({ ok: false, error: x.message === 'tp_401' ? 'tp_jeton' : x.message === 'tp_429' ? 'tp_limite' : 'tp_erreur' }); }
  }

  // ----- Administration (clé exigée) : analyse, articles, mise en ligne
  const PUBLIC = ['newsletter', 'create'];
  const st = PUBLIC.indexOf(d.action) >= 0 ? 'public' : auth_(d, props), admin = st === 'ok';
  if (d.action === 'analytics') {
    if (!admin) return out_({ ok: false, error: st });
    return out_(analytics_([7, 30, 90].indexOf(d.days) < 0 ? 30 : d.days, props));
  }
  if (d.action === 'publish') {
    if (!admin) return out_({ ok: false, error: st });
    return out_(rebuild_(props));
  }

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    if (d.action === 'newsletter') {                 // lettre Voyaveo : onglet « Newsletter », une ligne par adresse
      const email = String(d.email || '').trim().toLowerCase();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 200 || d.consentement !== 'oui') return out_({ ok: false, error: 'champs' });
      let nl = ss_().getSheetByName('Newsletter');
      if (!nl) { nl = ss_().insertSheet('Newsletter'); nl.appendRow(['date', 'email', 'lang', 'page', 'consentement']); nl.setFrozenRows(1); }
      const known = nl.getLastRow() > 1 && nl.getRange(2, 2, nl.getLastRow() - 1, 1).getValues().some(r => String(r[0]).toLowerCase() === email);
      if (!known) nl.appendRow([new Date().toISOString(), clean_(email, 200), clean_(d.lang, 5), clean_(d.page, 120), 'oui']);
      return out_({ ok: true });
    }
    if (d.action === 'create') {                     // demande « Planifier mon voyage »
      if (!d.nom || !d.telephone || !d.destination || d.consentement !== 'oui') return out_({ ok: false, error: 'champs' });
      const sh = sheet_();
      const row = { id: Utilities.getUuid(), date: new Date().toISOString(), statut: 'nouveau', note: '', maj: '' };
      sh.appendRow(HEAD.map(h => (h in row) ? row[h] : clean_(d[h], h === 'message' ? 2000 : 200)));
      const mail = props.getProperty('NOTIFY_EMAIL');
      if (mail) MailApp.sendEmail(mail, 'Nouvelle demande Voyaveo : ' + clean_(d.destination, 80),
        'Nom : ' + d.nom + '\nTéléphone : ' + d.telephone + '\nE-mail : ' + (d.email || '') + '\nDestination : ' + d.destination +
        '\nBudget : ' + (d.budget || '') + '\nMessage : ' + (d.message || '') + '\n\nOuvrez le tableau de bord pour suivre cette demande.');
      return out_({ ok: true });
    }
    if (!admin) return out_({ ok: false, error: st });

    // ----- Articles
    if (d.action === 'articles_list') return out_({ ok: true, articles: rows_(textSheet_(ART, ART_HEAD)).list.map(r => {
      const o = {}; ART_HEAD.forEach(k => { o[k] = k === 'date' ? day_(r[k]) : str_(r[k]); }); return o; }) });
    if (d.action === 'article_save') return out_(articleSave_(d));
    if (d.action === 'article_delete') {
      const sh = textSheet_(ART, ART_HEAD), list = rows_(sh).list.filter(r => r.slug === d.slug);
      if (list[0]) imageTrash_(list[0].image);
      list.reverse().forEach(r => sh.deleteRow(r._row));
      return out_({ ok: true, deleted: list.length });
    }

    // ----- Demandes clients
    const sh = sheet_();
    const values = sh.getDataRange().getValues(), head = values.shift();
    if (d.action === 'list') {
      return out_({ ok: true, leads: values.map(r => Object.fromEntries(head.map((k, i) => [k, r[i] instanceof Date ? r[i].toISOString() : r[i]]))) });
    }
    const idx = values.findIndex(r => String(r[0]) === String(d.id));
    if (idx < 0) return out_({ ok: false, error: 'introuvable' });
    const rowNum = idx + 2;
    if (d.action === 'update') {
      if (d.statut !== undefined) {
        if (STATUTS.indexOf(d.statut) < 0) return out_({ ok: false, error: 'statut' });
        sh.getRange(rowNum, head.indexOf('statut') + 1).setValue(d.statut);
      }
      if (d.note !== undefined) sh.getRange(rowNum, head.indexOf('note') + 1).setValue(clean_(d.note, 2000));
      sh.getRange(rowNum, head.indexOf('maj') + 1).setValue(new Date().toISOString());
      return out_({ ok: true });
    }
    if (d.action === 'delete') { sh.deleteRow(rowNum); return out_({ ok: true }); }   // demande d'effacement d'un client
    return out_({ ok: false, error: 'action' });
  } finally { lock.releaseLock(); }
}

/* ---------- Images des articles : rangées dans Google Drive (dossier privé), copiées dans le site à sa construction ---------- */
function imgFolder_() {
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('IMG_FOLDER');
  if (id) { try { return DriveApp.getFolderById(id); } catch (x) {} }
  const f = DriveApp.createFolder('Voyaveo – images des articles');
  p.setProperty('IMG_FOLDER', f.getId());
  return f;
}
function imageSave_(dataUrl, slug) {
  const m = String(dataUrl || '').match(/^data:image\/(png|jpeg);base64,([A-Za-z0-9+\/=]+)$/);
  if (!m) return null;
  const bytes = Utilities.base64Decode(m[2]);
  if (bytes.length > 5 * 1024 * 1024) return null;
  const file = imgFolder_().createFile(Utilities.newBlob(bytes, 'image/' + m[1], slug + (m[1] === 'png' ? '.png' : '.jpg')));
  return 'drive:' + file.getId();
}
function imageTrash_(ref) {
  const m = String(ref || '').match(/^drive:([\w-]+)$/);
  if (m) { try { DriveApp.getFileById(m[1]).setTrashed(true); } catch (x) {} }
}
// Lecture publique limitée aux images utilisées par un article (aucun autre fichier Drive n'est lisible)
function imageGet_(id) {
  if (!/^[\w-]{10,}$/.test(id)) return { ok: false, error: 'image' };
  const sh = ss_().getSheetByName(ART);
  if (!sh || !rows_(sh).list.some(r => str_(r.image) === 'drive:' + id)) return { ok: false, error: 'image' };
  const b = DriveApp.getFileById(id).getBlob();
  return { ok: true, mime: b.getContentType(), data: Utilities.base64Encode(b.getBytes()) };
}

/* ---------- Articles : une ligne par article et par langue ---------- */
function articleSave_(d) {
  const slug = String(d.slug || '').trim();
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug) || slug.length > 80) return { ok: false, error: 'adresse' };
  if (['publie', 'brouillon'].indexOf(d.statut) < 0 || !/^\d{4}-\d{2}-\d{2}$/.test(String(d.date || ''))) return { ok: false, error: 'champs' };
  const items = (Array.isArray(d.items) ? d.items : []).filter(x => x && LANGS.indexOf(x.lang) >= 0 && String(x.title || '').trim());
  if (!items.length || !items.some(x => x.lang === 'fr')) return { ok: false, error: 'francais' };
  if (items.some(x => String(x.body || '').length > 45000)) return { ok: false, error: 'long' };
  const sh = textSheet_(ART, ART_HEAD), all = rows_(sh).list;
  if (d.isNew && all.some(r => r.slug === slug)) return { ok: false, error: 'existe' };
  const now = new Date().toISOString(), old0 = all.find(r => r.slug === slug);
  let image = clean_(d.image, 300);
  if (d.image_data) { image = imageSave_(d.image_data, slug); if (!image) return { ok: false, error: 'image' }; }
  if (old0 && str_(old0.image) !== image) imageTrash_(old0.image);       // ancienne image remplacée ou retirée
  const common = { statut: d.statut, date: d.date, category: CATS.indexOf(d.category) >= 0 ? d.category : 'tips', image: image,
    cta_partner: clean_(d.cta_partner, 40), cta_route: clean_(d.cta_route, 20), cta_city: clean_(d.cta_city, 60), cta_act: clean_(d.cta_act, 60) };
  items.forEach(x => {
    const o = Object.assign({ slug: slug, lang: x.lang, maj: now, title: clean_(x.title, 160), seo_title: clean_(x.seo_title, 80),
      description: clean_(x.description, 320), cta_label: clean_(x.cta_label, 60), body: clean_(x.body, 45000) }, common);
    const row = ART_HEAD.map(k => o[k] == null ? '' : o[k]);
    const old = all.find(r => r.slug === slug && r.lang === x.lang);
    if (old) sh.getRange(old._row, 1, 1, ART_HEAD.length).setValues([row]); else sh.appendRow(row);
  });
  // Une langue vidée dans l'éditeur est retirée
  all.filter(r => r.slug === slug && !items.some(x => x.lang === r.lang)).reverse().forEach(r => sh.deleteRow(r._row));
  return { ok: true };
}

/* ---------- Mise en ligne : Cloudflare Pages reconstruit le site ---------- */
function rebuild_(props) {
  const P = props || PropertiesService.getScriptProperties();
  const hook = P.getProperty('DEPLOY_HOOK') || P.getProperty('NETLIFY_HOOK');   // NETLIFY_HOOK : ancien nom, encore accepté
  if (!hook) return { ok: false, error: 'hook_absent' };
  const r = UrlFetchApp.fetch(hook, { method: 'post', muteHttpExceptions: true });
  return r.getResponseCode() < 300 ? { ok: true } : { ok: false, error: 'hook_erreur' };
}
// Reconstruction quotidienne : les articles programmés paraissent le jour prévu. Lancez installerPublicationQuotidienne() une fois.
function publicationQuotidienne() { rebuild_(); }
function installerPublicationQuotidienne() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'publicationQuotidienne').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('publicationQuotidienne').timeBased().everyDays(1).atHour(6).create();
}

/* ---------- Analyse : audience, clics partenaires, demandes, newsletter ---------- */
function analytics_(days, props) {
  const cache = CacheService.getScriptCache(), ck = 'an1_' + days, hit = cache.get(ck);
  if (hit) return JSON.parse(hit);
  const fmt = t => Utilities.formatDate(new Date(t), 'UTC', 'yyyy-MM-dd');
  const from = fmt(Date.now() - (days - 1) * 864e5), prevFrom = fmt(Date.now() - (2 * days - 1) * 864e5);
  const perDay = {};
  for (let i = days - 1; i >= 0; i--) perDay[fmt(Date.now() - i * 864e5)] = { v: 0, c: 0 };
  const tot = { view: 0, click: 0, search: 0, lead: 0, newsletter: 0 }, prev = { view: 0, click: 0, lead: 0 };
  const pages = {}, partners = {}, sources = {}, langs = {}, devices = {}, clickPlaces = {};
  const add = (m, k, f, n) => { m[k] = m[k] || {}; m[k][f] = (m[k][f] || 0) + (n || 1); };
  const mes = ss_().getSheetByName(MES);
  if (mes && mes.getLastRow() > 1) {
    mes.getRange(2, 1, mes.getLastRow() - 1, MES_HEAD.length).getValues().forEach(r => {
      const dd = str_(r[0]).slice(0, 10), t = String(r[1]);
      if (dd >= prevFrom && dd < from) { if (prev[t] != null) prev[t]++; return; }
      if (dd < from) return;
      if (tot[t] != null) tot[t]++;
      const p = String(r[2] || '/').replace(/(index)?\.html$/, '');   // même page avec ou sans « .html » (Cloudflare Pages)
      if (t === 'view') {
        if (perDay[dd]) perDay[dd].v++;
        add(pages, p, 'v'); add(sources, String(r[6] || 'direct'), 'v'); add(langs, String(r[3] || 'fr'), 'v'); add(devices, String(r[7] || ''), 'v');
      }
      if (t === 'click') {
        if (perDay[dd]) perDay[dd].c++;
        add(pages, p, 'c'); add(partners, String(r[4] || 'autre'), 'c'); add(clickPlaces, p + ' · ' + String(r[5] || ''), 'c');
      }
      if (t === 'search') add(pages, p, 's');
    });
  }
  const list = (m, sort, n) => Object.keys(m).map(k => Object.assign({ k: k }, m[k])).sort((a, b) => (b[sort] || 0) - (a[sort] || 0)).slice(0, n);
  // Demandes clients et newsletter
  const leads = { period: 0, total: 0, byStatus: { nouveau: 0, en_cours: 0, reserve: 0, perdu: 0 } };
  const dem = ss_().getSheetByName(SHEET);
  if (dem && dem.getLastRow() > 1) rows_(dem).list.forEach(r => {
    leads.total++; if (leads.byStatus[r.statut] != null) leads.byStatus[r.statut]++;
    if (str_(r.date).slice(0, 10) >= from) leads.period++;
  });
  const nl = { period: 0, total: 0 }, nls = ss_().getSheetByName('Newsletter');
  if (nls && nls.getLastRow() > 1) nls.getRange(2, 1, nls.getLastRow() - 1, 1).getValues().forEach(r => { nl.total++; if (str_(r[0]).slice(0, 10) >= from) nl.period++; });
  const res = {
    ok: true, days: days, from: from, at: new Date().toISOString(), totals: tot, prev: prev,
    perDay: Object.keys(perDay).map(k => ({ d: k, v: perDay[k].v, c: perDay[k].c })),
    pages: list(pages, 'v', 40), partners: list(partners, 'c', 15), places: list(clickPlaces, 'c', 15),
    sources: list(sources, 'v', 10), langs: list(langs, 'v', 4), devices: list(devices, 'v', 2),
    leads: leads, newsletter: nl,
    config: { hook: !!(props.getProperty('DEPLOY_HOOK') || props.getProperty('NETLIFY_HOOK')), tp: !!props.getProperty('TP_TOKEN'), mail: !!props.getProperty('NOTIFY_EMAIL') }
  };
  cache.put(ck, JSON.stringify(res), 300);
  return res;
}

/* ---------- Statistiques Travelpayouts ----------
 * Le jeton reste ici, chez Google : il n'est jamais envoyé au navigateur. Résultat gardé 10 minutes. */
function tp_(token, path, body) {
  const o = { headers: { 'X-Access-Token': token }, muteHttpExceptions: true };
  if (body) { o.method = 'post'; o.contentType = 'application/json'; o.payload = JSON.stringify(body); }
  const r = UrlFetchApp.fetch('https://api.travelpayouts.com' + path, o), c = r.getResponseCode();
  if (c !== 200) throw new Error('tp_' + (c === 403 ? 401 : c));
  return JSON.parse(r.getContentText());
}
function tpStats_(token, days) {
  const cache = CacheService.getScriptCache(), ck = 'tp2_' + days, hit = cache.get(ck);
  if (hit) return JSON.parse(hit);
  const from = Utilities.formatDate(new Date(Date.now() - (days - 1) * 864e5), 'UTC', 'yyyy-MM-dd');
  // Les noms exacts viennent de l'API elle-même (la documentation en donne parfois deux)
  const names = (tp_(token, '/statistics/v1/get_fields_list?data_type=aggregated').fields || []).map(f => f.name || f);
  const pick = list => list.filter(n => names.indexOf(n) >= 0)[0] || list[0];
  const F = {
    clicks: pick(['redirects_count', 'redirect_count']), paid: pick(['paid_actions_count']),
    wait: pick(['processing_actions_count']), cancel: pick(['cancelled_actions_count', 'canceled_actions_count']),
    gain: pick(['paid_profit_usd_sum']), soon: pick(['processing_profit_usd_sum'])
  };
  const keys = Object.keys(F);
  const by = group => (tp_(token, '/statistics/v1/execute_query', {
    fields: [group].concat(keys.map(k => F[k])), filters: [{ field: 'date', op: 'ge', value: from }],
    group: [group], offset: 0, limit: 1000
  }).results || []).map(r => {
    const x = { id: String(r[group] == null ? '' : r[group]) };
    keys.forEach(k => { x[k] = Number(r[F[k]]) || 0; });
    return x;
  }).filter(x => keys.some(k => x[k]));
  const top = (a, n) => a.sort((p, q) => (q.gain + q.soon) - (p.gain + p.soon) || q.clicks - p.clicks).slice(0, n);
  const res = {
    ok: true, days: days, from: from, at: new Date().toISOString(),
    balance: Number((tp_(token, '/finance/v2/get_user_balance').balance || {}).usd) || 0,
    next: Number((tp_(token, '/finance/v2/get_user_next_payout').next_payout || {}).usd) || 0,
    partners: top(by('campaign_id'), 50), pages: top(by('sub_id'), 50),
    actions: (tp_(token, '/finance/v2/get_user_actions_affecting_balance?currency=usd&limit=10').actions || []).map(a => ({
      date: a.booked_at, partner: String(a.campaign_id), state: a.action_state, price: Number(a.price) || 0, profit: Number(a.profit) || 0, text: String(a.description || '').slice(0, 140)
    }))
  };
  cache.put(ck, JSON.stringify(res), 600);
  return res;
}
