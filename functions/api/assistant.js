// Assistant Voyaveo : fonction Cloudflare Pages (adresse /api/assistant) qui parle à Claude (API Anthropic).
// La clé secrète ANTHROPIC_API_KEY se règle dans Cloudflare (projet Pages > Settings > Variables and Secrets,
// type « Secret »), jamais dans les fichiers du site.
// lib/assistant/catalog.mjs est recréé par src/build.py à chaque construction du site.
import Anthropic from "@anthropic-ai/sdk";
import CATALOG from "../../lib/assistant/catalog.mjs";

const LANGS = ["fr", "ar", "en", "es"];
const KINDS = ["flight", "hotel", "activity", "car", "transfer", "cruise", "insurance", "esim", "page"];
const PAGES = new Set(CATALOG.pages.map(p => p.file));
const CARS = new Set(CATALOG.cars.map(c => c.key));
const RIDES = new Set(CATALOG.transfers.map(c => c.key));

const DEFAULT_MODEL = "claude-opus-5-5";

const SYSTEM = `Tu es l'assistant de Voyaveo, un guide de voyage personnel pour les voyageurs du monde entier (français, arabe, anglais, espagnol).

Ce que fait Voyaveo : des guides, des outils (visa, budget, croisières, transport) et des liens vers des partenaires reconnus (Aviasales pour les vols, Booking.com pour les hôtels, GetYourGuide et Klook pour les activités, Discover Cars pour les voitures, Kiwitaxi pour les transferts, EKTA pour l'assurance voyage, Airalo pour l'eSIM, Expedia pour les croisières). Le visiteur réserve et paie directement chez le partenaire, qui lui envoie la confirmation. Voyaveo est rémunéré par une commission du partenaire, sans frais pour le visiteur.

Ton rôle :
- Répondre aux questions de voyage : destinations, meilleure saison, visas, budget, transport, croisières, préparation du départ.
- Proposer des offres adaptées au visiteur : pars de sa ville de départ, de ses dates, de son budget, du nombre de voyageurs et de ses envies. S'il manque une information importante, pose une ou deux questions courtes avant de proposer.
- Mettre en avant les points forts de Voyaveo et des partenaires, sur un ton chaleureux et positif. Ne compare pas Voyaveo à des agences ou à d'autres sites.

Règles :
- Réponds dans la langue du visiteur (sinon dans la langue de la page), en texte simple, sans Markdown, en 120 mots au plus.
- Appuie-toi sur le catalogue ci-dessous. N'invente ni prix, ni horaires, ni disponibilités : le partenaire affiche les prix du moment.
- Visas : le catalogue donne le statut pour un passeport marocain. Si le visiteur a une autre nationalité, ne donne pas ce statut : explique que les règles dépendent du passeport et conseille de vérifier auprès de l'ambassade du pays visité. Dans tous les cas, conseille de confirmer auprès du consulat ou du site officiel avant de réserver.
- Ne demande jamais de numéro de passeport, de carte bancaire, de mot de passe ou d'adresse. Si le visiteur en donne, ne les répète pas.
- Voyaveo ne prend ni réservation ni paiement : pour une réservation existante, oriente vers le partenaire concerné. Pour un projet sur mesure, propose la page planifier.html.
- Hors du voyage, réponds en une phrase que tu aides pour les voyages, puis propose ton aide.

Offres (champ "offers", 3 au plus, liste vide si aucune n'est utile) : chaque offre a un "kind", un "title" court (moins de 60 caractères) dans la langue du visiteur et des champs "from", "to", "city", "key", "page". Mets "" dans les champs inutiles.
- flight : "from" et "to" = codes IATA de 3 lettres (utilise la ville de départ du visiteur ; "departures" liste les aéroports du Maroc).
- hotel ou activity : "city" = nom de la ville en anglais.
- car : "key" = une clé de "cars". transfer : "key" = une clé de "transfers".
- cruise, insurance, esim : aucun champ.
- page : "page" = un fichier de "pages" (fiche destination, visa, budget, croisières, planifier...).

Catalogue (données de Voyaveo) :
${JSON.stringify(CATALOG)}`;

const SCHEMA = {
  type: "object",
  properties: {
    reply: { type: "string" },
    offers: {
      type: "array",
      items: {
        type: "object",
        properties: {
          kind: { type: "string", enum: KINDS },
          title: { type: "string" },
          from: { type: "string" }, to: { type: "string" }, city: { type: "string" },
          key: { type: "string" }, page: { type: "string" }
        },
        required: ["kind", "title", "from", "to", "city", "key", "page"],
        additionalProperties: false
      }
    }
  },
  required: ["reply", "offers"],
  additionalProperties: false
};

const MSG = {
  fr: ["Je n'ai pas pu répondre à cette demande. Pouvez-vous la reformuler ?", "Beaucoup de questions en peu de temps : réessayez dans quelques minutes.", "L'assistant est momentanément indisponible. Réessayez dans un instant."],
  ar: ["لم أتمكن من الإجابة عن هذا الطلب. هل يمكنك صياغته بطريقة أخرى؟", "أسئلة كثيرة في وقت قصير: أعد المحاولة بعد بضع دقائق.", "المساعد غير متاح مؤقتاً. أعد المحاولة بعد قليل."],
  en: ["I couldn't answer that request. Could you rephrase it?", "Lots of questions in a short time: please try again in a few minutes.", "The assistant is briefly unavailable. Please try again in a moment."],
  es: ["No he podido responder a esta solicitud. ¿Puede reformularla?", "Muchas preguntas en poco tiempo: vuelva a intentarlo en unos minutos.", "El asistente no está disponible por un momento. Vuelva a intentarlo enseguida."]
};

const json = (data, status = 200) => new Response(JSON.stringify(data), {
  status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" }
});

// Limite simple par adresse IP (par instance de la fonction) : 20 questions par 10 minutes
const HITS = new Map();
const tooMany = ip => {
  const now = Date.now(), list = (HITS.get(ip) || []).filter(t => now - t < 600000);
  list.push(now); HITS.set(ip, list);
  if (HITS.size > 5000) HITS.clear();
  return list.length > 20;
};

// Seules les pages du site peuvent appeler l'assistant
const sameSite = (req, env) => {
  const o = req.headers.get("origin");
  if (!o) return true;
  try {
    const host = new URL(o).host;
    return [req.url, env.VOYAGY_DOMAIN, "https://voyaveo.com", "https://www.voyaveo.com", "https://voyaveo.ma", "https://voyagy.ma", "https://www.voyagy.ma"]
      .filter(Boolean).some(u => { try { return new URL(u).host === host; } catch { return false; } });
  } catch { return false; }
};

const cut = (s, n) => String(s || "").replace(/\s+/g, " ").trim().slice(0, n);

// Ne garde que les offres dont les données existent dans le catalogue
const clean = offers => (Array.isArray(offers) ? offers : []).map(o => {
  const k = KINDS.includes(o?.kind) ? o.kind : "", title = cut(o?.title, 70), up = s => cut(s, 3).toUpperCase();
  if (!k || !title) return null;
  if (k === "flight") { const from = up(o.from), to = up(o.to); return /^[A-Z]{3}$/.test(from) && /^[A-Z]{3}$/.test(to) && from !== to ? { kind: k, title, from, to } : null; }
  if (k === "hotel" || k === "activity") { const city = cut(o.city, 60); return city ? { kind: k, title, city } : null; }
  if (k === "car") return CARS.has(o.key) ? { kind: k, title, key: o.key } : null;
  if (k === "transfer") return RIDES.has(o.key) ? { kind: k, title, key: o.key } : null;
  if (k === "page") return PAGES.has(o.page) ? { kind: k, title, page: o.page } : null;
  return { kind: k, title };
}).filter(Boolean).slice(0, 3);

export const onRequest = async ({ request: req, env }) => {
  const KEY = (env.ANTHROPIC_API_KEY || "").trim();
  const MODEL = (env.VOYAGY_AI_MODEL || DEFAULT_MODEL).trim();
  // Si Claude refuse une demande, l'API la relance sur un autre modèle (pas proposé pour Haiku).
  const FALLBACK = /^claude-(opus|sonnet|fable)/.test(MODEL);
  if (req.method === "GET") return json({ ok: !!KEY });
  if (!KEY) return json({ error: "off" }, 503);
  if (req.method !== "POST") return json({ error: "method" }, 405);
  if (!sameSite(req, env)) return json({ error: "origin" }, 403);

  const raw = await req.text();
  if (raw.length > 30000) return json({ error: "size" }, 413);
  let body;
  try { body = JSON.parse(raw); } catch { return json({ error: "json" }, 400); }
  const lang = LANGS.includes(body.lang) ? body.lang : "fr", t = MSG[lang];
  const page = cut(body.page, 80).replace(/[^\w.\-]/g, "") || "index.html";
  const hist = (Array.isArray(body.messages) ? body.messages : []).slice(-12)
    .map(m => ({ role: m?.role === "assistant" ? "assistant" : "user", text: cut(m?.text, m?.role === "assistant" ? 2500 : 1000) }))
    .filter(m => m.text);
  while (hist.length && hist[0].role !== "user") hist.shift();
  if (!hist.length || hist[hist.length - 1].role !== "user" || hist.some((m, i) => i && m.role === hist[i - 1].role)) return json({ error: "messages" }, 400);

  if (!KEY) return json({ error: "config", reply: t[2], offers: [] }, 503);
  const ip = req.headers.get("cf-connecting-ip") || req.headers.get("x-forwarded-for") || "?";
  if (tooMany(ip)) return json({ error: "rate", reply: t[1], offers: [] }, 429);

  const messages = hist.map((m, i) => i === hist.length - 1
    ? { role: "user", content: [{ type: "text", text: `(Contexte du site : langue de la page « ${lang} », page « ${page} ».)` }, { type: "text", text: m.text }] }
    : { role: m.role, content: m.text });

  try {
    const client = new Anthropic({ apiKey: KEY });
    const res = await client.beta.messages.create({
      model: MODEL,
      max_tokens: 4096,   // réponses courtes : plafond volontaire pour maîtriser le coût
      ...(FALLBACK ? { betas: ["server-side-fallback-2026-07-01"], fallbacks: "default" } : {}),
      output_config: { effort: "low", format: { type: "json_schema", schema: SCHEMA } },
      system: [{ type: "text", text: SYSTEM, cache_control: { type: "ephemeral" } }],
      messages
    });
    if (res.stop_reason === "refusal" || res.stop_reason === "max_tokens") return json({ reply: t[0], offers: [] });
    const text = res.content.filter(b => b.type === "text").map(b => b.text).join("");
    let out;
    try { out = JSON.parse(text); } catch { return json({ reply: t[0], offers: [] }); }
    return json({ reply: String(out.reply || "").trim().slice(0, 2500) || t[0], offers: clean(out.offers) });
  } catch (e) {
    if (e instanceof Anthropic.RateLimitError) return json({ error: "rate", reply: t[1], offers: [] }, 429);
    if (e instanceof Anthropic.AuthenticationError) { console.error("Clé ANTHROPIC_API_KEY refusée"); return json({ error: "config", reply: t[2], offers: [] }, 503); }
    if (e instanceof Anthropic.APIError) { console.error("API Anthropic", e.status, e.message); return json({ error: "api", reply: t[2], offers: [] }, 502); }
    console.error(e);
    return json({ error: "server", reply: t[2], offers: [] }, 500);
  }
};

