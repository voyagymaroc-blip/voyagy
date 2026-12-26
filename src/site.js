{
  const V = window.VOYAGY, wrap = V.wrap;
  // Les recherches passent par un vrai lien de la page, comme un clic normal : nouvel onglet, et visible par le script Travelpayouts.
  const go = url => {
    const a = document.createElement("a"); a.href = url; a.target = "_blank"; a.rel = "sponsored nofollow noopener"; a.hidden = true;
    document.body.append(a); a.click(); setTimeout(() => a.remove(), 1000);
  };
  const enc = encodeURIComponent;
  const hotel = (q, i, o, n) => wrap("booking", "https://www.booking.com/searchresults.html?ss=" + enc(q) +
    (i ? "&checkin=" + i : "") + (o ? "&checkout=" + o : "") + "&group_adults=" + (n || 2));

  // Voitures (page de la ville) et transferts (page du pays), dans la langue du visiteur quand le partenaire la propose
  const LG = document.documentElement.lang;
  const car = k => V.car(k, "voiture_" + k.split("/").pop());
  const ride = k => wrap("kiwitaxi", "https://kiwitaxi.com/" + (LG === "ar" ? "en" : LG) + "/" + k, "transfert_" + k);

  // Menu mobile
  const b = document.getElementById("burger"), m = document.getElementById("menu");
  if (b && m) b.addEventListener("click", () => { const o = b.getAttribute("aria-expanded") === "true"; b.setAttribute("aria-expanded", String(!o)); m.classList.toggle("open", !o); });

  // Onglets de recherche
  const tabs = [...document.querySelectorAll("[role=tab][data-tab]")];
  const show = t => {
    for (const x of tabs) { const on = x.dataset.tab === t; x.setAttribute("aria-selected", String(on)); x.tabIndex = on ? 0 : -1; }
    for (const f of document.querySelectorAll("form.sf")) f.hidden = f.dataset.tab !== t;
  };
  for (const x of tabs) x.addEventListener("click", () => show(x.dataset.tab));
  // Clavier : flèches, Début et Fin pour passer d'un onglet à l'autre (modèle WAI-ARIA)
  for (const x of tabs) x.addEventListener("keydown", e => {
    const i = tabs.indexOf(x), rtl = document.dir === "rtl" || document.documentElement.dir === "rtl";
    const n = { ArrowRight: rtl ? i - 1 : i + 1, ArrowLeft: rtl ? i + 1 : i - 1, Home: 0, End: tabs.length - 1 }[e.key];
    if (n === undefined) return;
    e.preventDefault(); const y = tabs[(n + tabs.length) % tabs.length]; show(y.dataset.tab); y.focus();
  });
  if (tabs.length) show((tabs.find(x => x.getAttribute("aria-selected") === "true") || tabs[0]).dataset.tab);

  // Dates par défaut : dans 14 jours, 3 nuits
  const iso = d => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  const hi = document.getElementById("h-in"), ho = document.getElementById("h-out");
  if (hi && ho) {
    const a = new Date(); a.setDate(a.getDate() + 14); const z = new Date(a); z.setDate(z.getDate() + 3);
    hi.value = iso(a); ho.value = iso(z); hi.min = iso(new Date());
    hi.addEventListener("change", () => { if (ho.value <= hi.value) { const d = new Date(hi.value + "T12:00"); d.setDate(d.getDate() + 1); ho.value = iso(d); } });
  }

  const on = (id, fn) => { const f = document.getElementById(id); if (f) f.addEventListener("submit", e => { e.preventDefault(); fn(); }); };
  const val = id => (document.getElementById(id)?.value || "").trim();
  on("f-hotel", () => go(hotel(val("h-dest"), val("h-in"), val("h-out"), val("h-n"))));
  on("f-act", () => go(V.act(val("a-dest"), "recherche_activites")));
  on("f-cruise", () => go(V.link("expedia_croisieres")));
  const kr = document.getElementById("k-ride"), isRide = () => !!kr?.checked;
  for (const r of document.querySelectorAll("input[name=move]")) r.addEventListener("change", () => {
    document.getElementById("k-cityl").hidden = isRide(); document.getElementById("k-countryl").hidden = !isRide();
    const bt = document.querySelector("#f-car .btn"); bt.textContent = isRide() ? bt.dataset.rideLabel : bt.dataset.rent;
  });
  on("f-car", () => go(isRide() ? ride(val("k-country")) : car(val("k-city"))));
  on("f-esim", () => go(V.link("airalo")));

  // Vols (format Aviasales : ORIG + JJMM + DEST + JJMM retour + nb adultes)
  const flat = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[أإآ]/g, "ا").trim();
  const code = v => {
    const m = v.toUpperCase().match(/\(([A-Z]{3})\)\s*$/) || v.trim().toUpperCase().match(/^([A-Z]{3})$/);
    if (m) return m[1];
    // nom de ville tapé sans choisir dans la liste
    const o = v.trim() && [...document.querySelectorAll("#dl-from option,#dl-to option")].find(x => flat(x.value.replace(/\s*\([A-Z]{3}\)$/, "")) === flat(v));
    return o ? o.value.match(/\(([A-Z]{3})\)$/)[1] : "";
  };
  const ddmm = d => d ? d.slice(8, 10) + d.slice(5, 7) : "";
  const flight = (o, d, out, ret, n) => wrap("aviasales", "https://www.aviasales.com/search/" + o + ddmm(out) + d + ddmm(ret) + (n || 1));
  window.voyagyLinks = { flight, hotel };
  const vo = document.getElementById("v-out"), vr = document.getElementById("v-ret"), rl = document.getElementById("v-retl");
  if (vo && vr) {
    const a = new Date(); a.setDate(a.getDate() + 21); const z = new Date(a); z.setDate(z.getDate() + 7);
    vo.value = iso(a); vr.value = iso(z); vo.min = vr.min = iso(new Date());
    vo.addEventListener("change", () => { if (vr.value && vr.value < vo.value) vr.value = vo.value; });
    for (const r of document.querySelectorAll("input[name=trip]")) r.addEventListener("change", () => {
      const ow = document.getElementById("t-ow").checked; rl.style.visibility = ow ? "hidden" : "visible"; vr.disabled = ow;
    });
  }
  on("f-flight", () => {
    const o = code(val("v-from")), d = code(val("v-to")), err = document.getElementById("v-err");
    if (!o || !d || o === d) { err.hidden = false; return; }
    err.hidden = true;
    const ow = document.getElementById("t-ow").checked;
    go(flight(o, d, val("v-out"), ow ? "" : val("v-ret"), val("v-n")));
  });
  for (const a of document.querySelectorAll("[data-route]")) {
    const [o, d] = a.dataset.route.split("-");
    const x = new Date(); x.setDate(x.getDate() + 30); const y = new Date(x); y.setDate(y.getDate() + 7);
    a.href = flight(o, d, iso(x), iso(y), 1); a.target = "_blank"; a.rel = "sponsored nofollow noopener";
  }

  // Villes populaires
  for (const a of document.querySelectorAll("[data-q]")) a.addEventListener("click", e => {
    e.preventDefault(); const q = a.dataset.q;
    const active = document.querySelector("[role=tab][aria-selected=true]")?.dataset.tab || "hotel";
    const label = a.dataset.label || q;
    if (active === "flight" && a.dataset.iata) { document.getElementById("v-to").value = label + " (" + a.dataset.iata + ")"; }
    else if (active === "car") {
      const o = !isRide() && [...document.getElementById("k-city").options].find(x => x.value.endsWith("/" + q.toLowerCase()));
      if (o) o.selected = true;
    }
    else if (active === "act") { document.getElementById("a-dest").value = label; } else { show("hotel"); document.getElementById("h-dest").value = label; }
  });
  for (const a of document.querySelectorAll("[data-act]")) {
    a.href = V.act(a.dataset.act, "activites_" + a.dataset.act); a.target = "_blank"; a.rel = "sponsored nofollow noopener";
  }
  for (const a of document.querySelectorAll("a[data-car],a[data-ride]")) {
    a.href = a.dataset.car ? car(a.dataset.car) : ride(a.dataset.ride); a.target = "_blank"; a.rel = "sponsored nofollow noopener";
  }
  for (const a of document.querySelectorAll("[data-city]")) {
    a.href = hotel(a.dataset.city); a.target = "_blank"; a.rel = "sponsored nofollow noopener";
  }
}

/* ===== Version moderne ===== */
{
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  // Header qui rétrécit
  const hdr = document.querySelector("header.top");
  const onScroll = () => hdr && hdr.classList.toggle("small", scrollY > 40);
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  // Carrousels
  for (const b of document.querySelectorAll(".cnav button")) b.addEventListener("click", () => {
    const t = document.getElementById(b.dataset.for); if (!t) return;
    const step = (t.firstElementChild?.getBoundingClientRect().width || 280) + 18;
    t.scrollBy({ left: step * Number(b.dataset.dir) * (document.dir === "rtl" ? -1 : 1), behavior: reduce ? "auto" : "smooth" });
  });
  for (const t of document.querySelectorAll(".track")) t.addEventListener("keydown", e => {
    if (e.key === "ArrowRight" || e.key === "ArrowLeft") { e.preventDefault(); t.scrollBy({ left: (e.key === "ArrowRight" ? 1 : -1) * 300 }); }
  });
  // Navigation mobile : page active
  const page = p => p.replace(/(index)?\.html$/, ""), here = page(location.pathname);
  for (const a of document.querySelectorAll(".bnav a")) if (page(a.pathname) === here) a.setAttribute("aria-current", "page");
  // Apparition au défilement
  if (!reduce && "IntersectionObserver" in window) {
    document.documentElement.classList.add("js");
    const els = document.querySelectorAll(".steps li, .posts>*");
    const io = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }, { rootMargin: "0px 0px -8% 0px" });
    els.forEach((el, i) => { el.setAttribute("data-rv", ""); el.style.transitionDelay = (i % 4) * 70 + "ms"; io.observe(el); });
  }
}

/* ===== En-tête : langue + onglets par ancre ===== */
{
  const lb = document.getElementById("langbtn"), lm = document.getElementById("langmenu");
  if (lb && lm) {
    lb.addEventListener("click", e => { e.stopPropagation(); const o = lm.hidden; lm.hidden = !o; lb.setAttribute("aria-expanded", String(o)); });
    document.addEventListener("click", () => { lm.hidden = true; lb.setAttribute("aria-expanded", "false"); });
    lm.addEventListener("click", e => e.stopPropagation());
  }

  // Devise : affichée à côté de la langue, envoyée aux partenaires, utilisée par le calculateur de budget
  const cs = document.getElementById("cursel"), V0 = window.VOYAGY;
  if (cs && V0 && V0.currency) {
    const lang = document.documentElement.lang;
    let dn = null; try { dn = new Intl.DisplayNames([lang], { type: "currency" }); } catch (e) {}
    for (const o of cs.options) if (dn) o.textContent = o.value + " – " + dn.of(o.value);
    const label = () => { for (const s of document.querySelectorAll("[data-cur-label]")) s.textContent = V0.currency(); };
    cs.value = V0.currency(); label();
    cs.addEventListener("change", () => {
      try { localStorage.setItem("voyaveo-cur", cs.value); } catch (e) {}
      label(); V0.applyLinks && V0.applyLinks();
      document.dispatchEvent(new CustomEvent("voyagy:currency", { detail: cs.value }));
    });
    // Première visite : on propose de confirmer ou de choisir la devise
    let chosen = null; try { chosen = localStorage.getItem("voyaveo-cur"); } catch (e) {}
    const bd = document.body.dataset;
    if (!chosen && bd.curask) {
      const [title, sub, use, other, close] = bd.curask.split("|");
      const sym = c => { try { return new Intl.NumberFormat(document.documentElement.lang, { style: "currency", currency: c, currencyDisplay: "narrowSymbol" }).formatToParts(0).find(x => x.type === "currency").value; } catch (e) { return c; } };
      const name = c => { const o = [...cs.options].find(x => x.value === c); return o ? o.textContent.replace(/^[A-Z]{3}\s*–\s*/, "") : c; };
      let cur = V0.currency();
      const box = document.createElement("div");
      box.className = "curask"; box.setAttribute("role", "dialog"); box.setAttribute("aria-labelledby", "curask-t");
      box.innerHTML = '<button type="button" class="ca-x"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>' +
        '<div class="ca-h"><span class="ca-sym"></span><div><strong id="curask-t"></strong><p></p></div></div>' +
        '<button type="button" class="btn ca-use"></button>' +
        '<button type="button" class="ca-more" aria-expanded="false"></button>' +
        '<div class="ca-grid" hidden></div>';
      box.querySelector(".ca-x").setAttribute("aria-label", close);
      box.querySelector("strong").textContent = title;
      box.querySelector("p").textContent = sub;
      box.querySelector(".ca-more").textContent = other;
      const grid = box.querySelector(".ca-grid");
      for (const o of cs.options) {
        const b = document.createElement("button"); b.type = "button"; b.className = "ca-c"; b.dataset.c = o.value;
        b.innerHTML = "<b></b><span></span>"; b.querySelector("b").textContent = o.value; b.querySelector("span").textContent = name(o.value);
        grid.appendChild(b);
      }
      const paint = () => {
        box.querySelector(".ca-sym").textContent = sym(cur);
        box.querySelector(".ca-use").textContent = use + " " + cur + " · " + name(cur);
        for (const b of grid.children) b.setAttribute("aria-pressed", b.dataset.c === cur);
      };
      const done = c => {
        cs.value = c; cs.dispatchEvent(new Event("change"));
        box.classList.add("out"); setTimeout(() => box.remove(), 200);
        document.removeEventListener("keydown", esc);
      };
      const esc = e => { if (e.key === "Escape") done(cur); };
      document.addEventListener("keydown", esc);
      box.querySelector(".ca-x").addEventListener("click", () => done(cur));
      box.querySelector(".ca-use").addEventListener("click", () => done(cur));
      box.querySelector(".ca-more").addEventListener("click", e => {
        const open = grid.hidden; grid.hidden = !open; e.currentTarget.setAttribute("aria-expanded", open);
      });
      grid.addEventListener("click", e => { const b = e.target.closest(".ca-c"); if (b) { cur = b.dataset.c; paint(); done(cur); } });
      paint();
      setTimeout(() => document.body.appendChild(box), 900);
    }
  }

  // Taux de change indicatifs du jour (base euro), gardés 12 h dans le navigateur
  let ratesP = null;
  const getRates = () => ratesP || (ratesP = (() => {
    try { const r = JSON.parse(localStorage.getItem("voyaveo-rates") || "null"); if (r && Date.now() - r.t < 12 * 36e5) return Promise.resolve(r.rates); } catch (e) {}
    return fetch("https://open.er-api.com/v6/latest/EUR").then(r => r.json()).then(j => {
      if (!j || !j.rates) return null;
      try { localStorage.setItem("voyaveo-rates", JSON.stringify({ t: Date.now(), rates: j.rates })); } catch (e) {}
      return j.rates;
    }).catch(() => null);
  })());
  const loc = { fr: "fr-FR", ar: "ar-MA", en: "en-GB", es: "es-ES" }[document.documentElement.lang] || "fr-FR";
  if (V0) V0.rates = getRates;   // partagé avec le calculateur de budget (taux base euro)
  const money = (n, c) => { try { return new Intl.NumberFormat(loc, { style: "currency", currency: c, maximumFractionDigits: 0 }).format(n); } catch (e) { return Math.round(n) + " " + c; } };

  // Montants : équivalent dans la devise du visiteur
  const amts = document.querySelectorAll(".amt");
  if (amts.length && V0 && V0.currency) {
    const show = rates => {
      const c = V0.currency();
      for (const a of amts) {
        let eq = a.nextElementSibling && a.nextElementSibling.classList.contains("amt-eq") ? a.nextElementSibling : null;
        const from = a.dataset.c, v = Number(a.dataset.v);
        if (!rates || from === c || !rates[from] || !rates[c] || !v) { if (eq) eq.remove(); continue; }
        if (!eq) { eq = document.createElement("small"); eq.className = "amt-eq"; a.after(eq); }
        eq.textContent = " (≈ " + money(v / rates[from] * rates[c], c) + ")";
      }
    };
    getRates().then(show);
    document.addEventListener("voyagy:currency", () => getRates().then(show));
  }

  // Prix des vols du moment (Aviasales via /api/prices), affichés dans la devise du visiteur
  const rlinks = [...document.querySelectorAll("a[data-route]")].filter(a => /^[A-Z]{3}-[A-Z]{3}$/.test(a.dataset.route));
  if (rlinks.length && V0 && V0.currency) {
    const L = { fr: ["dès", "Prix aller-retour le plus bas trouvé récemment, à confirmer chez le partenaire"],
                ar: ["ابتداءً من", "أدنى سعر ذهاب وإياب وُجد مؤخراً، يُؤكَّد لدى الشريك"],
                en: ["from", "Lowest recent return fare found, to be confirmed with the partner"],
                es: ["desde", "Precio de ida y vuelta más bajo encontrado recientemente, a confirmar con el socio"] }[document.documentElement.lang] || ["dès", ""];
    const routes = [...new Set(rlinks.map(a => a.dataset.route))].slice(0, 24);
    let prices = null;
    const paint = rates => {
      if (!prices) return;
      const c = V0.currency();
      for (const a of rlinks) {
        const p = prices[a.dataset.route];
        let b = a.querySelector(".fprice");
        if (!p) { if (b) b.remove(); continue; }
        const v = rates && rates[p.cur] && rates[c] ? p.price / rates[p.cur] * rates[c] : p.price;
        const cur = rates && rates[p.cur] && rates[c] ? c : p.cur;
        if (!b) { b = document.createElement("small"); b.className = "fprice"; b.title = L[1]; a.appendChild(b); }
        b.textContent = L[0] + " " + money(v, cur);
      }
    };
    fetch("/api/prices?routes=" + routes.join(","), { headers: { accept: "application/json" } })
      .then(r => r.ok ? r.json() : null).then(j => { if (j && typeof j === "object") { prices = j; getRates().then(paint); } }).catch(() => {});
    document.addEventListener("voyagy:currency", () => getRates().then(paint));
  }
  const MAP = { vols: "flight", "recherche-hotels": "hotel", activites: "act", voitures: "car", esim: "esim", croisieres: "cruise" };
  const openTab = () => {
    const t = MAP[location.hash.slice(1)]; const s = document.getElementById("search");
    if (!t || !s) return;
    document.getElementById("tab-" + t)?.click();
    s.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });
  };
  addEventListener("hashchange", openTab); if (location.hash) setTimeout(openTab, 50);
  const m = document.getElementById("menu");
  if (m) for (const a of m.querySelectorAll("a")) a.addEventListener("click", () => { m.classList.remove("open"); document.getElementById("burger")?.setAttribute("aria-expanded", "false"); });
}

/* ===== Langue : mémoriser le choix ===== */
{
  const KEY = "voyaveo-lang", LANGS = ["fr", "ar", "en", "es"];
  const store = { get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } },
                  set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} } };
  for (const a of document.querySelectorAll("[data-setlang]")) a.addEventListener("click", () => store.set(a.dataset.setlang));
  // Retour sur le site depuis l'extérieur (lien, favori) : on rouvre la langue choisie la dernière fois.
  // Aucune détection automatique : les moteurs de recherche voient toujours chaque langue à sa propre adresse.
  const cur = document.documentElement.lang, saved = store.get();
  let internal = false; try { internal = !!document.referrer && new URL(document.referrer).origin === location.origin; } catch (e) {}
  if (saved && saved !== cur && LANGS.includes(saved) && !internal && !/[?&]lang=keep/.test(location.search)) {
    const alt = document.querySelector('[data-setlang="' + saved + '"]');
    if (alt) location.replace(alt.href + location.hash);
  }
}

/* ===== Blog : filtre par thème ===== */
{
  const chips = document.querySelectorAll(".chips .chip"), posts = document.querySelectorAll(".blist .bpost"), empty = document.querySelector(".bempty");
  for (const c of chips) c.addEventListener("click", () => {
    for (const x of chips) x.setAttribute("aria-pressed", String(x === c));
    let n = 0;
    for (const p of posts) { const show = !c.dataset.filter || p.dataset.cat === c.dataset.filter; p.hidden = !show; if (show) n++; }
    if (empty) empty.hidden = n > 0;
  });
}

/* ===== Mesure d'audience (Google Analytics 4, seulement après accord) ===== */
{
  const V = window.VOYAGY || {}, id = (V.ga4Id || "").trim(), KEY = "voyaveo-consent";
  const get = () => { try { return localStorage.getItem(KEY); } catch (e) { return null; } };
  const set = v => { try { localStorage.setItem(KEY, v); } catch (e) {} };
  const load = () => {
    if (window.gtag) return;
    const s = document.createElement("script"); s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(id);
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || []; window.gtag = function () { dataLayer.push(arguments); };
    gtag("js", new Date()); gtag("config", id, { anonymize_ip: true, cookie_expires: 34128000 });   // 13 mois au plus
  };
  // Refus : on efface les cookies Google Analytics éventuellement déposés auparavant
  const wipe = () => {
    for (const c of document.cookie.split(";")) {
      const n = c.split("=")[0].trim();
      if (/^_ga/.test(n)) for (const d of ["", location.hostname, "." + location.hostname.replace(/^www\./, "")])
        document.cookie = n + "=; Max-Age=0; path=/" + (d ? "; domain=" + d : "");
    }
  };
  // Page Cookies : affiche le choix actuel et permet d'en changer
  const st = document.querySelector("[data-consent-state]");
  if (st) { const c = get(); st.textContent = c === "yes" ? st.dataset.yes : c === "no" ? st.dataset.no : st.dataset.none; }
  for (const b of document.querySelectorAll("[data-consent-reset]")) b.addEventListener("click", () => {
    try { localStorage.removeItem(KEY); } catch (e) {}
    location.reload();
  });
  if (id) {
    const c = get();
    if (c === "yes") { if (document.prerendering) document.addEventListener("prerenderingchange", load, { once: true }); else load(); }
    else if (c === "no") wipe();
    else {
      const b = document.body.dataset, bar = document.createElement("div");
      bar.className = "consent"; bar.setAttribute("role", "dialog");
      bar.innerHTML = '<p></p><div><button type="button" class="btn" data-c="yes"></button><button type="button" class="btn alt" data-c="no"></button></div>';
      bar.querySelector("p").textContent = (b.consent || "") + " ";
      if (b.consentMore) { const a = document.createElement("a"); a.href = b.consentHref || "cookies.html"; a.textContent = b.consentMore; bar.querySelector("p").appendChild(a); }
      bar.querySelector('[data-c=yes]').textContent = b.consentYes || "OK";
      bar.querySelector('[data-c=no]').textContent = b.consentNo || "Non";
      bar.addEventListener("click", e => { const v = e.target.dataset && e.target.dataset.c; if (!v) return; set(v); bar.remove(); if (v === "yes") load(); else wipe(); });
      document.body.appendChild(bar);
    }
  }
  // Événements utiles au tableau de bord : clics vers les partenaires, recherches, demandes
  // + mesure anonyme Voyaveo (back-office Google Sheets) : sans cookie, sans identifiant, sans adresse IP
  const ep = (V.leadsEndpoint || "").trim(), T = { page_view: "view", affiliate_click: "click", partner_search: "search", generate_lead: "lead", sign_up: "newsletter" };
  const src = (() => {
    try { const u = new URLSearchParams(location.search).get("utm_source"); if (u) return u.slice(0, 40);
      const r = document.referrer && new URL(document.referrer).hostname.replace(/^www\./, ""); return r && r !== location.hostname ? r : "direct"; } catch (e) { return "direct"; }
  })();
  const own = (name, p) => {
    if (!ep || !T[name] || /^\/admin\//.test(location.pathname) || navigator.webdriver) return;
    const x = { t: T[name], p: location.pathname.replace(/(index)?\.html$/, ""), l: document.documentElement.lang, pa: (p && (p.partner || p.search_type || p.method)) || "", it: (p && (p.item || p.destination)) || "", s: src, d: matchMedia("(max-width:760px)").matches ? "m" : "o" };
    const body = JSON.stringify({ action: "track", e: [x] });
    try { if (!(navigator.sendBeacon && navigator.sendBeacon(ep, new Blob([body], { type: "text/plain;charset=utf-8" })))) fetch(ep, { method: "POST", body, keepalive: true, mode: "no-cors" }); } catch (e) {}
  };
  const ev = (name, p) => { own(name, p); if (window.gtag) gtag("event", name, Object.assign({ language: document.documentElement.lang, page_path: location.pathname }, p)); };
  // Page préparée avant le clic : la visite n'est comptée que si le visiteur l'ouvre vraiment
  if (document.prerendering) document.addEventListener("prerenderingchange", () => own("page_view"), { once: true });
  else own("page_view");
  document.addEventListener("click", e => {
    const a = e.target.closest && e.target.closest("[data-aff],[data-route],[data-city],[data-act],a[data-car],a[data-ride]");
    if (a) ev("affiliate_click", { partner: a.dataset.aff || (a.dataset.route ? "aviasales" : a.dataset.act ? V.actPartner() : a.dataset.car ? V.carPartner() : a.dataset.ride ? "kiwitaxi" : "booking"), item: a.dataset.aff || a.dataset.car || a.dataset.ride || a.dataset.route || a.dataset.act || a.dataset.city });
  });
  for (const f of document.querySelectorAll("form.sf")) f.addEventListener("submit", () => ev("partner_search", { search_type: f.dataset.tab }));
  window.voyagyEvent = ev;
}

/* ===== Formulaire « Planifier mon voyage » : envoi au back-office (Google Sheets) si leadsEndpoint est réglé, sinon e-mail préparé ===== */
{
  const f = document.getElementById("plan");
  if (f) f.addEventListener("submit", async e => {
    e.preventDefault();
    const V = window.VOYAGY || {}, ep = (V.leadsEndpoint || "").trim(), ok = document.getElementById("plan-ok"), err = document.getElementById("plan-err");
    ok.hidden = err.hidden = true;
    if (f.site && f.site.value) return;                          // robot
    for (const el of f.querySelectorAll("[required]")) if (!el.value.trim()) { el.focus(); el.reportValidity(); return; }
    if (f.email.value && !f.email.checkValidity()) { f.email.reportValidity(); return; }
    const dest = (f.elements.destination || {}).value || "";
    if (ep) {
      if (f.consentement && !f.consentement.checked) { err.textContent = f.dataset.need; err.hidden = false; return; }
      const d = { action: "create", consentement: "oui", lang: document.documentElement.lang, page: location.pathname };
      for (const k of ["nom", "telephone", "email", "destination", "date_depart", "nuits", "voyageurs", "budget", "message"]) d[k] = String((f.elements[k] || {}).value || "").trim();
      d.services = [...f.querySelectorAll('input[name="services"]:checked')].map(c => c.value).join(", ");
      const btn = f.querySelector('button[type="submit"]'); btn.disabled = true;
      try {
        const r = await fetch(ep, { method: "POST", headers: { "content-type": "text/plain;charset=utf-8" }, body: JSON.stringify(d) });
        const j = await r.json(); if (!j.ok) throw new Error(j.error);
        f.reset(); ok.hidden = false; ok.scrollIntoView({ block: "center", behavior: "smooth" });
        window.voyagyEvent && window.voyagyEvent("generate_lead", { destination: dest });
      } catch (x) { err.textContent = f.dataset.err; err.hidden = false; }
      btn.disabled = false;
      return;
    }
    const lines = [], seen = new Set();
    for (const el of f.elements) {
      if (!el.name || seen.has(el.name) || el.name === "site" || el.name === "consentement") continue;
      seen.add(el.name);
      let v;
      if (el.type === "checkbox") v = [...f.querySelectorAll(`input[name="${el.name}"]:checked`)].map(c => c.nextElementSibling ? c.nextElementSibling.textContent.trim() : c.value).join(", ");
      else v = String(el.value || "").trim();
      if (!v) continue;
      const box = el.closest("fieldset"), lab = el.closest("label");
      const name = box && el.type === "checkbox" ? box.querySelector("legend").textContent : lab ? lab.firstChild.textContent : el.name;
      lines.push(name.trim() + " : " + v);
    }
    location.href = "mailto:" + f.dataset.mail + "?subject=" + encodeURIComponent(f.dataset.subject || "") + "&body=" + encodeURIComponent(lines.join("\n"));
    ok.hidden = false;
    window.voyagyEvent && window.voyagyEvent("generate_lead", { destination: dest });
  });
}

/* ===== Lettre Voyaveo (newsletter) : Google Sheets si leadsEndpoint est réglé, sinon e-mail préparé ===== */
{
  const f = document.getElementById("nl");
  if (f) f.addEventListener("submit", async e => {
    e.preventDefault();
    const V = window.VOYAGY || {}, msg = f.querySelector(".nl-msg"), btn = f.querySelector("button");
    const email = f.email.value.trim(), say = (t, ok) => { msg.textContent = t; msg.hidden = false; msg.classList.toggle("ok", !!ok); };
    if (f.site.value) return;                                    // robot
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { f.email.focus(); f.email.reportValidity(); return; }
    if (f.consent && !f.consent.checked) return say(f.dataset.need);
    const ep = (V.leadsEndpoint || "").trim(), lang = document.documentElement.lang;
    const prenom = (f.prenom ? f.prenom.value.trim() : ""), dsel = f.depart, depart = dsel && dsel.value ? dsel.value + " – " + dsel.options[dsel.selectedIndex].text.split(" : ").pop() : "";
    const envies = [...f.querySelectorAll('input[name="envies"]:checked')].map(c => c.value + " (" + c.nextElementSibling.textContent + ")");
    if (!ep) {
      if (!V.contactEmail) return say(f.dataset.err);
      location.href = "mailto:" + V.contactEmail + "?subject=" + encodeURIComponent("Inscription à la lettre Voyaveo") + "&body=" + encodeURIComponent("Bonjour,\n\nJe souhaite recevoir la lettre Voyaveo.\n\nMon e-mail : " + email + (prenom ? "\nPrénom : " + prenom : "") + "\nDépart : " + (depart || "peu importe") + "\nEnvies : " + (envies.join(", ") || "tout") + "\nLangue : " + lang + "\nPage : " + location.pathname + "\n\nJ'accepte de la recevoir et je peux me désinscrire à tout moment.");
      return say(f.dataset.okmail, true);
    }
    btn.disabled = true;
    try {
      const r = await fetch(ep, { method: "POST", headers: { "content-type": "text/plain;charset=utf-8" },
        body: JSON.stringify({ action: "newsletter", email, prenom, depart, envies: envies.join(", "), lang, page: location.pathname, consentement: "oui" }) });
      const j = await r.json();
      if (!j.ok) throw new Error(j.error);
      f.reset(); say(f.dataset.ok, true);
      window.voyagyEvent && window.voyagyEvent("sign_up", { method: "newsletter" });
    } catch (x) { say(f.dataset.err); }
    btn.disabled = false;
  });
}

/* ===== Pages préparées avant le clic ===== */
{
  // Si la devise, la langue ou le choix des cookies a changé depuis la préparation, on recharge la page
  const snap = () => { try { return ["voyaveo-cur", "voyaveo-consent", "voyaveo-lang"].map(k => localStorage.getItem(k)).join("|"); } catch (e) { return ""; } };
  if (document.prerendering) { const s = snap(); document.addEventListener("prerenderingchange", () => { if (snap() !== s) location.reload(); }, { once: true }); }
  // Safari et Firefox : on télécharge la page dès que le doigt ou la souris touche le lien
  if (!(HTMLScriptElement.supports && HTMLScriptElement.supports("speculationrules"))) {
    const seen = new Set([location.pathname]);
    const get = e => {
      const a = e.target.closest && e.target.closest("a[href]");
      if (!a || a.origin !== location.origin || a.target === "_blank" || a.dataset.aff || seen.has(a.pathname) || /^\/(admin|api|assets)\//.test(a.pathname)) return;
      seen.add(a.pathname);
      fetch(a.pathname + a.search, { credentials: "same-origin", headers: { accept: "text/html" } }).catch(() => {});
    };
    document.addEventListener("touchstart", get, { passive: true }); document.addEventListener("mouseover", get, { passive: true });
  }
}
