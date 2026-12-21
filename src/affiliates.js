/* =====================================================================
   VOYAVEO – LIENS AFFILIÉS ET RÉGLAGES (le seul fichier à modifier)
   ---------------------------------------------------------------------
   UN SEUL LIEN PAR PARTENAIRE suffit. Pour chaque partenaire :
   1. Travelpayouts > votre projet > le partenaire > créer un lien.
   2. Demandez le lien LONG (pas le lien raccourci) : il contient « u= ».
   3. Collez-le entre les guillemets ci-dessous, puis republiez le site.
   Le site l'adapte tout seul à chaque ville, vol, hôtel ou activité.
   Vérification : ouvrez /admin/ > « Affiliation ».
   Suivi : chaque lien Travelpayouts porte un SubID « langue__page__bouton », ajouté tout seul.
   Pour le lire : Travelpayouts > Reports > Performance > grouper par SubID.
   Vide = le bouton fonctionne, mais SANS commission.
   ===================================================================== */
window.VOYAGY = {
  partners: {
    aviasales: "https://tp.media/r?campaign_id=100&marker=822676&p=4114&trs=620777&u=https%3A%2F%2Faviasales.com",      // Vols
    booking: "",        // Hôtels
    getyourguide: "",   // Activités
    airalo: "https://tp.media/r?campaign_id=541&marker=822676&p=8310&trs=620777&u=https%3A%2F%2Fairalo.com",         // eSIM
    yesim: "https://tp.media/r?campaign_id=224&marker=822676&p=5998&trs=620777&u=https%3A%2F%2Fyesim.tech",     // eSIM (Yesim)
    welcomepickups: "https://tp.media/r?campaign_id=627&marker=822676&p=8919&trs=620777&u=https%3A%2F%2Fwelcomepickups.com",     // Transferts avec accueil (Welcome Pickups)
    bikesbooking: "https://tp.media/r?campaign_id=57&marker=822676&p=1767&trs=620777&u=https%3A%2F%2Fbikesbooking.com",     // Scooters, motos, vélos (BikesBooking)
    airhelp: "https://tp.media/r?campaign_id=120&marker=822676&p=9139&trs=620777&u=https%3A%2F%2Fairhelp.com",     // Indemnisation des vols (AirHelp)
    klook: "https://tp.media/r?campaign_id=137&marker=822676&p=4110&trs=620777&u=https%3A%2F%2Fklook.com",          // Activités Asie / Europe
    kiwi: "https://kiwi.tpo.lu/4jCc9muc",     // Vols Kiwi.com (lien prêt : ne s'adapte pas aux trajets)
    gocity: "https://tp.media/r?campaign_id=62&marker=822676&p=1942&trs=620777&u=https%3A%2F%2Fgocity.com",     // Pass touristiques (Go City)
    kkday: "https://tp.media/r?campaign_id=633&marker=822676&p=9074&trs=620777&u=https%3A%2F%2Fkkday.com",     // Activités en Asie (KKday)
    getrentacar: "https://tp.media/r?campaign_id=222&marker=822676&p=5996&trs=620777&u=https%3A%2F%2Fgetrentacar.com",     // Voitures (GetRentacar), là où Localrent n'est pas présent
    wegotrip: "https://tp.media/r?campaign_id=150&marker=822676&p=4487&trs=620777&u=https%3A%2F%2Fwegotrip.com",     // Visites audioguidées (WeGoTrip)
    intui: "https://tp.media/r?campaign_id=22&marker=822676&p=657&trs=620777&u=https%3A%2F%2Fintui.travel",     // Transferts (Intui), là où Kiwitaxi n'est pas présent
    gettransfer: "https://tp.media/r?campaign_id=147&marker=822676&p=4439&trs=620777&u=https%3A%2F%2Fgettransfer.com",     // Transferts (GetTransfer) : comparaison sur la page Transport
    discovercars: "",   // Voitures (Discover Cars)
    localrent: "https://tp.media/r?campaign_id=87&marker=822676&p=2043&trs=620777&u=https%3A%2F%2Flocalrent.com%2Fen",     // Voitures (Localrent), utilisé quand Discover Cars est vide
    kiwitaxi: "https://tp.media/r?campaign_id=1&marker=822676&p=647&trs=620777&u=https%3A%2F%2Fkiwitaxi.com",       // Transferts avec chauffeur (Kiwitaxi)
    ekta: "",           // Assurance voyage (EKTA)
    nordvpn: "",        // VPN : hors Travelpayouts (nordvpn.com/fr/affiliate). Vide = VPN caché sur le site
    expedia: ""         // Croisières (Expedia Travel Creator : collez le lien tel quel)
  },

  // ---- White Label (recherche de vols sous votre nom, type « Widget ») : le numéro wl_id donné par Travelpayouts
  // (White Label > WL Web > votre widget > code : « main.js?wl_id=12345 » → collez 12345). Vide = formulaire du site.
  whiteLabelId: "",

  // Facultatif : un lien précis pour un bouton précis (il passe avant le lien du partenaire).
  // Ex. gyg_agafay: "https://..."   Noms possibles : voir PAGES plus bas.
  links: {},

  // Coordonnées affichées sur la page Contact (laissez vide pour masquer)
  contactEmail: "voyagymaroc@gmail.com",
  whatsappChannel: "",

  // ---- Statistiques (gratuit) : identifiant Google Analytics 4, ex. "G-XXXXXXXXXX".
  // Vide = aucune mesure. Les visiteurs doivent d'abord accepter (bandeau en bas de page).
  ga4Id: "G-NJN69WMPJN",

  // ---- Demandes « Planifier mon voyage » (gratuit) : adresse de votre script Google
  // (voir integrations/google-apps-script/LISEZMOI.md), ex. "https://script.google.com/macros/s/.../exec".
  // Les demandes arrivent dans votre Google Sheets et dans le tableau de bord /admin/.
  leadsEndpoint: "https://script.google.com/macros/s/AKfycbwlO7hOP-q1HVFJFFfL_3T8cw6xj1TLdNJdZwth7v5cDT2qEBdyV4Hf042zI26RJMvL/exec"
};

/* ---------- Ne rien modifier sous cette ligne ---------- */
{
  const V = window.VOYAGY;
  const PAGES = {
    aviasales: ["aviasales", "https://www.aviasales.com/"],
    gyg_marrakech: ["getyourguide", "https://www.getyourguide.com/s/?q=Marrakech"],
    gyg_barcelone: ["getyourguide", "https://www.getyourguide.com/s/?q=Barcelona"],
    gyg_agafay: ["getyourguide", "https://www.getyourguide.com/s/?q=Agafay"],
    booking_marrakech: ["booking", "https://www.booking.com/searchresults.html?ss=Marrakech"],
    booking_marseille: ["booking", "https://www.booking.com/searchresults.html?ss=Marseille"],
    booking_genes: ["booking", "https://www.booking.com/searchresults.html?ss=Genoa"],
    booking_barcelone: ["booking", "https://www.booking.com/searchresults.html?ss=Barcelona"],
    airalo: ["airalo", "https://www.airalo.com/"],
    yesim: ["yesim", "https://yesim.tech/"],
    welcomepickups: ["welcomepickups", "https://www.welcomepickups.com/"],
    bikesbooking: ["bikesbooking", "https://bikesbooking.com/en/"],
    airhelp: ["airhelp", "https://www.airhelp.com/en/"],
    klook: ["klook", "https://www.klook.com/"],
    kiwi: ["kiwi", "https://www.kiwi.com/"],
    gocity: ["gocity", "https://gocity.com/en"],
    gocity_paris: ["gocity", "https://gocity.com/en/paris"],
    gocity_barcelone: ["gocity", "https://gocity.com/en/barcelona"],
    gocity_rome: ["gocity", "https://gocity.com/en/rome"],
    gocity_dubai: ["gocity", "https://gocity.com/en/dubai"],
    gocity_hong_kong: ["gocity", "https://gocity.com/en/hong-kong"],
    gocity_singapour: ["gocity", "https://gocity.com/en/singapore"],
    kkday: ["kkday", "https://www.kkday.com/en"],
    kkday_bangkok: ["kkday", "https://www.kkday.com/en/product/productlist?keyword=Bangkok"],
    kkday_bali: ["kkday", "https://www.kkday.com/en/product/productlist?keyword=Bali"],
    kkday_singapour: ["kkday", "https://www.kkday.com/en/product/productlist?keyword=Singapore"],
    kkday_hong_kong: ["kkday", "https://www.kkday.com/en/product/productlist?keyword=Hong%20Kong"],
    kkday_kuala_lumpur: ["kkday", "https://www.kkday.com/en/product/productlist?keyword=Kuala%20Lumpur"],
    getrentacar: ["getrentacar", "https://getrentacar.com/en-US"],
    wegotrip: ["wegotrip", "https://wegotrip.com/"],
    wegotrip_istanbul: ["wegotrip", "https://wegotrip.com/istanbul-d745044/"],
    wegotrip_tunis: ["wegotrip", "https://wegotrip.com/tunis-d2464470/"],
    wegotrip_kuala_lumpur: ["wegotrip", "https://wegotrip.com/kuala-lumpur-d1735161/"],
    wegotrip_bakou: ["wegotrip", "https://wegotrip.com/baku-d587084/"],
    wegotrip_rio: ["wegotrip", "https://wegotrip.com/rio-de-janeiro-d3451190/"],
    wegotrip_nairobi: ["wegotrip", "https://wegotrip.com/nairobi-d184745/"],
    wegotrip_dubai: ["wegotrip", "https://wegotrip.com/dubai-d292223/"],
    wegotrip_bangkok: ["wegotrip", "https://wegotrip.com/bangkok-d1609350/"],
    wegotrip_zanzibar: ["wegotrip", "https://wegotrip.com/zanzibar-d148730/"],
    wegotrip_le_caire: ["wegotrip", "https://wegotrip.com/cairo-d360630/"],
    wegotrip_bali: ["wegotrip", "https://wegotrip.com/denpasar-d1645528/"],
    wegotrip_singapour: ["wegotrip", "https://wegotrip.com/singapore-d1880252/"],
    wegotrip_maurice: ["wegotrip", "https://wegotrip.com/port-louis-934154-d934154/"],
    wegotrip_petra: ["wegotrip", "https://wegotrip.com/petra-d246008/"],
    wegotrip_hong_kong: ["wegotrip", "https://wegotrip.com/hong-kong-d1819729/"],
    wegotrip_rome: ["wegotrip", "https://wegotrip.com/rome-d3169070/"],
    wegotrip_paris: ["wegotrip", "https://wegotrip.com/paris-d2988507/"],
    wegotrip_barcelone: ["wegotrip", "https://wegotrip.com/barcelona-d3128760/"],
    wegotrip_grece: ["wegotrip", "https://wegotrip.com/athens-d264371/"],
    wegotrip_marrakech: ["wegotrip", "https://wegotrip.com/marrakesh-d2542997/"],
    wegotrip_chefchaouen: ["wegotrip", "https://wegotrip.com/chefchaouene-d2553455/"],
    intui: ["intui", "https://en.intui.travel/transfer/"],
    intui_maldives: ["intui", "https://en.intui.travel/transfer/maldives/"],
    intui_doha: ["intui", "https://en.intui.travel/transfer/qatar/"],
    intui_bali: ["intui", "https://en.intui.travel/transfer/bali/"],
    intui_singapour: ["intui", "https://en.intui.travel/transfer/singapore/"],
    intui_maurice: ["intui", "https://en.intui.travel/transfer/mauritius/"],
    intui_petra: ["intui", "https://en.intui.travel/transfer/jordan/"],
    intui_hong_kong: ["intui", "https://en.intui.travel/transfer/hong-kong/"],
    gettransfer: ["gettransfer", "https://gettransfer.com/en"],
    discovercars: ["discovercars", "https://www.discovercars.com/"],
    localrent: ["localrent", "https://localrent.com/en/"],
    kiwitaxi: ["kiwitaxi", "https://kiwitaxi.com/"],
    ekta: ["ekta", "https://ektatraveling.com/"],
    nordvpn: ["nordvpn", "https://nordvpn.com/"],
    expedia_croisieres: ["expedia", "https://www.expedia.com/Cruises"]
  };
  const U = /([?&]u=)[^&#]*/;
  const asIs = k => k === "expedia" || k === "nordvpn";   // programmes hors Travelpayouts : lien collé tel quel
  const raw = k => String((V.partners || {})[k] || "").trim();
  const valid = s => /^https:\/\/[^\s"'<>]+$/.test(s);

  // État d'un partenaire : empty (vide), bad (pas un lien), short (sans « u= » : ne s'adapte pas aux villes), ok
  V.state = k => { const l = raw(k); return !l ? "empty" : !valid(l) ? "bad" : asIs(k) || U.test(l) ? "ok" : "short"; };
  // SubID Travelpayouts : lettres latines, chiffres et « _ » seulement. Lien long : marker=ID.subid ; lien court : ?sub_id=
  const clean = s => String(s).toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_+|_+$/g, "");
  V.subid = place => {
    const page = location.pathname.split("/").pop().replace(/\.html$/, "") || "index";
    return [document.documentElement.lang, page, place].map(clean).filter(Boolean).join("__").slice(0, 100);
  };
  V.track = (link, place) => {
    const id = V.subid(place);
    if (/[?&]marker=\d+/.test(link)) return link.replace(/([?&]marker=\d+)[^&#]*/, "$1." + id);
    if (/^https:\/\/([\w-]+\.)?tp\.(st|media)\//.test(link)) { const x = new URL(link); x.searchParams.set("sub_id", id); return x.href; }
    return link;
  };
  // Devise choisie par le visiteur (menu « langue et devise ») : envoyée aux partenaires qui l'acceptent dans l'adresse
  V.CURS = ["MAD", "EUR", "USD", "GBP", "CAD", "CHF", "AED", "SAR", "QAR", "TRY"];
  const REGION = { MA: "MAD", US: "USD", GB: "GBP", CA: "CAD", CH: "CHF", AE: "AED", SA: "SAR", QA: "QAR", TR: "TRY" };
  const EURO = "AT BE CY DE EE ES FI FR GR HR IE IT LT LU LV MT NL PT SI SK".split(" ");
  V.currency = () => {
    let c = ""; try { c = localStorage.getItem("voyaveo-cur") || ""; } catch (e) {}
    if (V.CURS.includes(c)) return c;
    for (const l of navigator.languages || [navigator.language || ""]) {
      const r = (String(l).split("-")[1] || "").toUpperCase();
      if (REGION[r]) return REGION[r];
      if (EURO.includes(r)) return "EUR";
    }
    return "MAD";
  };
  const CUR_PARAM = { booking: ["selected_currency", c => c], aviasales: ["currency", c => c.toLowerCase()], getyourguide: ["currency", c => c] };
  V.withCurrency = (k, url) => {
    const p = CUR_PARAM[k]; if (!p) return url;
    try { const x = new URL(url); x.searchParams.set(p[0], p[1](V.currency())); return x.href; } catch (e) { return url; }
  };
  // Adresse du partenaire transformée en lien affilié quand c'est possible
  V.wrap = (k, url, place) => { url = V.withCurrency(k, url); return V.state(k) === "ok" && !asIs(k) ? V.track(raw(k).replace(U, (m, a) => a + encodeURIComponent(url)), place || k) : url; };
  // Voiture de location pour « pays/ville » (adresse Discover Cars) : Discover Cars s'il est réglé, sinon Localrent.
  // Localrent : pages vérifiées le 20/12/2026 ; pays absents = GetRentacar (sinon accueil Localrent).
  const LR_NAME = { "united-arab-emirates": "uae" }, LR_NONE = ["saudi-arabia", "senegal", "brazil", "kenya"];
  V.carPartner = () => V.state("discovercars") !== "ok" && V.state("localrent") === "ok" ? "localrent" : "discovercars";
  V.car = (k, place) => {
    const lg = document.documentElement.lang;
    if (V.carPartner() === "localrent") {
      const [c, city] = String(k).split("/"), cc = LR_NAME[c] || c;
      if (LR_NONE.includes(cc) && V.state("getrentacar") === "ok") return V.wrap("getrentacar", "https://getrentacar.com/en-US", place);
      return V.wrap("localrent", "https://localrent.com/en/" + (LR_NONE.includes(cc) || !city ? "" : cc + "/" + city + "/"), place);
    }
    return V.wrap("discovercars", "https://www.discovercars.com/" + (lg === "en" ? "" : lg + "/") + k, place);
  };
  // Activités pour une ville : GetYourGuide s'il est réglé, sinon Klook (recherche vérifiée le 20/12/2026).
  V.actPartner = () => V.state("getyourguide") !== "ok" && V.state("klook") === "ok" ? "klook" : "getyourguide";
  V.act = (q, place) => V.actPartner() === "klook"
    ? V.wrap("klook", "https://www.klook.com/search/result/?query=" + encodeURIComponent(q), place)
    : V.wrap("getyourguide", "https://www.getyourguide.com/s/?q=" + encodeURIComponent(q), place);
  // Lien d'un bouton nommé (data-aff)
  V.link = key => {
    const own = String((V.links || {})[key] || "").trim();
    if (valid(own)) return V.track(own, key);
    const p = PAGES[key]; if (!p) return "#";
    if (p[0] === "getyourguide") { const q = new URL(p[1]).searchParams.get("q"); if (q) return V.act(q, key); }
    const home = key === p[0] || p[0] === "expedia", st = V.state(p[0]);
    return home && (st === "short" || asIs(p[0]) && st === "ok") ? V.track(raw(p[0]), key) : V.wrap(p[0], p[1], key);
  };

  // White Label : chargé seulement sur la page qui l'accueille
  const wl = String(V.whiteLabelId || "").trim(), box = document.querySelector("[data-wl]");
  V.wlOn = /^\d+$/.test(wl);
  if (box && V.wlOn) {
    box.hidden = false; for (const el of document.querySelectorAll("[data-wl-off]")) el.hidden = true;
    const sc = document.createElement("script"); sc.async = true; sc.type = "module";
    sc.src = "https://tpwgts.com/wl_web/main.js?wl_id=" + wl; document.head.appendChild(sc);
  }
  for (const el of document.querySelectorAll("[data-needs]")) el.hidden = V.state(el.dataset.needs) !== "ok";
  V.applyLinks = () => { for (const a of document.querySelectorAll("a[data-aff]")) {
    a.href = V.link(a.dataset.aff); a.target = "_blank"; a.rel = "sponsored nofollow noopener";
  } };
  V.applyLinks();
  const e = V.contactEmail, w = V.whatsappChannel;
  for (const el of document.querySelectorAll("[data-contact=email]")) {
    if (e) { el.textContent = e; el.href = "mailto:" + e; } else el.closest("li")?.remove();
  }
  for (const el of document.querySelectorAll("[data-contact=whatsapp]")) {
    if (w) { el.href = w; el.target = "_blank"; el.rel = "noopener"; }
    else (el.closest("[data-hide-empty]") || el).remove();
  }
}
