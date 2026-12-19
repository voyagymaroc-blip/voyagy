/* Voyaveo – tableau de bord (aucune dépendance) */
(() => {
  const V = window.VOYAGY || {}, A = window.VOYAGY_ADMIN || {};
  const EP = (V.leadsEndpoint || "").trim(), DEMO = !EP;
  const $ = s => document.querySelector(s), esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const ST = [["nouveau", "Nouveau"], ["en_cours", "En cours"], ["reserve", "Réservé chez le partenaire"], ["perdu", "Perdu"]];
  const STL = Object.fromEntries(ST), LANG = { fr: "FR", ar: "AR", en: "EN", es: "ES" };
  const SVC = { vol: "Vol", hotel: "Hôtel", activites: "Activités", voiture: "Voiture ou transfert", croisiere: "Croisière", esim: "eSIM" };
  const fmtD = d => { const x = new Date(d); return isNaN(x) ? (d || "") : x.toLocaleDateString("fr-FR", { day: "2-digit", month: "short", year: "numeric" }); };
  let leads = [], filter = "", query = "", articles = [];

  /* ---------- Onglets ---------- */
  const show = v => {
    for (const b of document.querySelectorAll("[data-view]")) b.setAttribute("aria-selected", String(b.dataset.view === v));
    for (const s of document.querySelectorAll(".view")) s.hidden = s.id !== "v-" + v;
    history.replaceState(null, "", "#" + v);
  };
  for (const b of document.querySelectorAll("[data-view]")) b.addEventListener("click", () => show(b.dataset.view));
  document.addEventListener("click", e => { const g = e.target.closest("[data-go]"); if (g) show(g.dataset.go); });
  if (["leads", "affil", "articles", "stats"].includes(location.hash.slice(1))) show(location.hash.slice(1));
  window.VA = { $, esc, fmtD, DEMO, EP, LANG, show, key: () => key(), api: b => api(b), kpi: (...a) => kpi(...a), articles: () => articles, onLogin: [] };

  /* ---------- Données clients : Google Sheets (via Apps Script) ou démonstration ---------- */
  const KEYS = "voyaveo-admin-key", DEMOS = "voyaveo-demo-leads";
  const key = () => sessionStorage.getItem(KEYS) || "";
  const api = async body => {
    const r = await fetch(EP, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(Object.assign({ key: key() }, body)) });
    const j = await r.json(); if (!j.ok) throw new Error(j.error || "erreur"); return j;
  };
  const demoData = () => {
    const d = n => new Date(Date.now() - n * 864e5).toISOString();
    return [
      { id: "d1", date: d(0), statut: "nouveau", nom: "Client exemple 1", telephone: "+212600000001", email: "", destination: "Istanbul", date_depart: "", nuits: 5, voyageurs: 2, budget: 12000, services: "vol, hotel", message: "Exemple de demande (fictive).", lang: "fr", note: "" },
      { id: "d2", date: d(1), statut: "en_cours", nom: "Client exemple 2", telephone: "+212600000002", email: "exemple@example.com", destination: "Croisière Méditerranée", date_depart: "", nuits: 7, voyageurs: 2, budget: 25000, services: "croisiere, vol", message: "Exemple de demande (fictive).", lang: "ar", note: "Idées d'itinéraire envoyées." },
      { id: "d3", date: d(3), statut: "reserve", nom: "Client exemple 3", telephone: "+212600000003", email: "", destination: "Marrakech", date_depart: "", nuits: 3, voyageurs: 4, budget: 8000, services: "hotel, activites", message: "Exemple de demande (fictive).", lang: "en", note: "A réservé via le lien partenaire." },
      { id: "d4", date: d(6), statut: "perdu", nom: "Client exemple 4", telephone: "+212600000004", email: "", destination: "Barcelone", date_depart: "", nuits: 4, voyageurs: 1, budget: 6000, services: "vol", message: "Exemple de demande (fictive).", lang: "es", note: "Pas de réponse." }
    ];
  };
  const loadLeads = async () => {
    if (DEMO) {
      $("#demo-banner").hidden = false;
      try { leads = JSON.parse(localStorage.getItem(DEMOS)) || demoData(); } catch (e) { leads = demoData(); }
      return true;
    }
    if (!key()) { $("#keybox").hidden = false; leads = []; return false; }
    try { leads = (await api({ action: "list" })).leads || []; $("#keybox").hidden = true; return true; }
    catch (e) {
      const MSG = { cle: "Clé refusée. Vérifiez la valeur ADMIN_KEY du script Google.", bloque: "Trop d'essais avec une clé fausse : l'accès est bloqué 15 minutes par sécurité. Réessayez plus tard.",
        cle_courte: "Par sécurité, la clé ADMIN_KEY doit contenir au moins 16 caractères. Choisissez une phrase plus longue dans le script Google." };
      $("#keyerr").textContent = MSG[e.message] || "Script injoignable. Vérifiez votre connexion et l'adresse leadsEndpoint.";
      if (MSG[e.message]) sessionStorage.removeItem(KEYS);
      $("#keybox").hidden = false; $("#keyerr").hidden = false; leads = []; return false;
    }
  };
  const saveLead = async (id, patch) => {
    const l = leads.find(x => String(x.id) === String(id)); if (!l) return;
    Object.assign(l, patch);
    if (DEMO) { localStorage.setItem(DEMOS, JSON.stringify(leads)); return; }
    await api(Object.assign({ action: "update", id }, patch));
  };

  /* ---------- Rendu : clients ---------- */
  const badge = s => `<span class="st st-${esc(s)}">${esc(STL[s] || s)}</span>`;
  const wa = t => { const n = String(t || "").replace(/[^\d]/g, ""); return n ? `https://wa.me/${n}` : ""; };
  const renderLeads = () => {
    const counts = Object.fromEntries(ST.map(([k]) => [k, leads.filter(l => l.statut === k).length]));
    $("#status-chips").innerHTML = `<button class="chip" aria-pressed="${!filter}" data-f="">Toutes <b>${leads.length}</b></button>` +
      ST.map(([k, v]) => `<button class="chip" aria-pressed="${filter === k}" data-f="${k}">${v} <b>${counts[k]}</b></button>`).join("");
    const q = query.toLowerCase();
    const rows = leads.filter(l => (!filter || l.statut === filter) && (!q || [l.nom, l.destination, l.telephone, l.email, l.message].join(" ").toLowerCase().includes(q)))
      .sort((a, b) => String(b.date).localeCompare(String(a.date)));
    $("#lead-list").innerHTML = rows.length ? rows.map(l => `
      <article class="lead" data-id="${esc(l.id)}">
        <div class="lh"><div><h3>${esc(l.nom)} <span class="lg">${esc(LANG[l.lang] || l.lang || "")}</span></h3><span class="mute small">${fmtD(l.date)}</span></div>
          <select class="sel st-${esc(l.statut)}" aria-label="Statut">${ST.map(([k, v]) => `<option value="${k}"${k === l.statut ? " selected" : ""}>${v}</option>`).join("")}</select></div>
        <dl class="ld">
          <div><dt>Destination</dt><dd>${esc(l.destination)}</dd></div>
          <div><dt>Départ</dt><dd>${l.date_depart ? fmtD(l.date_depart) : "—"}</dd></div>
          <div><dt>Durée</dt><dd>${l.nuits ? esc(l.nuits) + " nuits" : "—"}</dd></div>
          <div><dt>Voyageurs</dt><dd>${esc(l.voyageurs || "—")}</dd></div>
          <div><dt>Budget</dt><dd>${l.budget ? Number(l.budget).toLocaleString("fr-FR") + " DH" : "—"}</dd></div>
          <div><dt>Intérêts</dt><dd>${String(l.services || "").split(/,\s*/).filter(Boolean).map(s => esc(SVC[s] || s)).join(", ") || "—"}</dd></div>
        </dl>
        ${l.message ? `<p class="msg">${esc(l.message)}</p>` : ""}
        <div class="lf">
          <div class="contact">${wa(l.telephone) ? `<a class="btn wa" href="${wa(l.telephone)}" target="_blank" rel="noopener">WhatsApp</a>` : ""}${l.email ? `<a class="btn alt" href="mailto:${esc(l.email)}">E-mail</a>` : ""}<span class="mute small" dir="ltr">${esc(l.telephone)}</span></div>
          <label class="note">Note interne<textarea rows="2" placeholder="Ex. itinéraire envoyé le…">${esc(l.note)}</textarea></label>
        </div>
      </article>`).join("") : `<p class="empty">${leads.length ? "Aucune demande ne correspond." : "Aucune demande pour le moment."}</p>`;
  };
  $("#status-chips").addEventListener("click", e => { const c = e.target.closest("[data-f]"); if (c) { filter = c.dataset.f; renderLeads(); } });
  $("#q").addEventListener("input", e => { query = e.target.value; renderLeads(); });
  $("#lead-list").addEventListener("change", async e => {
    const card = e.target.closest(".lead"); if (!card) return;
    const id = card.dataset.id;
    try {
      if (e.target.matches("select")) { await saveLead(id, { statut: e.target.value }); renderAll(); }
      if (e.target.matches("textarea")) { await saveLead(id, { note: e.target.value }); card.classList.add("saved"); setTimeout(() => card.classList.remove("saved"), 1200); }
    } catch (err) { alertBox("L'enregistrement a échoué. Vérifiez la connexion ou la clé d'accès."); }
  });
  const alertBox = t => { const p = document.createElement("p"); p.className = "err"; p.textContent = t; $("#lead-list").prepend(p); setTimeout(() => p.remove(), 5000); };
  $("#savekey").addEventListener("click", async () => { sessionStorage.setItem(KEYS, $("#adminkey").value.trim()); $("#keyerr").hidden = true; await loadLeads(); renderAll(); loadTp(); if (key() && $("#keybox").hidden) window.VA.onLogin.forEach(f => f()); });
  $("#reload").addEventListener("click", async () => { await loadLeads(); renderAll(); });

  /* ---------- Sécurité : déconnexion, et déconnexion automatique après 30 minutes sans activité ---------- */
  const logout = () => { sessionStorage.removeItem(KEYS); location.reload(); };
  if (!DEMO) {
    const lo = $("#logout"), IDLE = 30 * 60 * 1000;
    let last = Date.now();
    const on = () => { lo.hidden = !key(); };
    on(); window.VA.onLogin.push(on);
    lo.addEventListener("click", logout);
    for (const ev of ["click", "keydown", "scroll", "pointermove"]) addEventListener(ev, () => { last = Date.now(); }, { passive: true });
    setInterval(() => { if (key() && Date.now() - last > IDLE) logout(); }, 60 * 1000);
  }
  $("#export").addEventListener("click", () => {
    const cols = ["date", "statut", "nom", "telephone", "email", "destination", "date_depart", "nuits", "voyageurs", "budget", "services", "message", "lang", "note"];
    const csv = [cols.join(";")].concat(leads.map(l => cols.map(c => '"' + String(l[c] ?? "").replace(/"/g, '""') + '"').join(";"))).join("\n");
    const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["﻿" + csv], { type: "text/csv" })); a.download = "voyaveo-clients.csv"; a.click();
  });

  /* ---------- Vue d'ensemble ---------- */
  const kpi = (n, l, cls = "") => `<div class="kpi ${cls}"><b>${n}</b><span>${l}</span></div>`;
  const renderOverview = () => {
    const c = k => leads.filter(l => l.statut === k).length, done = c("reserve") + c("perdu");
    const week = leads.filter(l => Date.now() - new Date(l.date) < 7 * 864e5).length;
    const pub = articles.filter(a => a.type === "guide" || !a.draft && !a.scheduled).length;
    $("#kpis").innerHTML = kpi(c("nouveau"), "Nouvelles demandes", "hl") + kpi(c("en_cours"), "En cours") + kpi(c("reserve"), "Réservées chez un partenaire") +
      kpi(done ? Math.round(100 * c("reserve") / done) + " %" : "—", "Taux de réussite") + kpi(week, "Demandes sur 7 jours") + kpi(pub, "Articles publiés") +
      (tp ? kpi(tp.partners.reduce((a, x) => a + x.clicks, 0), `Clics partenaires (${tp.days} jours)`) + kpi(usd(tp.balance), "Solde Travelpayouts", "hl") : "");
    const nb = $("#new-count"); nb.textContent = c("nouveau"); nb.hidden = !c("nouveau");
    const last = [...leads].sort((a, b) => String(b.date).localeCompare(String(a.date))).slice(0, 5);
    $("#last-leads").innerHTML = last.length ? `<table class="tbl"><tbody>${last.map(l => `<tr><td>${esc(l.nom)}</td><td>${esc(l.destination)}</td><td>${fmtD(l.date)}</td><td>${badge(l.statut)}</td></tr>`).join("")}</tbody></table>`
      : `<p class="mute">${DEMO || key() ? "Aucune demande pour le moment." : "Connectez-vous dans l'onglet Clients pour voir les demandes."}</p>`;
    const PK = Object.keys(V.partners || {}), okn = PK.filter(k => V.state(k) === "ok").length;
    const todo = [
      [okn === PK.length, `Liens affiliés : ${okn}/${PK.length} partenaires branchés`, "Onglet Affiliation"],
      [!!(V.contactEmail || V.whatsappChannel), "Contact (e-mail ou chaîne WhatsApp)", "src/affiliates.js"],
      [!DEMO, "Demandes clients reliées à Google Sheets", "integrations/google-apps-script"],
            [!!V.wlOn, "White Label des vols (page Vols)", "src/affiliates.js → whiteLabelId"],
      [!!tp, "Commissions Travelpayouts affichées ici", "Onglet Affiliation"],
      [!!(V.ga4Id || "").trim(), "Google Analytics 4", "src/affiliates.js → ga4Id"],
      [!!(A.lookerEmbedUrl || "").trim(), "Rapport de statistiques intégré (Looker Studio)", "src/admin/config.js"],
      [articles.some(a => a.type === "cms" && !a.draft && !a.scheduled), "Premier article publié depuis l'éditeur", "Onglet Articles"]
    ];
    $("#todo").innerHTML = todo.map(([ok, t, w]) => `<li class="${ok ? "ok" : ""}"><span>${ok ? "✓" : "○"}</span><div>${esc(t)}<small>${esc(w)}</small></div></li>`).join("");
  };

  /* ---------- Articles ---------- */
  const CAT = { cruise: "Croisières", destination: "Destinations", flights: "Vols", hotels: "Hôtels", tips: "Conseils pratiques" };
  const renderArticles = () => {
    const list = articles.filter(a => a.source !== "sheet"), cms = list.filter(a => a.type === "cms");
    $("#art-list").innerHTML = list.length ? `<table class="tbl arts"><thead><tr><th>Article</th><th>Thème</th><th>Langues</th><th>Statut</th><th></th></tr></thead><tbody>${list.map(a => `
      <tr><td><b>${esc(a.title.fr || Object.values(a.title)[0] || a.slug)}</b><br><span class="mute small">${a.type === "guide" ? "Guide intégré" : "Fichier du site"}${a.date ? " · " + fmtD(a.date) : ""}</span></td>
      <td>${esc(CAT[a.category] || a.category)}</td>
      <td class="langs">${["fr", "ar", "en", "es"].map(l => `<span class="${a.langs.includes(l) ? "on" : "off"}" title="${a.langs.includes(l) ? "Publié" : "À traduire"}">${LANG[l]}</span>`).join("")}</td>
      <td>${a.draft ? '<span class="st st-nouveau">Brouillon</span>' : a.scheduled ? '<span class="st st-en_cours">Programmé</span>' : '<span class="st st-reserve">Publié</span>'}</td>
      <td class="ta">${a.draft || a.scheduled ? "" : `<a href="../${esc(a.url)}" target="_blank" rel="noopener">Voir</a>`}</td></tr>`).join("")}</tbody></table>` : "<p class='mute'>Aucun article.</p>";
    $("#art-gen").textContent = "Ces pages font partie du code du site (src/content_*.py et content/blog). Les nouveaux articles s'écrivent avec le bouton « Nouvel article ».";
  };

  /* ---------- Statistiques ---------- */
  const renderStats = () => {
    const u = (A.lookerEmbedUrl || "").trim();
    $("#looker").innerHTML = u ? `<div class="card frame"><iframe src="${esc(u)}" title="Rapport Looker Studio" loading="lazy" allowfullscreen sandbox="allow-storage-access-by-user-activation allow-scripts allow-same-origin allow-popups allow-popups-to-escape-sandbox"></iframe></div>`
      : `<div class="card setup"><h2>Activer les statistiques (gratuit, 15 minutes)</h2><ol>
          <li>Créez une propriété <b>Google Analytics 4</b> pour le site et copiez l'identifiant <code>G-…</code> dans <code>src/affiliates.js</code> (<code>ga4Id</code>).</li>
          <li>Ouvrez <b>Looker Studio</b>, créez un rapport à partir de votre propriété GA4 (visites, pages, pays, langues, événements <code>affiliate_click</code> et <code>generate_lead</code>).</li>
          <li>Dans Looker Studio : <i>Fichier → Intégrer le rapport</i>, copiez l'URL et collez-la dans <code>src/admin/config.js</code> (<code>lookerEmbedUrl</code>).</li>
          <li>Le rapport s'affichera ici. Les commissions sont dans l'onglet Affiliation.</li></ol></div>`;
    const L = A.links || {};
    const sc = [["Google Analytics", L.ga4, "Visites et événements en détail"], ["Search Console", L.searchConsole, "Positions Google et mots-clés"],
      ["Travelpayouts", L.travelpayouts, "Clics, réservations et commissions"], ["Cloudflare", L.cloudflare, "Mise en ligne du site et domaine"], ["Google Sheets", L.sheets, "Fichier des demandes clients"]];
    $("#shortcuts").innerHTML = sc.map(([t, h, d]) => `<a class="card sc" href="${esc(h || "#")}" target="_blank" rel="noopener"><b>${t} ↗</b><span class="mute small">${d}</span></a>`).join("");
  };

  const PART = {
    aviasales: ["Aviasales", "Vols", "https://www.aviasales.com/search/CMN0106IST08061"],
    booking: ["Booking.com", "Hôtels", "https://www.booking.com/searchresults.html?ss=Istanbul"],
    getyourguide: ["GetYourGuide", "Activités", "https://www.getyourguide.com/s/?q=Istanbul"],
    airalo: ["Airalo", "eSIM", "https://www.airalo.com/"],
    klook: ["Klook", "Activités", "https://www.klook.com/"],
    discovercars: ["Discover Cars", "Voitures", "https://www.discovercars.com/fr/morocco/casablanca"],
    kiwitaxi: ["Kiwitaxi", "Transferts avec chauffeur", "https://kiwitaxi.com/fr/morocco"],
    ekta: ["EKTA", "Assurance voyage", "https://ektatraveling.com/"],
    nordvpn: ["NordVPN", "VPN (programme NordVPN, hors Travelpayouts)", "https://nordvpn.com/"],
    expedia: ["Expedia", "Croisières", ""]
  };

  /* ---------- Résultats Travelpayouts (par le script Google, qui garde le jeton) ---------- */
  let tp = null, tpErr = "", tpDays = 30, tpRun = 0;
  const usd = n => Number(n || 0).toLocaleString("fr-FR", { style: "currency", currency: "USD", currencyDisplay: "narrowSymbol" });
  const TPERR = {
    tp_absent: "Le jeton Travelpayouts n'est pas encore enregistré dans le script Google (propriété TP_TOKEN).",
    tp_jeton: "Travelpayouts refuse le jeton. Copiez-le de nouveau dans TP_TOKEN.",
    tp_limite: "Trop de demandes en une minute. Réessayez dans un instant.",
    tp_erreur: "Travelpayouts ne répond pas correctement. Réessayez plus tard.",
    action: "Votre script Google est une ancienne version : collez le nouveau Code.gs, puis déployez une nouvelle version.",
    introuvable: "Votre script Google est une ancienne version : collez le nouveau Code.gs, puis déployez une nouvelle version.",
    cle: "Clé d'accès refusée. Reconnectez-vous dans l'onglet Clients."
  };
  // Numéro de programme → nom : lu dans vos liens (campaign_id=…), sinon le numéro
  const campaign = id => {
    const p = Object.keys(V.partners || {}).find(k => (String(V.partners[k]).match(/[?&]campaign_id=(\d+)/) || [])[1] === String(id));
    return p ? PART[p][0] : ({ 100: "Aviasales", 84: "Booking.com" })[id] || "Programme n° " + id;
  };
  const place = id => {
    const [l, pg, ...b] = String(id).replace(/^\./, "").split("__");
    if (!pg) return [id ? id : "Sans SubID", ""];
    return [(pg === "index" ? "Accueil" : pg.replace(/_/g, " ")) + " (" + (LANG[l] || l) + ")", b.join(" ").replace(/_/g, " ")];
  };
  const loadTp = async () => {
    const run = ++tpRun; tp = null; tpErr = "";
    if (!DEMO && key()) { try { const r = await api({ action: "stats", days: tpDays }); if (run !== tpRun) return; tp = r; } catch (e) { if (run !== tpRun) return; tpErr = TPERR[e.message] || "Connexion impossible au script Google."; } }
    renderTp(); renderOverview();
  };
  const renderTp = () => {
    const box = $("#tp");
    if (DEMO || !tp && tpErr === TPERR.tp_absent) {
      box.innerHTML = `<div class="card setup"><p><b>Pas encore relié.</b> Ici s'afficheront vos clics, réservations et commissions.</p><ol>
        ${DEMO ? "<li>Installez le script Google (10 minutes) : suivez <code>integrations/google-apps-script/LISEZMOI.md</code>.</li>" : ""}
        <li>Dans Travelpayouts, ouvrez <b>Profile → API token</b> et copiez votre jeton.</li>
        <li>Dans le script Google : <b>Paramètres du projet → Propriétés du script</b>, ajoutez <code>TP_TOKEN</code> et collez le jeton.</li>
        <li>Revenez ici et connectez-vous avec votre clé d'accès.</li></ol><p class="mute small">Ne collez jamais ce jeton dans les fichiers du site : ils sont publics.</p></div>`; return;
    }
    if (!key()) { box.innerHTML = '<div class="card"><p>Connectez-vous avec votre clé d\'accès pour voir vos résultats.</p><button class="btn" data-go="leads">Se connecter</button></div>'; return; }
    if (tpErr) { box.innerHTML = `<div class="card"><p class="err">${esc(tpErr)}</p></div>`; return; }
    if (!tp) { box.innerHTML = '<div class="card"><p class="mute">Chargement…</p></div>'; return; }
    const sum = k => tp.partners.reduce((a, x) => a + x[k], 0);
    const row = (a, b, x) => `<tr><td><b>${esc(a)}</b>${b ? `<br><span class="mute small">${esc(b)}</span>` : ""}</td><td>${x.clicks}</td><td>${x.paid + x.wait}</td><td>${usd(x.soon)}</td><td><b>${usd(x.gain)}</b></td></tr>`;
    const table = (h, list, name) => `<div class="card" style="overflow-x:auto"><h2>${h}</h2>${list.length ? `<table class="tbl num"><thead><tr><th></th><th>Clics</th><th>Réservations</th><th>En attente</th><th>Confirmé</th></tr></thead><tbody>${list.map(x => row(...name(x.id), x)).join("")}</tbody></table>` : '<p class="mute">Aucun clic sur cette période.</p>'}</div>`;
    const AS = { paid: ["reserve", "Confirmée"], processing: ["en_cours", "En attente"], cancelled: ["perdu", "Annulée"], canceled: ["perdu", "Annulée"] };
    box.innerHTML = `<div class="kpis">${kpi(usd(tp.balance), "Solde du compte", "hl") + kpi(usd(tp.next), "Prochain paiement") + kpi(sum("clicks"), "Clics") + kpi(sum("paid") + sum("wait"), "Réservations") + kpi(usd(sum("soon")), "Commissions en attente") + kpi(usd(sum("gain")), "Commissions confirmées")}</div>
      <div class="grid2">${table("Par partenaire", tp.partners, id => [campaign(id), ""])}${table("Par page et bouton", tp.pages.slice(0, 15), place)}</div>
      <div class="card" style="overflow-x:auto"><h2>Dernières réservations</h2>${tp.actions.length ? `<table class="tbl"><thead><tr><th>Date</th><th>Partenaire</th><th>Détail</th><th>Prix</th><th>Commission</th><th>État</th></tr></thead><tbody>${tp.actions.map(a => { const [c, l] = AS[a.state] || ["nouveau", a.state]; return `<tr><td>${fmtD(String(a.date).replace(" ", "T"))}</td><td>${esc(campaign(a.partner))}</td><td>${esc(a.text)}</td><td>${usd(a.price)}</td><td>${usd(a.profit)}</td><td><span class="st st-${c}">${esc(l)}</span></td></tr>`; }).join("")}</tbody></table>` : '<p class="mute">Aucune réservation pour le moment.</p>'}
      <p class="mute small">Mis à jour : ${new Date(tp.at).toLocaleString("fr-FR")} (toutes les 10 minutes). Une commission « en attente » peut encore être annulée par le partenaire. Expedia et NordVPN ne sont pas dans Travelpayouts : regardez leur propre compte.</p></div>`;
  };
  $("#tp-days").addEventListener("click", e => {
    const b = e.target.closest("[data-d]"); if (!b) return;
    tpDays = Number(b.dataset.d); for (const x of $("#tp-days").children) x.setAttribute("aria-pressed", String(x === b));
    loadTp(); renderTp();
  });

  const renderAll = () => { renderLeads(); renderOverview(); renderArticles(); };
  (async () => {
    try { articles = (await (await fetch("articles.json", { cache: "no-store" })).json()).articles || []; } catch (e) { articles = []; }
    renderStats();
    await loadLeads();
    renderAll();
    renderTp(); loadTp();
  })();

  /* ---------- Affiliation : quels liens rapportent ? ---------- */
  const STATE = {
    ok: ["reserve", "Branché", "Cliquez sur « Tester », puis vérifiez que le clic apparaît dans votre compte partenaire."],
    short: ["nouveau", "Lien trop court", "Ce lien ne contient pas « u= » : il ne suit pas les villes choisies. Collez le lien long."],
    bad: ["perdu", "Lien invalide", "Le texte collé n'est pas une adresse https:// complète."],
    empty: ["en_cours", "Sans commission", "Collez le lien du partenaire dans src/affiliates.js."]
  };
  $("#aff-list").innerHTML = Object.keys(V.partners || {}).map(p => {
    const [n, what, url] = PART[p] || [p, "", ""], st = V.state(p), [c, label, help] = STATE[st];
    const href = p === "expedia" ? V.link("expedia_croisieres") : p === "nordvpn" ? V.link("nordvpn") : V.wrap(p, url);
    return `<tr><td><b>${esc(n)}</b><br><span class="mute small">${esc(what)}</span></td><td><span class="st st-${c}">${label}</span></td><td class="small">${help}</td><td><a class="lnk" href="${esc(href)}" target="_blank" rel="noopener">Tester</a></td></tr>`;
  }).join("");
})();
