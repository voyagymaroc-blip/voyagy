/* Voyaveo – back-office : éditeur d'articles (Google Sheets) et analyse de performance. Aucune dépendance. */
(() => {
  const B = window.VA, V = window.VOYAGY || {};
  if (!B) return;
  const { $, esc, fmtD, DEMO } = B;
  const LANGS = ["fr", "ar", "en", "es"], LNAME = { fr: "Français", ar: "العربية", en: "English", es: "Español" };
  const CAT = { cruise: "Croisières", destination: "Destinations", flights: "Vols", hotels: "Hôtels", tips: "Conseils pratiques" };
  const ERR = {
    cle: "Clé d'accès refusée. Reconnectez-vous dans l'onglet Clients.", adresse: "L'adresse de la page doit contenir seulement des lettres sans accent, des chiffres et des tirets.",
    champs: "Vérifiez la date et le statut.", francais: "Le titre en français est obligatoire.", long: "Un texte dépasse 45 000 caractères.",
    existe: "Un article utilise déjà cette adresse. Choisissez-en une autre.", hook_absent: "Le bouton de mise en ligne n'est pas encore relié à Cloudflare (propriété DEPLOY_HOOK du script Google).",
    hook_erreur: "Cloudflare n'a pas accepté la demande. Vérifiez l'adresse DEPLOY_HOOK.", action: "Votre script Google est une ancienne version : collez le nouveau Code.gs, puis déployez une nouvelle version."
  };
  const errText = e => ERR[e && e.message] || "Connexion impossible au script Google. Réessayez.";
  const today = () => new Date().toISOString().slice(0, 10);
  const logged = () => DEMO || !!B.key();
  const call = body => DEMO ? demoApi(body) : B.api(body);

  /* ================= Démonstration (sans script Google) ================= */
  const DA = "voyaveo-demo-arts";
  const demoArts = () => { try { return JSON.parse(localStorage.getItem(DA)) || []; } catch (e) { return []; } };
  async function demoApi(b) {
    let rows = demoArts();
    if (b.action === "articles_list") return { ok: true, articles: rows };
    if (b.action === "article_save") {
      if (b.isNew && rows.some(r => r.slug === b.slug)) throw new Error("existe");
      rows = rows.filter(r => r.slug !== b.slug).concat(b.items.map(x => Object.assign({ slug: b.slug, lang: x.lang, statut: b.statut, date: b.date, category: b.category, image: b.image_data || b.image,
        cta_partner: b.cta_partner, cta_route: b.cta_route, cta_city: b.cta_city, cta_act: b.cta_act, maj: new Date().toISOString() }, x)));
      localStorage.setItem(DA, JSON.stringify(rows)); return { ok: true };
    }
    if (b.action === "article_delete") { localStorage.setItem(DA, JSON.stringify(rows.filter(r => r.slug !== b.slug))); return { ok: true }; }
    if (b.action === "publish") throw new Error("hook_absent");
    if (b.action === "analytics") return demoAnalytics(b.days);
    throw new Error("action");
  }
  function demoAnalytics(days) {
    let s = 11; const r = () => (s = (s * 9301 + 49297) % 233280) / 233280;
    const pages = ["/", "/vols", "/croisieres", "/blog-visa-thailande-marocains", "/blog-istanbul-5-jours-itineraire", "/ar/", "/destinations", "/en/", "/hotels", "/blog-pays-sans-visa-marocains"];
    const perDay = []; let tv = 0, tc = 0;
    for (let i = days - 1; i >= 0; i--) { const v = Math.round(25 + 40 * r() + (days - i) * 0.8), c = Math.round(v * (0.06 + 0.06 * r())); tv += v; tc += c; perDay.push({ d: new Date(Date.now() - i * 864e5).toISOString().slice(0, 10), v, c }); }
    const share = [0.24, 0.14, 0.12, 0.11, 0.09, 0.08, 0.07, 0.06, 0.05, 0.04];
    return { ok: true, demo: true, days, totals: { view: tv, click: tc, search: Math.round(tv * 0.05), lead: Math.round(days / 4), newsletter: Math.round(days / 6) }, prev: { view: Math.round(tv * 0.82), click: Math.round(tc * 0.9), lead: Math.round(days / 5) },
      perDay, pages: pages.map((k, i) => ({ k, v: Math.round(tv * share[i]), c: Math.round(tv * share[i] * [0.12, 0.2, 0.15, 0.02, 0.09, 0.07, 0.1, 0.05, 0.16, 0.01][i]) })),
      partners: [{ k: "aviasales", c: Math.round(tc * 0.45) }, { k: "booking", c: Math.round(tc * 0.3) }, { k: "getyourguide", c: Math.round(tc * 0.15) }, { k: "airalo", c: Math.round(tc * 0.1) }],
      places: [], sources: [{ k: "google.com", v: Math.round(tv * 0.46) }, { k: "direct", v: Math.round(tv * 0.27) }, { k: "instagram.com", v: Math.round(tv * 0.17) }, { k: "facebook.com", v: Math.round(tv * 0.1) }],
      langs: [{ k: "fr", v: Math.round(tv * 0.68) }, { k: "ar", v: Math.round(tv * 0.22) }, { k: "en", v: Math.round(tv * 0.07) }, { k: "es", v: Math.round(tv * 0.03) }],
      devices: [{ k: "mobile", v: Math.round(tv * 0.74) }, { k: "ordinateur", v: Math.round(tv * 0.26) }],
      leads: { period: Math.round(days / 4), total: 12, byStatus: { nouveau: 3, en_cours: 4, reserve: 4, perdu: 1 } }, newsletter: { period: Math.round(days / 6), total: 41 },
      config: { hook: false, tp: false, mail: false } };
  }

  /* ================= Articles ================= */
  let arts = [], site = [], ed = null, lang = "fr", loadErr = "";
  const group = rows => {
    const m = {};
    for (const r of rows) {
      const a = m[r.slug] || (m[r.slug] = { slug: r.slug, statut: r.statut, date: r.date, category: r.category, image: r.image, cta_partner: r.cta_partner, cta_route: r.cta_route, cta_city: r.cta_city, cta_act: r.cta_act, maj: r.maj, t: {} });
      a.t[r.lang] = { title: r.title, seo_title: r.seo_title, description: r.description, cta_label: r.cta_label, body: r.body };
      if (r.maj > a.maj) a.maj = r.maj;
    }
    return Object.values(m).sort((a, b) => String(b.date).localeCompare(String(a.date)));
  };
  const loadArts = async () => {
    loadErr = "";
    if (!logged()) { arts = []; renderList(); return; }
    try { arts = group((await call({ action: "articles_list" })).articles || []); } catch (e) { arts = []; loadErr = errText(e); }
    renderList();
  };
  const online = slug => site.find(a => a.slug === slug && a.source === "sheet");
  const state = a => {
    if (a.statut !== "publie") return ["nouveau", "Brouillon"];
    if (a.date > today()) return ["en_cours", "Programmé le " + fmtD(a.date)];
    const o = online(a.slug);
    return o && !o.draft ? ["reserve", "En ligne"] : ["en_cours", "Publié, en attente de mise en ligne"];
  };
  const renderList = () => {
    const box = $("#st-list");
    if (!logged()) { box.innerHTML = '<p>Connectez-vous avec votre clé d\'accès pour écrire et publier des articles.</p><button class="btn" data-go="leads">Se connecter</button>'; $("#art-kpis").innerHTML = ""; return; }
    if (loadErr) { box.innerHTML = `<p class="err">${esc(loadErr)}</p>`; return; }
    const files = site.filter(a => a.source !== "sheet");
    const pub = arts.filter(a => a.statut === "publie" && a.date <= today()).length + files.filter(a => a.type === "guide" || !a.draft && !a.scheduled).length;
    $("#art-kpis").innerHTML = B.kpi(pub, "Publiés") + B.kpi(arts.filter(a => a.statut === "publie" && a.date > today()).length, "Programmés") + B.kpi(arts.filter(a => a.statut !== "publie").length, "Brouillons");
    box.innerHTML = arts.length ? `<table class="tbl arts"><thead><tr><th>Article</th><th>Date</th><th>Statut</th><th></th></tr></thead><tbody>${arts.map(a => {
      const [c, l] = state(a), t = a.t.fr || Object.values(a.t)[0] || {};
      return `<tr><td><b>${esc(t.title || a.slug)}</b>${a.image ? ' <span class="mute small">· image</span>' : ""}</td><td>${a.date ? fmtD(a.date) : ""}</td>
        <td><span class="st st-${c}">${esc(l)}</span></td>
        <td class="ta"><button class="lnk" data-edit="${esc(a.slug)}">Modifier</button>${l === "En ligne" ? `<a href="../blog-${esc(a.slug)}.html" target="_blank" rel="noopener">Voir</a>` : ""}</td></tr>`; }).join("")}</tbody></table>`
      : '<p class="mute">Aucun article pour le moment. Cliquez sur « Nouvel article » pour écrire le premier.</p>';
  };

  // ---------- Éditeur : titre, date, image et texte (en français)
  const slugify = t => String(t || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/['’]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 70);
  // Résumé pour Google et la page Blog : le début du texte, sans mise en forme
  const summary = body => {
    const txt = String(body || "").split(/\n\s*\n/).map(p => p.trim()).filter(p => p && !/^#{1,4}\s/.test(p)).join(" ")
      .replace(/!\[[^\]]*\]\([^)]*\)/g, "").replace(/\[([^\]]+)\]\([^)]*\)/g, "$1").replace(/[*_>#]/g, "").replace(/^\s*[-+]\s+/gm, "").replace(/\s+/g, " ").trim();
    if (txt.length <= 155) return txt;
    const cut = txt.slice(0, 155); return cut.slice(0, cut.lastIndexOf(" ") > 90 ? cut.lastIndexOf(" ") : 155).replace(/[,;:.\s]+$/, "") + "…";
  };
  const showUrl = () => { $("#ed-url").textContent = "Adresse : voyaveo.com/blog-" + (ed.slug || slugify($("#ed-title").value) || "…"); };
  const setThumb = src => {
    const i = $("#ed-thumb"); i.hidden = !src; if (src) i.src = src; else i.removeAttribute("src");
    $("#ed-droptxt").textContent = src ? "Cliquez ou glissez une autre image pour la remplacer" : "Cliquez ici ou glissez une image (PNG ou JPEG)";
    $("#ed-drop").classList.toggle("has", !!src); $("#ed-imgdel").hidden = !src;
  };
  const showImage = async ref => {
    setThumb("");
    if (!ref) return;
    if (ref.startsWith("data:")) return setThumb(ref);
    if (ref.startsWith("/assets/")) return setThumb(".." + ref);
    if (ref.startsWith("https://")) return setThumb(ref);
    const m = ref.match(/^drive:([\w-]+)$/);
    if (m && B.EP) try { const j = await (await fetch(B.EP + "?action=image&id=" + m[1])).json(); if (j.ok && ed && ed.image === ref) setThumb(`data:${j.mime};base64,${j.data}`); } catch (e) {}
  };
  // Image réduite dans le navigateur (1600 px de large au plus, JPEG) : envoi rapide et pages légères
  const readImage = file => new Promise((res, rej) => {
    if (!/^image\/(png|jpeg)$/.test(file.type)) return rej(new Error("Choisissez une image PNG ou JPEG."));
    if (file.size > 20 * 1024 * 1024) return rej(new Error("Image trop lourde (20 Mo maximum)."));
    const url = URL.createObjectURL(file), img = new Image();
    img.onload = () => {
      const k = Math.min(1, 1600 / img.naturalWidth), c = document.createElement("canvas");
      c.width = Math.round(img.naturalWidth * k); c.height = Math.round(img.naturalHeight * k);
      const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url); res(c.toDataURL("image/jpeg", 0.85));
    };
    img.onerror = () => { URL.revokeObjectURL(url); rej(new Error("Image illisible.")); };
    img.src = url;
  });
  const pickImage = async file => {
    if (!file || !ed) return;
    $("#ed-msg").textContent = "Préparation de l'image…";
    try { ed.imageData = await readImage(file); ed.image = ""; setThumb(ed.imageData); $("#ed-msg").textContent = ""; }
    catch (e) { $("#ed-msg").textContent = e.message; }
  };
  const open = slug => {
    const a = slug ? arts.find(x => x.slug === slug) : null;
    ed = a ? JSON.parse(JSON.stringify(a)) : { slug: "", statut: "brouillon", date: today(), category: "tips", image: "", t: {}, isNew: true };
    const t = ed.t.fr || {};
    $("#ed-h").textContent = a ? "Modifier l'article" : "Nouvel article";
    $("#ed-title").value = t.title || ""; $("#ed-date").value = ed.date || today(); $("#ed-body").value = t.body || "";
    $("#ed-file").value = ""; $("#ed-del").hidden = !a; $("#ed-msg").textContent = "";
    preview(false); showUrl(); showImage(ed.image);
    $("#st-editor").hidden = false; B.show("articles");
    $("#st-editor").scrollIntoView({ behavior: "smooth", block: "start" }); $("#ed-title").focus();
  };
  const close = () => { ed = null; $("#st-editor").hidden = true; };

  // Aperçu : mêmes règles que le site (src/mdlite.py)
  const inline = t => esc(t).replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g, '<img src="$2" alt="$1">').replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, '<a href="$2">$1</a>')
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/(^|[^*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)/g, "$1<em>$2</em>");
  const md = src => {
    const out = []; let para = [], lst = null;
    const flush = () => { if (para.length) { out.push("<p>" + inline(para.join(" ")) + "</p>"); para = []; } if (lst) { out.push(`<${lst[0]}>${lst[1].map(x => "<li>" + inline(x) + "</li>").join("")}</${lst[0]}>`); lst = null; } };
    for (const raw of String(src).replace(/\r\n/g, "\n").split("\n")) {
      const s = raw.trim(); let m;
      if (!s) { flush(); continue; }
      if ((m = s.match(/^(#{1,4})\s+(.*)$/))) { flush(); const n = Math.max(2, m[1].length); out.push(`<h${n}>${inline(m[2])}</h${n}>`); }
      else if ((m = s.match(/^[-*+]\s+(.*)$/) || s.match(/^\d+[.)]\s+(.*)$/))) {
        const tag = /^\d/.test(s) ? "ol" : "ul";
        if (para.length) { out.push("<p>" + inline(para.join(" ")) + "</p>"); para = []; }
        if (!lst || lst[0] !== tag) { flush(); lst = [tag, []]; }
        lst[1].push(m[1]);
      } else if (s.startsWith(">")) { flush(); out.push("<blockquote><p>" + inline(s.replace(/^>\s*/, "")) + "</p></blockquote>"); }
      else { if (lst) flush(); para.push(s); }
    }
    flush(); return out.join("\n");
  };
  const preview = on => {
    const b = $("#ed-prev"), p = $("#ed-preview"), ta = $("#ed-body");
    on = on === undefined ? b.getAttribute("aria-pressed") !== "true" : on;
    b.setAttribute("aria-pressed", String(on)); p.hidden = !on; ta.hidden = on;
    if (on) p.innerHTML = `<h1>${esc($("#ed-title").value)}</h1>` + (md(ta.value) || '<p class="mute">Rien à afficher.</p>');
  };

  const collect = statut => {
    const title = $("#ed-title").value.trim(), body = $("#ed-body").value;
    if (ed.isNew) ed.slug = slugify(title);
    const fr = Object.assign({}, ed.t.fr || {}, { lang: "fr", title, body, description: summary(body) });
    const others = LANGS.filter(l => l !== "fr" && ed.t[l] && String(ed.t[l].title || "").trim()).map(l => Object.assign({ lang: l }, ed.t[l]));
    const d = { action: "article_save", isNew: !!ed.isNew, slug: ed.slug, statut, date: $("#ed-date").value || today(), category: ed.category || "tips",
      image: ed.image || "", cta_partner: ed.cta_partner || "", cta_route: ed.cta_route || "", cta_city: ed.cta_city || "", cta_act: ed.cta_act || "", items: [fr].concat(others) };
    if (ed.imageData) d.image_data = ed.imageData;
    return d;
  };
  const save = async (statut, publish) => {
    const msg = $("#ed-msg");
    if (!$("#ed-title").value.trim()) { msg.textContent = "Écrivez un titre."; $("#ed-title").focus(); return; }
    if (statut === "publie" && !$("#ed-body").value.trim()) { msg.textContent = "Écrivez le texte de l'article avant de publier."; $("#ed-body").focus(); return; }
    const d = collect(statut);
    if (!d.slug) { msg.textContent = "Le titre doit contenir des lettres ou des chiffres."; return; }
    for (const b of document.querySelectorAll(".ed-foot .btn")) b.disabled = true;
    msg.textContent = d.image_data ? "Envoi de l'image et enregistrement…" : "Enregistrement…";
    try {
      await call(d);
      ed.isNew = false; $("#ed-del").hidden = false;
      await loadArts();
      const fresh = arts.find(x => x.slug === d.slug); if (fresh) { ed.image = fresh.image; ed.imageData = null; ed.t = fresh.t; }
      if (publish) { msg.textContent = "Enregistré."; await goLive(); }
      else msg.textContent = statut === "publie" ? "Enregistré." : "Brouillon enregistré. Il n'apparaît pas sur le site.";
    } catch (e) { msg.textContent = errText(e); }
    for (const b of document.querySelectorAll(".ed-foot .btn")) b.disabled = false;
  };
  const goLive = async () => {
    const m = $("#st-pubmsg"); m.hidden = false; m.className = "pubmsg"; m.textContent = "Mise à jour du site demandée…";
    try {
      await call({ action: "publish" });
      m.classList.add("ok"); m.textContent = "C'est parti : Cloudflare reconstruit le site. Vos articles seront en ligne dans 1 à 2 minutes (rechargez cette page ensuite).";
    } catch (e) { m.classList.add("warn"); m.textContent = (DEMO ? "Mode démonstration : rien n'est mis en ligne. " : "") + errText(e); }
  };

  // ---------- Branchements
  document.addEventListener("click", e => {
    if (e.target.closest("[data-new-article]")) { if (logged()) open(); else B.show("leads"); }
    const ed1 = e.target.closest("[data-edit]"); if (ed1) open(ed1.dataset.edit);
  });
  $("#ed-close").addEventListener("click", close);
  $("#ed-prev").addEventListener("click", () => preview());
  $("#ed-pub").addEventListener("click", () => save("publie", true));
  $("#ed-draft").addEventListener("click", () => save("brouillon", false));
  $("#st-publish").addEventListener("click", () => logged() ? goLive() : B.show("leads"));
  $("#ed-del").addEventListener("click", async () => {
    if (!ed || !confirm("Supprimer cet article ? La page disparaîtra du site à la prochaine mise à jour.")) return;
    try { await call({ action: "article_delete", slug: ed.slug }); close(); await loadArts(); } catch (e) { $("#ed-msg").textContent = errText(e); }
  });
  $("#ed-title").addEventListener("input", () => { if (ed) showUrl(); });
  $("#ed-file").addEventListener("change", e => pickImage(e.target.files[0]));
  const drop = $("#ed-drop");
  drop.addEventListener("dragover", e => { e.preventDefault(); drop.classList.add("over"); });
  drop.addEventListener("dragleave", () => drop.classList.remove("over"));
  drop.addEventListener("drop", e => { e.preventDefault(); drop.classList.remove("over"); pickImage(e.dataTransfer.files[0]); });
  $("#ed-imgdel").addEventListener("click", () => { if (!ed) return; ed.image = ""; ed.imageData = null; $("#ed-file").value = ""; setThumb(""); });
  // Barre de mise en forme
  const ta = $("#ed-body");
  const ins = (before, after = "", ph = "") => {
    const a = ta.selectionStart, b = ta.selectionEnd, sel = ta.value.slice(a, b) || ph;
    ta.setRangeText(before + sel + after, a, b, "end"); ta.focus();
  };
  document.querySelector(".tools").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b || b.id === "ed-prev") return;
    if (b.dataset.md) { const a = ta.value.lastIndexOf("\n", ta.selectionStart - 1) + 1; ta.setRangeText(b.dataset.md, a, a, "end"); ta.focus(); }
    if (b.dataset.wrap) ins(b.dataset.wrap, b.dataset.wrap, "texte");
    if (b.hasAttribute("data-link")) { const u = prompt("Adresse du lien (https://… ou une page Voyaveo, ex. visa.html)"); if (u) ins("[", "](" + u.trim() + ")", "texte du lien"); }
  });

  /* ================= Performance ================= */
  let an = null, anErr = "", anDays = 30, anRun = 0;
  const PAGE = { "/": "Accueil", "/vols": "Vols", "/hotels": "Hôtels", "/croisieres": "Croisières", "/destinations": "Où partir ?", "/blog": "Blog", "/planifier": "Planifier mon voyage", "/visa": "Visa", "/budget": "Budget", "/contact": "Contact" };
  const PNAME = { aviasales: "Aviasales (vols)", booking: "Booking.com (hôtels)", getyourguide: "GetYourGuide (activités)", airalo: "Airalo (eSIM)", klook: "Klook", discovercars: "Discover Cars", kiwitaxi: "Kiwitaxi", ekta: "EKTA (assurance)", nordvpn: "NordVPN", expedia: "Expedia (croisières)" };
  const pageName = p => {
    p = String(p).replace(/(index)?\.html$/, "") || "/";   // Cloudflare Pages : adresses sans « .html »
    const m = String(p).match(/^\/(ar|en|es)\//), l = m ? m[1] : "fr", rest = m ? String(p).slice(3) : String(p);
    const art = rest.match(/^\/blog-(.+)$/);
    let n = PAGE[rest] || rest.replace(/^\//, "").replace(/\.html$/, "").replace(/-/g, " ");
    if (art) { const a = site.find(x => x.slug === art[1]); n = a ? (a.title[l] || a.title.fr || art[1]) : art[1].replace(/-/g, " "); }
    return [n || "Accueil", l];
  };
  const pn = p => { const [n, l] = pageName(p); return l === "fr" ? n : n + " (" + B.LANG[l] + ")"; };
  const nf = n => Number(n || 0).toLocaleString("fr-FR");
  const pct = (a, b) => b ? Math.round(100 * a / b) : 0;
  const trend = (now, before) => {
    if (!before) return "";
    const d = Math.round(100 * (now - before) / before);
    return `<small class="tr ${d >= 0 ? "up" : "down"}">${d >= 0 ? "▲" : "▼"} ${Math.abs(d)} % vs période précédente</small>`;
  };
  const kpiT = (n, l, t, cls = "") => `<div class="kpi ${cls}"><b>${n}</b><span>${l}</span>${t || ""}</div>`;

  const loadAn = async () => {
    const run = ++anRun; anErr = "";
    if (!logged()) { an = null; renderAn(); return; }
    $("#an").innerHTML = '<div class="card"><p class="mute">Chargement…</p></div>';
    try { const r = await call({ action: "analytics", days: anDays }); if (run !== anRun) return; an = r; }
    catch (e) { if (run !== anRun) return; an = null; anErr = errText(e); }
    renderAn(); renderOv();
  };

  // Graphique : pages vues par jour (une seule série, survol = détail du jour)
  const chart = days => {
    const W = 900, H = 220, P = { l: 40, r: 8, t: 12, b: 26 }, n = days.length, max = Math.max(5, ...days.map(d => d.v));
    const step = Math.pow(10, Math.floor(Math.log10(max))), top = Math.ceil(max / step) * step, iw = W - P.l - P.r, ih = H - P.t - P.b;
    const bw = iw / n, gap = Math.min(4, bw * 0.25), y = v => P.t + ih - ih * v / top;
    const grid = [0, 0.5, 1].map(f => `<line x1="${P.l}" x2="${W - P.r}" y1="${y(top * f)}" y2="${y(top * f)}" class="gl"/><text x="${P.l - 6}" y="${y(top * f) + 4}" class="ax" text-anchor="end">${nf(top * f)}</text>`).join("");
    const lab = [0, Math.floor(n / 2), n - 1].map(i => `<text x="${P.l + bw * i + bw / 2}" y="${H - 6}" class="ax" text-anchor="middle">${fmtD(days[i].d).replace(/ \d{4}$/, "")}</text>`).join("");
    const bars = days.map((d, i) => {
      const x = P.l + bw * i + gap / 2, w = Math.max(1, bw - gap), h = Math.max(d.v ? 2 : 0, ih * d.v / top), r = Math.min(4, w / 2, h);
      const path = h ? `M${x},${P.t + ih}V${P.t + ih - h + r}Q${x},${P.t + ih - h} ${x + r},${P.t + ih - h}H${x + w - r}Q${x + w},${P.t + ih - h} ${x + w},${P.t + ih - h + r}V${P.t + ih}Z` : "";
      return `<g class="bar" data-tip="${esc(fmtD(d.d))} : ${nf(d.v)} pages vues · ${nf(d.c)} clics partenaires"><rect x="${P.l + bw * i}" y="${P.t}" width="${bw}" height="${ih}" fill="transparent"/>${path ? `<path d="${path}"/>` : ""}</g>`;
    }).join("");
    return `<svg viewBox="0 0 ${W} ${H}" class="chart" role="img" aria-label="Pages vues par jour">${grid}${bars}${lab}</svg><div class="tip" hidden></div>`;
  };
  const hbars = (rows, key, label, fmt) => {
    const max = Math.max(1, ...rows.map(r => r[key] || 0));
    return rows.length ? `<ul class="hb">${rows.map(r => `<li><div class="hl"><span>${esc(label(r))}</span><b>${fmt(r)}</b></div><i style="width:${Math.max(2, 100 * (r[key] || 0) / max)}%"></i></li>`).join("")}</ul>` : '<p class="mute">Pas encore de données.</p>';
  };

  // Analyse automatique : ce qu'il faut retenir et quoi faire
  const insights = a => {
    const T = a.totals, out = [], ctr = pct(T.click, T.view);
    if (!T.view) return [["info", "Pas encore de visite enregistrée sur cette période.", "La mesure démarre dès que le site est en ligne avec l'adresse du script Google réglée."]];
    if (a.prev.view) { const d = Math.round(100 * (T.view - a.prev.view) / a.prev.view); out.push([d >= 0 ? "good" : "warn", `Audience ${d >= 0 ? "en hausse" : "en baisse"} de ${Math.abs(d)} %.`, d >= 0 ? "Continuez à publier régulièrement : 1 article par semaine est un bon rythme." : "Publiez un nouvel article et partagez-le sur Instagram et TikTok."]); }
    out.push([ctr >= 8 ? "good" : "warn", `${ctr} % des pages vues mènent à un clic partenaire.`, ctr >= 8 ? "Bon taux : vos boutons partenaires sont bien placés." : "Ajoutez un bouton partenaire en fin d'article et des liens vers les vols et hôtels."]);
    const weak = a.pages.filter(p => p.v >= 20 && pct(p.c || 0, p.v) < Math.max(2, ctr / 2)).slice(0, 2);
    for (const p of weak) out.push(["warn", `« ${pn(p.k)} » est lue (${nf(p.v)} vues) mais rapporte peu de clics (${pct(p.c || 0, p.v)} %).`, "Ajoutez-y un bouton partenaire bien visible (vol, hôtel ou activité)."]);
    const best = [...a.pages].sort((x, y) => (y.c || 0) - (x.c || 0))[0];
    if (best && best.c) out.push(["good", `La page qui rapporte le plus de clics : « ${pn(best.k)} » (${nf(best.c)} clics).`, "Écrivez d'autres articles sur le même sujet et liez-les à cette page."]);
    const art = a.pages.filter(p => /\/blog-/.test(p.k))[0];
    if (art) out.push(["info", `Article le plus lu : « ${pn(art.k)} » (${nf(art.v)} vues).`, "Mettez-le à jour régulièrement et partagez-le de nouveau."]);
    const mob = (a.devices.find(d => d.k === "mobile") || {}).v || 0;
    if (pct(mob, T.view) >= 60) out.push(["info", `${pct(mob, T.view)} % des visites viennent d'un téléphone.`, "Relisez chaque nouvel article sur téléphone avant de publier."]);
    const ar = (a.langs.find(d => d.k === "ar") || {}).v || 0, miss = arts.filter(x => x.statut === "publie" && !(x.t.ar && String(x.t.ar.body || "").trim())).length;
    if (pct(ar, T.view) >= 15 && miss) out.push(["warn", `${pct(ar, T.view)} % des visiteurs lisent en arabe, mais ${miss} article(s) n'ont pas de version arabe.`, "Traduisez d'abord vos articles les plus lus."]);
    const src = a.sources[0]; if (src) out.push(["info", `Première source de visiteurs : ${src.k === "direct" ? "accès direct" : src.k} (${pct(src.v, T.view)} %).`, ""]);
    if (a.leads.byStatus.nouveau) out.push(["warn", `${a.leads.byStatus.nouveau} demande(s) client(s) attendent une réponse.`, "Répondez sur WhatsApp dans la journée : c'est ce qui transforme une demande en réservation."]);
    return out;
  };

  const renderAn = () => {
    const box = $("#an");
    if (!logged()) { box.innerHTML = '<div class="card"><p>Connectez-vous avec votre clé d\'accès pour voir la performance du site.</p><button class="btn" data-go="leads">Se connecter</button></div>'; return; }
    if (anErr) { box.innerHTML = `<div class="card"><p class="err">${esc(anErr)}</p></div>`; return; }
    if (!an) return;
    const T = an.totals, ctr = pct(T.click, T.view);
    const arts1 = an.pages.filter(p => /\/blog-/.test(p.k)).slice(0, 8);
    box.innerHTML = `${an.demo ? '<p class="demo-note">Données de démonstration : les vrais chiffres s\'afficheront quand le script Google sera relié.</p>' : ""}
      <div class="kpis">${kpiT(nf(T.view), "Pages vues", trend(T.view, an.prev.view), "hl") + kpiT(nf(T.click), "Clics vers les partenaires", trend(T.click, an.prev.click)) + kpiT(ctr + " %", "Taux de clic") +
        kpiT(nf(T.search), "Recherches lancées") + kpiT(nf(an.leads.period), "Demandes clients", trend(an.leads.period, an.prev.lead)) + kpiT(nf(an.newsletter.period), `Inscrits newsletter (${nf(an.newsletter.total)} au total)`)}</div>
      <div class="card"><h2>Ce qu'il faut retenir</h2><ul class="ins">${insights(an).map(([c, t, h]) => `<li class="${c}"><span aria-hidden="true">${c === "good" ? "✓" : c === "warn" ? "!" : "i"}</span><div>${esc(t)}${h ? `<small>${esc(h)}</small>` : ""}</div></li>`).join("")}</ul></div>
      <div class="card chartbox"><h2>Pages vues par jour</h2>${chart(an.perDay)}</div>
      <div class="grid2">
        <div class="card" style="overflow-x:auto"><h2>Pages les plus vues</h2>${an.pages.length ? `<table class="tbl num"><thead><tr><th>Page</th><th>Vues</th><th>Clics</th><th>Taux</th></tr></thead><tbody>${an.pages.slice(0, 12).map(p => { const [n, l] = pageName(p.k); return `<tr><td>${esc(n)} <span class="lg">${B.LANG[l]}</span></td><td>${nf(p.v)}</td><td>${nf(p.c)}</td><td>${p.v ? pct(p.c || 0, p.v) + " %" : "—"}</td></tr>`; }).join("")}</tbody></table>` : '<p class="mute">Pas encore de données.</p>'}</div>
        <div class="card"><h2>Clics par partenaire</h2>${hbars(an.partners, "c", r => PNAME[r.k] || r.k, r => nf(r.c))}</div>
      </div>
      <div class="grid2">
        <div class="card"><h2>Articles les plus lus</h2>${hbars(arts1, "v", r => pageName(r.k)[0], r => nf(r.v) + " vues")}</div>
        <div class="card"><h2>D'où viennent les visiteurs</h2>${hbars(an.sources, "v", r => r.k === "direct" ? "Accès direct" : r.k, r => pct(r.v, T.view) + " %")}</div>
      </div>
      <div class="grid2">
        <div class="card"><h2>Langues</h2>${hbars(an.langs, "v", r => ({ fr: "Français", ar: "Arabe", en: "Anglais", es: "Espagnol" })[r.k] || r.k, r => pct(r.v, T.view) + " %")}</div>
        <div class="card"><h2>Appareils</h2>${hbars(an.devices, "v", r => r.k === "mobile" ? "Téléphone" : "Ordinateur", r => pct(r.v, T.view) + " %")}</div>
      </div>
      <p class="mute small">Mesure anonyme, sans cookie : une visite compte une page vue. Données ${an.demo ? "fictives" : "mises à jour toutes les 5 minutes"}. Les commissions sont dans l'onglet Affiliation.</p>`;
    const svg = box.querySelector(".chart"), tip = box.querySelector(".tip");
    if (svg) {
      svg.addEventListener("mousemove", e => { const g = e.target.closest(".bar"); if (!g) { tip.hidden = true; return; }
        for (const x of svg.querySelectorAll(".bar.on")) x.classList.remove("on"); g.classList.add("on");
        const r = box.querySelector(".chartbox").getBoundingClientRect(); tip.textContent = g.dataset.tip; tip.hidden = false;
        tip.style.left = Math.min(e.clientX - r.left + 12, r.width - tip.offsetWidth - 8) + "px"; tip.style.top = (e.clientY - r.top - 40) + "px"; });
      svg.addEventListener("mouseleave", () => { tip.hidden = true; for (const x of svg.querySelectorAll(".bar.on")) x.classList.remove("on"); });
    }
  };
  // Vue d'ensemble : résumé de l'audience
  const renderOv = () => {
    const o = $("#ov-audience"); if (!an) { o.hidden = true; return; }
    const T = an.totals; o.hidden = false;
    o.innerHTML = `<div class="ch"><h2>Audience (${an.days} jours)${an.demo ? " · démonstration" : ""}</h2><button class="lnk" data-go="stats">Voir l'analyse</button></div>
      <div class="kpis mini">${kpiT(nf(T.view), "Pages vues", trend(T.view, an.prev.view)) + kpiT(nf(T.click), "Clics partenaires", trend(T.click, an.prev.click)) + kpiT(pct(T.click, T.view) + " %", "Taux de clic") + kpiT(nf(an.newsletter.total), "Inscrits newsletter")}</div>
      ${!an.demo && !an.config.hook ? '<p class="mute small">Astuce : ajoutez DEPLOY_HOOK dans le script Google pour publier vos articles en un clic.</p>' : ""}`;
  };
  $("#an-days").addEventListener("click", e => {
    const b = e.target.closest("[data-d]"); if (!b) return;
    anDays = Number(b.dataset.d); for (const x of $("#an-days").children) x.setAttribute("aria-pressed", String(x === b)); loadAn();
  });
  $("#an-reload").addEventListener("click", loadAn);

  // ---------- Démarrage
  (async () => {
    try { site = (await (await fetch("articles.json", { cache: "no-store" })).json()).articles || []; } catch (e) { site = []; }
    await loadArts(); loadAn();
  })();
  B.onLogin.push(() => { loadArts(); loadAn(); });
})();
