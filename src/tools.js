/* ===== Outils Voyagy : filtres, visa, budget, préremplissage du formulaire ===== */
{
  const lang = document.documentElement.lang;
  const $ = id => document.getElementById(id);
  const params = new URLSearchParams(location.search);
  const norm = s => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[أإآ]/g, "ا");
  const count = (el, n) => { if (el) el.textContent = n === 1 ? el.dataset.n1 : el.dataset.n.replace("{n}", n); };

  /* Filtres de destinations et de croisières (statut de visa, mois, envie) */
  for (const box of document.querySelectorAll("[data-filterset]")) {
    const chips = [...box.querySelectorAll("[data-fv]")], cards = [...box.querySelectorAll("[data-visa]")];
    const fm = box.querySelector("[data-fm]"), ft = box.querySelector("[data-ft]");
    const sync = box.hasAttribute("data-sync");
    let v = "";
    const apply = () => {
      const m = fm ? fm.value : "", g = ft ? ft.value : "";
      let n = 0;
      for (const c of chips) c.setAttribute("aria-pressed", String(c.dataset.fv === v));
      for (const c of cards) {
        const keys = box.dataset.keys ? box.dataset.keys.split(" ") : null;
        const ok = (!v || c.dataset.visa === v) && (!m || c.dataset.months.split(" ").includes(m)) && (!g || c.dataset.tags.split(" ").includes(g)) && (!keys || keys.includes(c.id.replace(/^cr-/, "")));
        c.hidden = !ok; if (ok) n++;
      }
      count(box.querySelector(".cnt"), n);
      const none = box.querySelector(".none"); if (none) none.hidden = n > 0;
      const track = box.querySelector(".track"); if (track) track.scrollLeft = 0;
      if (sync) {
        const q = new URLSearchParams(); if (v) q.set("v", v); if (m) q.set("m", m); if (g) q.set("t", g);
        history.replaceState(null, "", location.pathname + (q.size ? "?" + q : "") + location.hash);
      }
    };
    if (sync) {
      const pv = params.get("v"); if (chips.some(c => c.dataset.fv === pv)) v = pv;
      if (fm && params.get("m")) fm.value = params.get("m");
      if (ft && params.get("t")) ft.value = params.get("t");
    }
    for (const c of chips) c.addEventListener("click", () => { v = c.dataset.fv; apply(); });
    for (const s of [fm, ft]) if (s) s.addEventListener("change", apply);
    apply();
  }

  /* Recherche « Trouvez votre croisière » : règle les filtres de la liste des régions */
  const cs = $("csearch"), cbox = document.querySelector("#regions [data-filterset]");
  if (cs && cbox) {
    cs.addEventListener("submit", e => {
      e.preventDefault();
      const r = cs.r.value, opt = cs.c.selectedOptions[0], ck = opt && opt.dataset.keys ? opt.dataset.keys.split(" ") : null;
      let keys = r ? [r] : ck;
      if (r && ck) keys = ck.includes(r) ? [r] : ["-"];
      if (keys) cbox.dataset.keys = keys.join(" "); else delete cbox.dataset.keys;
      const fm = cbox.querySelector("[data-fm]"); fm.value = cs.m.value; fm.dispatchEvent(new Event("change"));
      document.getElementById("regions").scrollIntoView({ behavior: "smooth" });
    });
  }

  /* Cartes de recherche (Où partir ?) : règlent les filtres de la liste visée */
  for (const f of document.querySelectorAll("form[data-fs]")) {
    const sec = document.querySelector(f.dataset.fs), box = sec && sec.querySelector("[data-filterset]");
    if (!box) continue;
    const fm = box.querySelector("[data-fm]"), ft = box.querySelector("[data-ft]");
    if (params.get("v")) f.v.value = params.get("v");
    if (fm) f.m.value = fm.value; if (ft) f.t.value = ft.value;
    f.addEventListener("submit", e => {
      e.preventDefault();
      const chip = [...box.querySelectorAll("[data-fv]")].find(c => c.dataset.fv === f.v.value); if (chip) chip.click();
      if (fm) fm.value = f.m.value; if (ft) ft.value = f.t.value;
      (fm || ft)?.dispatchEvent(new Event("change"));
      sec.scrollIntoView({ behavior: "smooth" });
    });
  }

  /* Page Vols : « Partir de cet aéroport » remplit le départ du formulaire */
  for (const a of document.querySelectorAll("[data-from]")) a.addEventListener("click", e => {
    const from = $("v-from"); if (!from) return;
    e.preventDefault(); from.value = a.dataset.from;
    $("vsearch").scrollIntoView({ behavior: "smooth", block: "center" }); setTimeout(() => $("v-to").focus({ preventScroll: true }), 500);
  });

  /* Sommaire fixe : toujours collé sous l'en-tête, quelle que soit sa hauteur */
  const hdr = document.querySelector("header.top");
  if (hdr && document.querySelector(".csub")) {
    const setH = () => document.documentElement.style.setProperty("--hh", hdr.offsetHeight + "px");
    setH(); if ("ResizeObserver" in window) new ResizeObserver(setH).observe(hdr); else addEventListener("resize", setH);
  }

  /* Sommaire fixe de la page Croisières : section active */
  const toc = $("ctoc");
  if (toc && "IntersectionObserver" in window) {
    const links = [...toc.querySelectorAll("a")], secs = links.map(a => document.getElementById(a.hash.slice(1))).filter(Boolean);
    const io = new IntersectionObserver(es => {
      for (const e of es) if (e.isIntersecting) {
        for (const a of links) { const on = a.hash === "#" + e.target.id; a.classList.toggle("on", on); if (on) a.scrollIntoView({ block: "nearest", inline: "nearest" }); }
      }
    }, { rootMargin: "-45% 0px -50% 0px" });
    secs.forEach(s => io.observe(s));
  }

  /* Liste des visas */
  const vis = $("visa");
  if (vis) {
    const rows = [...vis.querySelectorAll(".vl li")], chips = [...vis.querySelectorAll("[data-fv]")], q = $("vq"), sch = $("vs");
    let v = "";
    const apply = () => {
      const s = norm(q.value.trim()); let n = 0;
      vis.classList.toggle("has-sch", sch.checked);
      for (const r of rows) {
        const ok = (!v || r.dataset.visa === v) && (!s || norm(r.dataset.name).includes(s));
        r.hidden = !ok; if (ok) n++;
        const x = r.querySelector(".sch"); if (x) x.hidden = !sch.checked;
        r.style.order = sch.checked && r.hasAttribute("data-sch") ? -1 : 0;
      }
      for (const c of chips) c.setAttribute("aria-pressed", String(c.dataset.fv === v));
      count(vis.querySelector(".cnt"), n); vis.querySelector(".none").hidden = n > 0;
    };
    for (const c of chips) c.addEventListener("click", () => { v = c.dataset.fv; apply(); });
    q.addEventListener("input", apply); sch.addEventListener("change", apply); apply();
  }

  /* Calculateur de budget */
  const bud = $("bud");
  if (bud) {
    const { d: dests, m: M } = JSON.parse($("b-data").textContent);
    const KEY = "voyagy-budget", IDS = ["dest", "pax", "nights", "date", "flight", "hotel", "food", "move", "acts", "paper", "safe", "max"];
    const PRESET = { eco: [400, 150, 50, 300, 400], mid: [800, 300, 80, 800, 600], top: [2200, 700, 250, 2000, 900] };
    const loc = { fr: "fr-FR", ar: "en-US", en: "en-GB", es: "es-ES" }[lang] || "fr-FR";
    const nf = new Intl.NumberFormat(loc, { maximumFractionDigits: 0, useGrouping: "always" });
    const fmt = n => nf.format(Math.round(n));
    const el = k => $("b-" + k), num = k => Math.max(0, Number(el(k).value) || 0);
    const V = window.VOYAGY;
    // Les montants se saisissent et s'affichent dans la devise choisie par le visiteur (ic = devise des champs)
    let ic = "MAD", R = null;   // R : taux, base euro
    const want = () => (V && V.currency ? V.currency() : "MAD");
    const money = n => { try { return new Intl.NumberFormat(loc, { style: "currency", currency: ic, currencyDisplay: "narrowSymbol", maximumFractionDigits: 0 }).format(n); } catch (e) { return fmt(n) + " " + ic; } };
    const nice = x => { const st = x < 20 ? 1 : x < 200 ? 5 : x < 2000 ? 10 : 50; return Math.round(x / st) * st; };
    const rate = (from, to) => (from === to ? 1 : R && R[from] && R[to] ? R[to] / R[from] : null);
    const MONEY = ["flight", "hotel", "food", "move", "acts", "paper", "max"];
    const unit = () => { const u = el("unit"); if (u) u.textContent = ic; for (const k of MONEY) el(k).step = ic === "MAD" ? el(k).dataset.step : 1; };
    const toCur = c => {                       // convertit les champs vers la devise c
      const r = rate(ic, c); if (!r) return false;
      for (const k of MONEY) { const v = Number(el(k).value); if (el(k).value !== "" && v) el(k).value = nice(v * r); }
      ic = c; unit(); return true;
    };
    const bars = el("bars"), msg = el("msg");
    bars.innerHTML = M.seg.map(() => "<li><span></span><b></b></li>").join("");
    const iso = x => x.getFullYear() + "-" + String(x.getMonth() + 1).padStart(2, "0") + "-" + String(x.getDate()).padStart(2, "0");
    const day = n => { const x = new Date(); x.setDate(x.getDate() + n); return iso(x); };
    el("date").min = day(1);
    const preset = k => {
      const r = rate("MAD", ic) || 1;
      ["hotel", "food", "move", "acts", "paper"].forEach((f, i) => { el(f).value = nice(PRESET[k][i] * r); });
      const c = dests.find(x => x.s === el("dest").value); if (c && c.ma) el("paper").value = 0;
      press(k);
    };
    const press = k => { for (const b of bud.querySelectorAll("[data-st]")) b.setAttribute("aria-pressed", String(b.dataset.st === k)); };
    const calc = () => {
      const pax = Math.max(1, num("pax")), nights = Math.max(1, num("nights")), days = nights + 1;
      const parts = [num("flight") * pax, num("hotel") * nights, num("food") * pax * days, num("move") * pax * days, num("acts") * pax, num("paper") * pax];
      const sub = parts.reduce((a, b) => a + b, 0); parts.push(sub * num("safe") / 100);
      const total = sub + parts[6], pp = total / pax, dst = dests.find(x => x.s === el("dest").value);
      el("total").textContent = money(total); el("pp").textContent = money(pp); el("day").textContent = money(pp / days);
      const top = Math.max(...parts, 1);
      [...bars.children].forEach((li, i) => { li.style.setProperty("--w", parts[i] / top * 100 + "%"); li.children[0].textContent = M.seg[i]; li.children[1].textContent = money(parts[i]); li.hidden = !parts[i]; });
      const noFlight = !num("flight") && !(dst && dst.ma); el("nofl").hidden = !noFlight;
      // épargne : mois restants avant le départ
      const date = el("date").value, months = date ? Math.max(1, Math.floor((new Date(date + "T12:00") - new Date()) / 2629800000)) : 0;
      el("savew").hidden = !months; if (months) el("save").textContent = money(total / months);
      const max = num("max"); msg.hidden = !max;
      if (max) { const diff = max - total; msg.className = diff >= 0 ? "ok" : "ko"; msg.textContent = (diff >= 0 ? M.under : M.over).replace("{n}", money(Math.abs(diff))); }
      const toMad = rate(ic, "MAD"); el("allow").hidden = !(toMad && pp * toMad > 100000 && !(dst && dst.ma));
      // lien vers les vrais prix des vols
      const see = el("see"), L = window.voyagyLinks;
      see.hidden = !(dst && dst.i && L);
      if (!see.hidden) {
        const out = date || day(45), back = new Date(out + "T12:00"); back.setDate(back.getDate() + nights);
        see.href = L.flight(dst.i === "RAK" ? "TNG" : "CMN", dst.i, out, iso(back), Math.min(pax, 9));
      }
      const name = dst ? dst.n : M.other;
      const text = ["Voyagy – " + name, M.pax + " : " + pax + " · " + M.nights + " : " + nights, ...M.seg.map((s, i) => parts[i] ? s + " : " + money(parts[i]) : "").filter(Boolean), M.total + " : " + money(total), M.pp + " : " + money(pp), noFlight ? M.noflight : ""].filter(Boolean).join("\n");
      bud.summary = { destination: dst ? dst.n : "", nuits: nights, voyageurs: pax, date_depart: date, budget: max || Math.round(total), message: text };
      try { localStorage.setItem(KEY, JSON.stringify(Object.assign(Object.fromEntries(IDS.map(k => [k, el(k).value])), { cur: ic }))); } catch (e) {}
    };
    let saved = null; try { saved = JSON.parse(localStorage.getItem(KEY)); } catch (e) {}
    if (saved) {
      for (const k of IDS) if (typeof saved[k] === "string") el(k).value = saved[k];
      if (typeof saved.cur === "string") ic = saved.cur;
      if (el("date").value && el("date").value < el("date").min) el("date").value = "";
      press(Object.keys(PRESET).find(p => ["hotel", "food", "move", "acts"].every((f, i) => Number(el(f).value) === nice(PRESET[p][i] * (rate("MAD", ic) || 1)))));
    }
    const pd = params.get("d");
    if (pd && dests.some(x => x.s === pd) && el("dest").value !== pd) { el("dest").value = pd; el("flight").value = ""; if (dests.find(x => x.s === pd).ma) el("paper").value = 0; else if (!num("paper")) el("paper").value = nice(600 * (rate("MAD", ic) || 1)); }
    for (const b of bud.querySelectorAll("[data-st]")) b.addEventListener("click", () => { preset(b.dataset.st); calc(); });
    el("dest").addEventListener("change", () => {           // le prix du vol ne vaut que pour une destination
      const c = dests.find(x => x.s === el("dest").value); el("flight").value = "";
      if (c && c.ma) el("paper").value = 0; else if (!num("paper")) el("paper").value = nice(600 * (rate("MAD", ic) || 1));
    });
    bud.addEventListener("input", calc); bud.addEventListener("change", calc); bud.addEventListener("submit", e => e.preventDefault());
    el("print").addEventListener("click", () => print());
    el("send").addEventListener("click", () => { try { sessionStorage.setItem("voyagy-plan", JSON.stringify(bud.summary)); } catch (e) {} });
    unit(); calc();
    const sync = () => { if (want() !== ic && toCur(want())) calc(); };
    if (V && V.rates) V.rates().then(r => { R = r; sync(); });
    document.addEventListener("voyagy:currency", () => { if (R) sync(); else if (V && V.rates) V.rates().then(r => { R = r; sync(); }); });
  }

  /* Formulaire « Planifier » : reprend la destination ou le budget calculé */
  const plan = $("plan");
  if (plan) {
    let s = null; try { s = JSON.parse(sessionStorage.getItem("voyagy-plan")); sessionStorage.removeItem("voyagy-plan"); } catch (e) {}
    if (s) for (const k of ["destination", "nuits", "voyageurs", "date_depart", "budget", "message"]) if (s[k] && plan.elements[k]) plan.elements[k].value = s[k];
    const slug = params.get("dest"), names = JSON.parse(plan.dataset.dests || "{}");
    if (!s && slug && Object.hasOwn(names, slug)) plan.elements.destination.value = names[slug];
  }
}
