/* ===== Assistant voyage (IA) =====
   Affiché seulement si /api/assistant répond (fonction Cloudflare Pages + clé ANTHROPIC_API_KEY).
   La discussion reste dans l'onglet (sessionStorage). Les offres deviennent des liens affiliés Voyaveo. */
{
  const box = document.getElementById("ai");
  const V = window.VOYAGY || {};
  const API = "/api/assistant", KEY = "voyaveo-ai";
  if (box && location.protocol !== "file:") fetch(API).then(r => r.ok ? r.json() : {}).then(j => { if (j.ok) start(); }).catch(() => {});

  function start() {
    box.hidden = false;
    const $ = id => document.getElementById(id);
    const panel = $("ai-panel"), openB = $("ai-open"), log = $("ai-log"), form = $("ai-form"), q = $("ai-q"), sugg = $("ai-sugg");
    const LG = document.documentElement.lang, KINDS = JSON.parse(box.dataset.kinds || "{}");
    const hello = log.innerHTML;
    const wrap = (k, url, place) => V.wrap ? V.wrap(k, url, place) : url;
    const enc = encodeURIComponent;
    const day = n => { const d = new Date(); d.setDate(d.getDate() + n); return d; };
    const ddmm = d => String(d.getDate()).padStart(2, "0") + String(d.getMonth() + 1).padStart(2, "0");
    const PARTNER = { flight: "aviasales", hotel: "booking", activity: "getyourguide", car: "discovercars", transfer: "kiwitaxi", cruise: "expedia", insurance: "ekta", esim: "airalo" };

    // Offre -> lien (affilié quand le lien du partenaire est réglé dans affiliates.js)
    const href = o => {
      const place = "assistant_" + o.kind;
      switch (o.kind) {
        case "flight": return wrap("aviasales", "https://www.aviasales.com/search/" + o.from + ddmm(day(21)) + o.to + ddmm(day(28)) + "1", place);
        case "hotel": return wrap("booking", "https://www.booking.com/searchresults.html?ss=" + enc(o.city) + "&group_adults=2", place);
        case "activity": return V.act ? V.act(o.city, place) : "https://www.getyourguide.com/s/?q=" + enc(o.city);
        case "car": return V.car ? V.car(o.key, place) : "https://www.discovercars.com/" + o.key;
        case "transfer": return wrap("kiwitaxi", "https://kiwitaxi.com/" + (LG === "ar" ? "en" : LG) + "/" + o.key, place);
        case "cruise": return V.link ? V.link("expedia_croisieres") : "croisieres.html";
        case "insurance": return V.link ? V.link("ekta") : "avant-de-partir.html";
        case "esim": return V.link ? V.link("airalo") : "esim-voyage.html";
        case "page": return o.page;
      }
      return "";
    };

    let msgs = [];
    try { msgs = JSON.parse(sessionStorage.getItem(KEY) || "[]"); } catch (e) {}
    const save = () => { try { sessionStorage.setItem(KEY, JSON.stringify(msgs.slice(-20))); } catch (e) {} };

    const bubble = (role, text, offers) => {
      const p = document.createElement("div");
      p.className = "ai-m " + (role === "user" ? "me" : "bot");
      p.textContent = text;
      if (offers && offers.length) {
        const ul = document.createElement("div"); ul.className = "ai-offers";
        for (const o of offers) {
          const url = href(o); if (!url) continue;
          const a = document.createElement("a");
          a.href = url;
          if (o.kind !== "page") { a.target = "_blank"; a.rel = "sponsored nofollow noopener"; }
          const k = document.createElement("small"); k.textContent = KINDS[o.kind] || "";
          const b = document.createElement("b"); b.textContent = o.title;
          a.append(k, b);
          a.addEventListener("click", () => window.voyagyEvent && (o.kind === "page"
            ? window.voyagyEvent("assistant_page", { page: o.page })
            : window.voyagyEvent("affiliate_click", { partner: o.kind === "car" && V.carPartner ? V.carPartner() : o.kind === "activity" && V.actPartner ? V.actPartner() : PARTNER[o.kind], item: "assistant_" + o.kind })));
          ul.append(a);
        }
        p.append(ul);
      }
      log.append(p); log.scrollTop = log.scrollHeight;
      return p;
    };
    const redraw = () => { log.innerHTML = hello; for (const m of msgs) bubble(m.role, m.text, m.offers); sugg.hidden = msgs.length > 0; };
    redraw();

    const toggle = on => {
      panel.hidden = !on; openB.setAttribute("aria-expanded", on);
      box.classList.toggle("open", on);
      if (on) { log.scrollTop = log.scrollHeight; q.focus(); } else openB.focus();
    };
    openB.addEventListener("click", () => toggle(panel.hidden));
    $("ai-close").addEventListener("click", () => toggle(false));
    document.addEventListener("keydown", e => { if (e.key === "Escape" && !panel.hidden) toggle(false); });
    $("ai-reset").addEventListener("click", () => { msgs = []; save(); redraw(); q.focus(); });
    for (const b of sugg.querySelectorAll("button")) b.addEventListener("click", () => { q.value = b.textContent; form.requestSubmit(); });

    let busy = false;
    form.addEventListener("submit", async e => {
      e.preventDefault();
      const text = q.value.trim();
      if (!text || busy) return;
      busy = true; q.value = ""; sugg.hidden = true;
      msgs.push({ role: "user", text }); save(); bubble("user", text);
      const wait = bubble("bot", box.dataset.wait); wait.classList.add("wait");
      try {
        const r = await fetch(API, { method: "POST", headers: { "content-type": "application/json" },
          body: JSON.stringify({ lang: LG, page: location.pathname.split("/").pop() || "index.html", messages: msgs.map(m => ({ role: m.role, text: m.text })) }) });
        const j = await r.json().catch(() => ({}));
        wait.remove();
        if (j.reply && r.ok) { msgs.push({ role: "assistant", text: j.reply, offers: j.offers || [] }); save(); bubble("bot", j.reply, j.offers); }
        else { msgs.pop(); save(); bubble("bot", j.reply || box.dataset.err).classList.add("err"); }
        window.voyagyEvent && window.voyagyEvent("assistant_message", { offers: (j.offers || []).length });
      } catch (err) {
        wait.remove(); msgs.pop(); save(); bubble("bot", box.dataset.err).classList.add("err");
      }
      busy = false; q.focus();
    });
  }
}
