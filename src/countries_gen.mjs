// Génère src/countries.json (noms de pays en 4 langues). À relancer seulement si on ajoute un pays : node src/countries_gen.mjs
import { writeFileSync } from "node:fs";
const codes = "MA TR TN SN MY AZ MV BR KE CI DO EC PH HK AE TH SG TZ ID JO MU QA VN UZ MR BH KR CV SC GB US CA EG SA OM CN JP GE DZ FR ES GR".split(" ");
const out = {};
for (const l of ["fr", "ar", "en", "es"]) {
  const d = new Intl.DisplayNames([l === "ar" ? "ar-MA" : l], { type: "region" });
  for (const c of codes) (out[c] ??= {})[l] = d.of(c);
}
out.HK = { fr: "Hong Kong", ar: "هونغ كونغ", en: "Hong Kong", es: "Hong Kong" };
writeFileSync(new URL("./countries.json", import.meta.url), JSON.stringify(out));
console.log(Object.values(out).map(v => v.fr + " / " + v.ar).join("\n"));
