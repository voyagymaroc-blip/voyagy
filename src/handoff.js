/* ===== Passage vers les partenaires : moins d'abandons =====
   1. Les tuiles villes transmettent les dates et voyageurs du formulaire.
   2. Au clic, la recherche s'ouvre dans un nouvel onglet ; Voyaveo reste ouvert et affiche un récapitulatif
      avec ce qu'il faut vérifier avant de payer (prix final, bagages, annulation, carte bancaire).
   3. La dernière recherche est gardée sur l'appareil (7 jours) : « Reprendre ma recherche » au retour. */
(() => {
  const L = document.documentElement.lang || "fr", rtl = document.dir === "rtl";
  const TX = {
    fr: { h: "Vous allez être redirigé vers {p}", sub: "La réservation et le paiement se font chez {p}, dans un nouvel onglet. Voyaveo reste ouvert ici.",
          chk: "Avant de payer, vérifiez :", reopen: "Continuer vers {p}", stay: "Rester sur Voyaveo", help: "Une question ? Écrivez à",
          toast: "Ouvert chez {p} dans un nouvel onglet", resume: "Reprendre ma recherche", close: "Fermer",
          hotel: ["Le prix total, taxes et frais compris", "Les conditions d'annulation de la chambre", "Que votre carte bancaire est activée pour les paiements en ligne à l'étranger"],
          flight: ["Les bagages inclus dans le tarif", "Le prix final sur le site de l'agence choisie", "Que votre carte bancaire est activée pour les paiements en ligne à l'étranger"],
          other: ["Le prix final avant de valider", "Les conditions d'annulation", "Que votre carte bancaire est activée pour les paiements en ligne à l'étranger"],
          pax: n => n + (n > 1 ? " voyageurs" : " voyageur") },
    ar: { h: "سيتم توجيهك إلى {p}", sub: "يتم الحجز والدفع لدى {p} في علامة تبويب جديدة. يبقى Voyaveo مفتوحاً هنا.",
          chk: "قبل الدفع، تحقق من:", reopen: "المتابعة إلى {p}", stay: "البقاء على Voyaveo", help: "سؤال؟ راسلنا على",
          toast: "فُتح لدى {p} في علامة تبويب جديدة", resume: "استئناف بحثي", close: "إغلاق",
          hotel: ["السعر الإجمالي شاملاً الضرائب والرسوم", "شروط إلغاء الغرفة", "أن بطاقتك البنكية مفعّلة للدفع عبر الإنترنت بالخارج"],
          flight: ["الأمتعة المشمولة في السعر", "السعر النهائي على موقع الوكالة المختارة", "أن بطاقتك البنكية مفعّلة للدفع عبر الإنترنت بالخارج"],
          other: ["السعر النهائي قبل التأكيد", "شروط الإلغاء", "أن بطاقتك البنكية مفعّلة للدفع عبر الإنترنت بالخارج"],
          pax: n => n + " مسافر" },
    en: { h: "You are about to go to {p}", sub: "Booking and payment happen on {p}, in a new tab. Voyaveo stays open here.",
          chk: "Before paying, check:", reopen: "Continue to {p}", stay: "Stay on Voyaveo", help: "A question? Write to",
          toast: "Opened on {p} in a new tab", resume: "Resume my search", close: "Close",
          hotel: ["The total price, taxes and fees included", "The room's cancellation conditions", "That your bank card is enabled for online payments abroad"],
          flight: ["The baggage included in the fare", "The final price on the chosen agency's site", "That your bank card is enabled for online payments abroad"],
          other: ["The final price before confirming", "The cancellation conditions", "That your bank card is enabled for online payments abroad"],
          pax: n => n + (n > 1 ? " travellers" : " traveller") },
    es: { h: "Va a ser redirigido a {p}", sub: "La reserva y el pago se hacen en {p}, en una pestaña nueva. Voyaveo sigue abierto aquí.",
          chk: "Antes de pagar, compruebe:", reopen: "Continuar a {p}", stay: "Quedarse en Voyaveo", help: "¿Una pregunta? Escriba a",
          toast: "Abierto en {p} en una pestaña nueva", resume: "Retomar mi búsqueda", close: "Cerrar",
          hotel: ["El precio total, con tasas y gastos", "Las condiciones de cancelación de la habitación", "Que su tarjeta bancaria está activada para pagos en línea en el extranjero"],
          flight: ["El equipaje incluido en la tarifa", "El precio final en la web de la agencia elegida", "Que su tarjeta bancaria está activada para pagos en línea en el extranjero"],
          other: ["El precio final antes de confirmar", "Las condiciones de cancelación", "Que su tarjeta bancaria está activada para pagos en línea en el extranjero"],
          pax: n => n + (n > 1 ? " viajeros" : " viajero") },
  }[L] || null;
  if (!TX) return;
  const MAIL = (window.VOYAGY || {}).contactEmail || "voyagymaroc@gmail.com";
  const PARTNERS = [[/booking\.com/, "Booking.com", "hotel"], [/aviasales/, "Aviasales", "flight"], [/expedia/, "Expedia", "other"], [/getyourguide/, "GetYourGuide", "other"],
                    [/klook/, "Klook", "other"], [/airalo/, "Airalo", "other"], [/yesim/, "Yesim", "other"], [/discovercars/, "Discover Cars", "other"], [/localrent/, "Localrent", "other"], [/gocity/, "Go City", "other"], [/kkday/, "KKday", "other"], [/getrentacar/, "GetRentacar", "other"], [/wegotrip/, "WeGoTrip", "other"], [/intui/, "Intui", "other"], [/gettransfer/, "GetTransfer", "other"], [/welcomepickups/, "Welcome Pickups", "other"], [/bikesbooking/, "BikesBooking", "other"], [/airhelp/, "AirHelp", "other"], [/kiwi\.com|kiwi\.tpo/, "Kiwi.com", "other"], [/kiwitaxi/, "Kiwitaxi", "other"], [/ektatraveling|ekta/, "EKTA", "other"]];
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const fmt = iso => { try { return new Date(iso + "T12:00").toLocaleDateString(L === "ar" ? "ar-MA" : L, { day: "numeric", month: "short" }); } catch (e) { return iso; } };

  // Adresse réelle du partenaire (les liens suivis Travelpayouts portent l'adresse dans « u »)
  const target = href => {
    let u; try { u = new URL(href, location.href); } catch (e) { return null; }
    if (/(^|\.)tp\.(st|media)$/.test(u.hostname) || u.searchParams.get("u")) { try { const inner = new URL(u.searchParams.get("u")); if (inner) u = inner; } catch (e) {} }
    const p = PARTNERS.find(([re]) => re.test(u.hostname));
    return p ? { url: u, name: p[1], kind: p[2] } : null;
  };
  // Récapitulatif lisible de la recherche
  const recap = t => {
    const q = t.url.searchParams;
    if (t.kind === "hotel" && q.get("ss")) {
      const d = q.get("checkin") && q.get("checkout") ? " · " + fmt(q.get("checkin")) + " → " + fmt(q.get("checkout")) : "";
      return decodeURIComponent(q.get("ss")) + d + (q.get("group_adults") ? " · " + TX.pax(+q.get("group_adults")) : "");
    }
    const m = t.kind === "flight" && t.url.pathname.match(/search\/([A-Z]{3})(\d{2})(\d{2})([A-Z]{3})(?:(\d{2})(\d{2}))?(\d)/);
    if (m) {
      const y = new Date().getFullYear(), day = (dd, mm) => { const s = `${y}-${mm}-${dd}`; return fmt(new Date(s) < new Date(Date.now() - 864e5) ? `${y + 1}-${mm}-${dd}` : s); };
      return `${m[1]} → ${m[4]} · ${day(m[2], m[3])}` + (m[5] ? " → " + day(m[5], m[6]) : "") + " · " + TX.pax(+m[7]);
    }
    return "";
  };

  const KEY = "voyaveo_last_search";
  const save = (t, href, text) => { try { localStorage.setItem(KEY, JSON.stringify({ href, name: t.name, text, ts: Date.now() })); } catch (e) {} };

  // Panneau affiché sur Voyaveo après le départ vers le partenaire
  let box;
  const shown = new Set(JSON.parse(sessionStorage.getItem("voyaveo_ho") || "[]"));
  const panel = (t, href, text) => {
    if (box) box.remove();
    box = document.createElement("div"); box.className = "ho"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true"); box.setAttribute("aria-labelledby", "ho-h");
    box.innerHTML = `<div class="ho-c"><button type="button" class="ho-x" aria-label="${esc(TX.close)}">×</button>
      <span class="ho-p">${esc(t.name)}</span><h2 id="ho-h">${esc(TX.h.replace("{p}", t.name))}</h2><p>${esc(TX.sub.replace("{p}", t.name))}</p>
      ${text ? `<p class="ho-r">${esc(text)}</p>` : ""}
      <strong>${esc(TX.chk)}</strong><ul>${TX[t.kind].map(x => `<li>${esc(x)}</li>`).join("")}</ul>
      <div class="ho-b"><a class="btn ho-go" href="${esc(href)}" target="_blank" rel="sponsored nofollow noopener" data-ho-skip>${esc(TX.reopen.replace("{p}", t.name))} ${rtl ? "↖" : "↗"}</a><button type="button" class="btn alt ho-stay">${esc(TX.stay)}</button></div>
      <p class="ho-m">${esc(TX.help)} <a href="mailto:${esc(MAIL)}">${esc(MAIL)}</a></p></div>`;
    const close = () => { box.remove(); box = null; document.removeEventListener("keydown", key); };
    const key = e => { if (e.key === "Escape") close(); };
    box.addEventListener("click", e => {
      if (e.target.closest(".ho-go")) { save(t, href, text); window.voyagyEvent && window.voyagyEvent("affiliate_click", { partner: t.name, item: "handoff" }); setTimeout(close, 50); return; }
      if (e.target === box || e.target.closest(".ho-x,.ho-stay")) close();
    });
    document.addEventListener("keydown", key);
    document.body.append(box); box.querySelector(".ho-go").focus();
  };

  document.addEventListener("click", e => {
    const a = e.target.closest && e.target.closest("a[href]");
    if (!a || a.hasAttribute("data-ho-skip") || e.ctrlKey || e.metaKey || e.shiftKey) return;
    // Tuiles villes : reprendre les dates et voyageurs du formulaire hôtel s'il existe
    if (a.dataset.city && window.voyagyLinks) {
      const v = id => (document.getElementById(id) || {}).value || "";
      a.href = window.voyagyLinks.hotel(a.dataset.city, v("h-in"), v("h-out"), v("h-n") || 2);
    }
    const t = target(a.href);
    if (!t || a.target !== "_blank") return;
    e.preventDefault(); e.stopPropagation();
    panel(t, a.href, recap(t));
  }, true);

  // Au retour : proposer de reprendre la dernière recherche (7 jours)
  try {
    const s = JSON.parse(localStorage.getItem(KEY) || "null");
    const st = s && target(s.href);
    if (st) s.text = recap(st) || s.text;          // résumé réécrit dans la langue de la page
    if (s && Date.now() - s.ts < 7 * 864e5 && s.text) {
      const r = document.createElement("div"); r.className = "ho-resume";
      r.innerHTML = `<span>${esc(TX.resume)}<b>${esc(s.text)}</b></span><a class="btn" href="${esc(s.href)}" target="_blank" rel="sponsored nofollow noopener">${esc(s.name)} ${rtl ? "↖" : "↗"}</a><button type="button" aria-label="${esc(TX.close)}">×</button>`;
      r.querySelector("button").addEventListener("click", () => { r.remove(); try { localStorage.removeItem(KEY); } catch (e) {} });
      r.querySelector("a").addEventListener("click", () => setTimeout(() => r.remove(), 100));
      document.body.append(r);
    }
  } catch (e) {}
})();
