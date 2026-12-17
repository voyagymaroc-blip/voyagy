// Prix des vols : fonction Cloudflare Pages (adresse /api/prices?routes=CMN-IST,CMN-PAR).
// Elle interroge l'API de données Aviasales (Travelpayouts) avec le jeton TP_TOKEN, réglé dans Cloudflare
// (projet Pages > Settings > Variables and Secrets, type « Secret »), jamais dans les fichiers du site.
// Les prix sont gardés 6 heures en cache : ils se mettent à jour tout seuls, sans appeler l'API à chaque visite.
// Ce sont les prix les plus bas trouvés récemment par les voyageurs d'Aviasales (en euros), à confirmer chez le partenaire.

const API = "https://api.travelpayouts.com/aviasales/v3/prices_for_dates";
const TTL = 6 * 3600;
const ROUTE = /^[A-Z]{3}-[A-Z]{3}$/;

const json = (data, maxAge = 1800) => new Response(JSON.stringify(data), {
  headers: { "content-type": "application/json; charset=utf-8", "cache-control": `public, max-age=${maxAge}` },
});

async function one(route, token, cache, waitUntil) {
  const key = new Request("https://voyagy-cache.invalid/prices/" + route);
  const hit = await cache.match(key);
  if (hit) return hit.json();
  const [origin, destination] = route.split("-");
  const q = new URLSearchParams({ origin, destination, currency: "eur", sorting: "price", limit: "1", one_way: "false", unique: "false" });
  let out = null;
  try {
    const r = await fetch(API + "?" + q, { headers: { "X-Access-Token": token, accept: "application/json" } });
    if (r.ok) {
      const j = await r.json();
      const d = j && j.success && Array.isArray(j.data) && j.data[0];
      if (d && Number(d.price) > 0) out = { price: Math.round(Number(d.price)), cur: "EUR", dep: String(d.departure_at || "").slice(0, 10), ret: String(d.return_at || "").slice(0, 10), stops: Number(d.transfers) || 0 };
    }
  } catch (e) { /* pas de prix pour cette route : on n'affiche rien */ }
  // Même « pas de prix » est gardé en cache (1 h) pour ne pas rappeler l'API en boucle
  const res = new Response(JSON.stringify(out), { headers: { "cache-control": `max-age=${out ? TTL : 3600}` } });
  waitUntil(cache.put(key, res));
  return out;
}

export async function onRequestGet({ request, env, waitUntil }) {
  const routes = [...new Set((new URL(request.url).searchParams.get("routes") || "").toUpperCase().split(","))].filter(r => ROUTE.test(r)).slice(0, 24);
  if (!env.TP_TOKEN || !routes.length) return json({}, 300);
  const cache = caches.default;
  const vals = await Promise.all(routes.map(r => one(r, env.TP_TOKEN, cache, waitUntil)));
  const out = {};
  routes.forEach((r, i) => { if (vals[i]) out[r] = vals[i]; });
  return json(out);
}
