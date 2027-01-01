import os, shutil, sys, importlib, json, re, html
from urllib.parse import urljoin
from datetime import date
SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "public")
sys.path.insert(0, SRC)
from mdlite import read_post, markdown
# Back-office : adresse du script Google (src/affiliates.js → leadsEndpoint, ou variable VOYAGY_API)
CONTACT = (re.search(r'contactEmail:\s*"([^"]*)"', open(os.path.join(SRC, "affiliates.js"), encoding="utf-8").read()) or [0, ""])[1].strip()
API = (os.environ.get("VOYAGY_API") or (re.search(r'leadsEndpoint:\s*"([^"]*)"', open(os.path.join(SRC, "affiliates.js"), encoding="utf-8").read()) or [0, ""])[1]).strip()
def sheet_articles():
    """Articles écrits dans le tableau de bord (onglet Articles de Google Sheets), lus à chaque construction du site."""
    if not API: return []
    import urllib.request
    try:
        with urllib.request.urlopen(API + ("&" if "?" in API else "?") + "action=articles", timeout=40) as r:
            j = json.loads(r.read().decode("utf-8"))
        if not j.get("ok"): raise ValueError(j.get("error"))
        arts = j.get("articles") or []
        # Images envoyées depuis le tableau de bord (Google Drive) : copiées dans le site, servies par Voyaveo
        import base64
        done = {}
        for x in arts:
            ref = x.get("image") or ""
            if not ref.startswith("drive:"): continue
            if ref not in done:
                with urllib.request.urlopen(API + ("&" if "?" in API else "?") + "action=image&id=" + ref[6:], timeout=60) as r:
                    im = json.loads(r.read().decode("utf-8"))
                if not im.get("ok"): raise ValueError("image " + ref)
                ext = ".png" if im.get("mime") == "image/png" else ".jpg"
                os.makedirs(OUT + "/assets/uploads", exist_ok=True)
                name = f"blog-{x['slug']}{ext}"
                open(f"{OUT}/assets/uploads/{name}", "wb").write(base64.b64decode(im["data"]))
                done[ref] = "/assets/uploads/" + name
            x["image"] = done[ref]
        return arts
    except Exception as e:                      # sur Cloudflare Pages : on arrête, l'ancienne version du site reste en ligne
        if os.environ.get("CF_PAGES") or os.environ.get("NETLIFY"): sys.exit(f"Articles Google Sheets injoignables : {e}")
        print("attention : articles Google Sheets non lus :", e); return []
SHEET_ARTS = sheet_articles()
from content_tools import T as TOOLS_T
from travel_data import DEST, MONTHS
from transport import CARS, TRANSFERS, names
from seamap import LAND, cover
from vh_pages import build_vh, build_credits
from lines_pages import build_lines, LINE_PAGES, X as LINES_X
from itin_pages import build_itins, ITIN_PAGES
from tools_pages import build_tools, home_where, home_budget, home_cruises, home_why, home_prep, flight_map, TOOL_PAGES
os.makedirs(OUT + "/assets/img", exist_ok=True)
for f in ["style.css", "tools.css", "affiliates.js", "site.js", "tools.js", "handoff.js", "assistant.js"]:
    shutil.copy(SRC + "/" + f, OUT + "/assets/" + f)
# Numéro de version des fichiers : le navigateur recharge style et scripts dès qu'ils changent
import hashlib as _hl
AV = {f: _hl.md5(open(SRC + "/" + f, "rb").read()).hexdigest()[:8] for f in ["style.css", "tools.css", "affiliates.js", "site.js", "tools.js", "handoff.js", "assistant.js"]}
for f in ["logo.png", "logo-compact.png", "logo-header.png", "logo-white.png", "logo-header.webp", "logo-white.webp", "favicon.png", "apple-touch-icon.png"]:
    shutil.copy(SRC + "/logo/" + f, OUT + "/assets/" + f)
shutil.copy(SRC + "/logo/src.png", OUT + "/assets/logo-original.png")
# Polices hébergées sur le site (aucun appel à Google Fonts)
shutil.copytree(SRC + "/fonts", OUT + "/assets/fonts", dirs_exist_ok=True)
for f in os.listdir(SRC + "/img"):
    shutil.copy(os.path.join(SRC, "img", f), OUT + "/assets/img/" + f)
# Photos légères (WebP) : « -m » pour les cartes et le mobile, « -l » pour les grands fonds sur ordinateur.
# Une nouvelle photo de src/img est convertie ici si ffmpeg est installé ; sinon la page garde le JPG.
WEBP = SRC + "/webp"
os.makedirs(WEBP, exist_ok=True)
if shutil.which("ffmpeg"):
    import subprocess
    for f in os.listdir(SRC + "/img"):
        for k, w, q in (("m", 720, 74), ("l", 1000, 45)):
            o = f"{WEBP}/{f[:-4]}-{k}.webp"
            if f.endswith(".jpg") and not os.path.exists(o):
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{SRC}/img/{f}", "-vf", f"scale='min({w},iw)':-2", "-c:v", "libwebp", "-quality", str(q), o], stdin=subprocess.DEVNULL)
shutil.copytree(WEBP, OUT + "/assets/webp", dirs_exist_ok=True)
HAS_WEBP = {f[:-7] for f in os.listdir(WEBP) if f.endswith("-l.webp") and os.path.exists(f"{WEBP}/{f[:-7]}-m.webp")}
# Numéro de version : une photo remplacée s'affiche tout de suite, même chez un visiteur qui avait l'ancienne en mémoire
WV = {n: _hl.md5(open(f"{WEBP}/{n}-m.webp", "rb").read()).hexdigest()[:6] for n in HAS_WEBP}
def _css(f):      # style sans commentaires ni retours à la ligne
    return re.sub(r"\s*\n\s*", "\n", re.sub(r"/\*.*?\*/", "", open(SRC + "/" + f, encoding="utf-8", errors="replace").read(), flags=re.S)).strip()
CSS_BASE, CSS_AR, CSS_MAIN = _css("fonts/fonts.css"), _css("fonts/fonts-ar.css"), _css("style.css") + "\n" + _css("tools.css")
CLEAN = bool(os.environ.get("CF_PAGES") or os.environ.get("VOYAGY_CLEAN"))   # sur Cloudflare : liens sans « .html » (évite une redirection à chaque clic)
SPEC = '<script type="speculationrules">' + json.dumps({
    "prefetch": [{"where": {"selector_matches": "#menu a, .bnav a"}, "eagerness": "eager"}],
    "prerender": [{"where": {"and": [{"href_matches": "/*"}, {"not": {"href_matches": ["/admin/*", "/api/*", "/assets/*"]}}, {"not": {"selector_matches": "[target=_blank], [data-aff], [data-setlang]"}}]}, "eagerness": "moderate"}]}) + "</script>"
def fast(doc, P, ar):
    """Dernière étape : style dans la page (rien à attendre avant l'affichage), liens directs, pages préparées avant le clic."""
    css = (CSS_BASE + (CSS_AR if ar else "")).replace("url(", f"url({P}assets/fonts/") + CSS_MAIN
    doc = re.sub(r'<link rel="stylesheet"[^>]*>\n?', "", doc)
    if CLEAN:
        def cl(m):
            u, h = m[2], m[3] or ""
            if re.match(r"[a-z]+:|//", u): return m[0]
            return f'{m[1]}"{re.sub(r"(^|/)index$", lambda k: k[1], u) or "./"}{h}"'
        doc = re.sub(r'(<a\b[^>]*?\bhref=|data-consent-href=)"([^"#?]*)\.html([#?][^"]*)?"', cl, doc)
    return doc.replace("</head>", f"<style>{css}</style>\n</head>", 1).replace("</body>", SPEC + "\n</body>", 1)
def full_photo(body):
    """La photo du haut couvre tout le bloc : titre, carte de recherche et chiffres (un seul fond, sans coupure)."""
    m = re.match(r'\s*<section class="(band ahead[^"]*)" style="([^"]*)">(.*?)</section>(?=<div class="(?:csw|wstats))', body, re.S)
    if not m: return body
    end = re.compile(r'<div class="csub"|<section\b').search(body, m.end())
    if not end: return body
    return f'<div class="topbg" style="{m[2]}"><section class="{m[1]}">{m[3]}</section>{body[m.end():end.start()]}</div>{body[end.start():]}'
def light(doc, P, ar):
    """Remplace les photos JPG et les logos par leur version légère, et charge en priorité la grande photo et les polices."""
    doc = re.sub(r'(<img src="[^"]*?assets/)img/([\w-]+)\.jpg"', lambda m: f'{m[1]}webp/{m[2]}-m.webp?v={WV[m[2]]}"' if m[2] in HAS_WEBP else m[0], doc)
    doc = re.sub(r'(<img src="[^"]*?assets/logo-(?:header|white))\.png"', r'\1.webp"', doc)
    first = []
    def bg(m):
        if m[3] not in HAS_WEBP: return m[0]
        u = f"{m[2]}assets/webp/{m[3]}"
        first.append((u, WV[m[3]]))
        return f'style="--l:url({u}-l.webp?v={WV[m[3]]});--m:url({u}-m.webp?v={WV[m[3]]});{m[1]}var(--b){m[4]}"'
    doc = re.sub(r'style="([^"]*?)url\(([^)"]*?)assets/img/([\w-]+)\.jpg\)([^"]*)"', bg, doc)
    pre = "".join(f'<link rel="preload" as="font" type="font/woff2" href="{P}assets/fonts/{x}" crossorigin>\n' for x in (["cairo-0d2badd451.woff2"] if ar else ["inter-6327a85b52.woff2", "outfit-97312486bc.woff2"]))
    if first:
        pre = (f'<link rel="preload" as="image" type="image/webp" href="{first[0][0]}-m.webp?v={first[0][1]}" media="(max-width:640px)" fetchpriority="high">\n'
               f'<link rel="preload" as="image" type="image/webp" href="{first[0][0]}-l.webp?v={first[0][1]}" media="(min-width:640.1px)" fetchpriority="high">\n') + pre
    return doc.replace('<link rel="stylesheet"', pre + '<link rel="stylesheet"', 1)
if os.path.isdir(SRC + "/uploads"):                      # images ajoutées depuis le CMS
    shutil.copytree(SRC + "/uploads", OUT + "/assets/uploads", dirs_exist_ok=True)
shutil.copytree(SRC + "/admin", OUT + "/admin", dirs_exist_ok=True)   # tableau de bord
shutil.rmtree(OUT + "/admin/cms", ignore_errors=True)
_adm = open(OUT + "/admin/index.html", encoding="utf-8").read()       # même numéro de version que sur le site
open(OUT + "/admin/index.html", "w", encoding="utf-8").write(_adm.replace("../assets/affiliates.js", "../assets/affiliates.js?v=" + AV["affiliates.js"]))
# Cloudflare Pages : en-têtes HTTP (l'espace admin n'est jamais indexé par Google)
# Page « Planifier mon voyage » (demande par e-mail) : masquée tant que Voyaveo ne répond pas aux visiteurs
PLAN_ON = False
if not PLAN_ON:   # ancienne adresse de la page e-mail -> calculateur de budget
    open(OUT + "/_redirects", "w", newline="\n").write("".join(f"/{p}planifier.html /{p}budget.html 301\n/{p}planifier /{p}budget 301\n" for p in ["", "ar/", "en/", "es/"]))
open(OUT + "/_headers", "w", newline="\n").write(
    "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
    "  Permissions-Policy: camera=(), microphone=(), geolocation=()\n"
    # Pages : gardées 5 minutes par le navigateur, pour que la page préparée avant le clic serve vraiment
    + "".join(f"{r}\n  Cache-Control: public, max-age=300\n" for r in ["/", "/:page", "/ar/*", "/en/*", "/es/*"])
    # Fichiers gardés en mémoire par le navigateur : les styles et scripts ont un numéro de version, les polices ne changent pas
    + "".join(f"/assets/{f}\n  Cache-Control: public, max-age=31536000, immutable\n" for f in AV)
    + "/assets/fonts/*.woff2\n  Cache-Control: public, max-age=31536000, immutable\n"
    + "".join(f"/assets/{f}\n  Cache-Control: public, max-age=2592000\n" for f in ["webp/*", "img/*", "maps/*", "logo-header.webp", "logo-white.webp", "favicon.png"])
    + "/admin/*\n  X-Robots-Tag: noindex, nofollow\n  X-Frame-Options: DENY\n  Cache-Control: no-store\n"
    # le tableau de bord ne charge que ses propres scripts, et ne parle qu'au script Google
    "  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data: blob: https:; connect-src 'self' https://open.er-api.com https://script.google.com https://script.googleusercontent.com; frame-src https://lookerstudio.google.com; frame-ancestors 'none'; base-uri 'none'; form-action 'self'; object-src 'none'\n")
# Cloudflare Pages : seule l'adresse /api/* passe par une fonction (l'assistant) ; tout le reste est servi directement, sans quota
open(OUT + "/_routes.json", "w", newline="\n").write('{"version": 1, "include": ["/api/*"], "exclude": []}\n')

# Adresse du site : variable VOYAGY_DOMAIN, sinon la valeur ci-dessous.
DOMAIN = (os.environ.get("VOYAGY_DOMAIN") or "https://voyaveo.com").rstrip("/")   # domaine fixe : les liens canoniques ne pointent jamais vers *.pages.dev
# Script Travelpayouts (vérification + Drive), collé dans src/travelpayouts.html
TP_SCRIPT = re.sub(r"<!--.*?-->", "", open(SRC + "/travelpayouts.html", encoding="utf-8").read(), flags=re.S).strip()
LANGS = os.environ.get("VOYAGY_LANGS", "fr,ar,en,es").split(",")  # le français reste à la racine
LC = {c: importlib.import_module("content_" + c).S for c in LANGS}
from legal_pages import legal_page, FILE as LEGAL_FILE
from privacy_pages import privacy_page, cookies_page, CK as _CK
CK_LINK = {c: _CK[c]["title"] for c in _CK}
COPY = {'fr': 'Tous droits réservés.', 'ar': 'جميع الحقوق محفوظة.', 'en': 'All rights reserved.', 'es': 'Todos los derechos reservados.'}
SKIP = {'fr': 'Aller au contenu', 'ar': 'الانتقال إلى المحتوى', 'en': 'Skip to content', 'es': 'Ir al contenido'}
CK_MORE = {"fr": "En savoir plus", "ar": "اعرف المزيد", "en": "Learn more", "es": "Más información"}
for _c in LANGS: LC[_c]["legal"][LEGAL_FILE] = legal_page(_c, DOMAIN)   # mentions légales et conditions d'utilisation
# Réseaux sociaux Voyaveo (pied de page de toutes les pages, À propos, Contact, données Google)
SOCIAL = [
 ("Instagram", "https://www.instagram.com/voyaveo/", '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>'),
 ("TikTok", "https://www.tiktok.com/@voyaveo", '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5M14 3c.5 2.6 2.3 4.3 5 4.5"/>'),
 ("Facebook", "https://www.facebook.com/profile.php?id=61597383887681", '<path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V21M6 10.5h8"/>'),
 ("LinkedIn", "https://www.linkedin.com/company/voyaveo/", '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V17M8 7.5v.01M12 17v-6.5M12 13.5a2.5 2.5 0 0 1 5 0V17"/>'),
 ("YouTube", "https://www.youtube.com/channel/UCIEwfev1DSpF9xnizjhHbZw", '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10.5 9.5v5l4.5-2.5z" fill="currentColor"/>')]
def social(cls="soc", labels=False):
    # LinkedIn : « viewAsMember » montre la page publique, même à l'administrateur connecté (sinon LinkedIn ouvre son tableau de bord)
    return f'<div class="{cls}">' + "".join(f'<a href="{u}{"?viewAsMember=true" if n == "LinkedIn" else ""}" target="_blank" rel="noopener me" aria-label="{n}"><svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>{"<span>" + n + "</span>" if labels else ""}</a>' for n, u, p in SOCIAL) + "</div>"
# Assistant IA (payant, voir LISEZMOI) : False = bloqué, rien ne s'affiche sur le site. True = activé.
AI_ON = False
ORG_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Voyaveo", "url": DOMAIN + "/",
    "logo": DOMAIN + "/assets/logo.png", "sameAs": [u for _, u, _ in SOCIAL]}) + "</script>"

# Catalogue lu par l'assistant IA (functions/api/assistant.js, via lib/assistant/catalog.mjs) : destinations, croisières, transport, pages du site
def ai_catalog():
    from travel_data import CRUISES
    from transport import BY_DEST
    F = importlib.import_module("content_fr").S
    pages = [("destinations.html", "Où partir ? Idées par mois, budget et visa"),
             ("vols.html", "Recherche de vols"), ("visa.html", "Visas pour un passeport marocain, pays par pays"), ("budget.html", "Calculateur de budget"),
             ("croisieres.html", "Croisières accessibles depuis le Maroc"), ("croisiere-depuis-le-maroc.html", "Guide : partir en croisière depuis le Maroc"),
             ("transport.html", "Location de voiture et transferts aéroport"), ("avant-de-partir.html", "Avant de partir : assurance, eSIM, VPN"),
             ("esim-voyage.html", "Guide eSIM de voyage"), ("que-faire-a-marrakech.html", "Que faire à Marrakech"), ("affiliation.html", "Liens partenaires")]
    pages += [(f"voyage-{d['slug']}.html", "Fiche destination : " + d["name"]["fr"]) for d in DEST]
    return {
     "departures": [{"city": c, "iata": i} for c, i in F["home"]["from_list"]],
     "popular_flights": [{"city": c, "iata": i} for c, i in F["home"]["to_list"]],
     "visa_codes": {"free": "sans visa", "online": "visa ou autorisation en ligne, ou visa à l'arrivée", "visa": "visa à demander avant le départ", "home": "au Maroc"},
     "destinations": [{"page": f"voyage-{d['slug']}.html", "name": d["name"]["fr"], "country": d["cc"], "iata": d.get("iata"), "best_months": d["months"], "tags": d["tags"],
                       "visa": d["visa"], "intro": d["intro"]["fr"], "to_do": d.get("todo", {}).get("fr", []),
                       "car": BY_DEST.get(d["slug"], (None, None))[0], "transfer": BY_DEST.get(d["slug"], (None, None))[1]} for d in DEST],
     "cruises": [{"name": c["name"]["fr"], "departure_ports": c["ports"]["fr"], "months": c["months"], "nights": c["nights"], "visa": c["visa"], "note": c["note"]["fr"]} for c in CRUISES],
     "cars": [{"key": k, "city": n[0]} for k, n in CARS], "transfers": [{"key": k, "country": n[0]} for k, n in TRANSFERS],
     "pages": [{"file": f, "about": a} for f, a in pages]}
_aid = os.path.join(ROOT, "lib", "assistant")
if os.path.isdir(_aid):
    open(os.path.join(_aid, "catalog.mjs"), "w", encoding="utf-8", newline="\n").write(
        "// Fichier créé par src/build.py : ne pas modifier à la main.\nexport default " + json.dumps(ai_catalog(), ensure_ascii=False, indent=1) + ";\n")

ICO = {
 "plane": '<path d="M21 15.5v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V8.5l-8 5v2l8-2.5V18l-2 1.5V21l3.5-1 3.5 1v-1.5L13 18v-5z"/>',
 "bed": '<path d="M3 7v12M3 14h18v5M21 14v-2a3 3 0 0 0-3-3h-7v5M7 12a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z"/>',
 "ship": '<path d="M4 15l2 5h12l2-5H4zM6 15V9h12v6M10 9V5h4v4"/>',
 "ticket": '<path d="M3 8a2 2 0 0 0 0 4v4h18v-4a2 2 0 0 0 0-4V4H3zM13 4v16" transform="translate(0 2) scale(1 .85)"/>',
 "sim": '<path d="M7 3h7l4 4v14H7zM10 12h5v5h-5z"/>',
 "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14"/>',
 "pen": '<path d="M4 20h4L19 9l-4-4L4 16zM13.5 6.5l4 4"/>',
 "doc": '<path d="M6 3h9l4 4v14H6zM9 12h7M9 16h5M9 8h3"/>',
 "calc": '<path d="M5 3h14v18H5zM8 7h8M8 12h.01M12 12h.01M16 12h.01M8 16h.01M12 16h.01M16 16h.01"/>',
 "car": '<path d="M4 16v-4l2-5h12l2 5v4zM4 12h16M7.5 16v2.5M16.5 16v2.5M7.5 14h.01M16.5 14h.01"/>',
 "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>'}
SPARK = '<svg viewBox="0 0 40 40"><path d="M20 3l4 13 13 4-13 4-4 13-4-13-13-4 13-4z" fill="#013885"/><circle cx="32" cy="8" r="3" fill="#ffc400"/></svg>'
NAV = [("vols.html", "flights", "plane"), ("hotels.html", "hotels", "bed"),
       ("croisieres.html", "cruises", "ship"), ("destinations.html", "where", "map"),
       ("blog.html", "blog", "pen")]   # Visa et Budget : pied de page et fiches destination
GUIDES = ["croisiere-depuis-le-maroc.html", "que-faire-a-marrakech.html", "esim-voyage.html"]
PIMG = ["caraibes", "souk", "h-city"]
CUR_OPTS = "".join(f'<option value="{c}">{c}</option>' for c in ["MAD", "EUR", "USD", "GBP", "CAD", "CHF", "AED", "SAR", "QAR", "TRY"])   # même liste que V.CURS (affiliates.js)
CR_LINK = {"fr": "Crédits photos", "ar": "حقوق الصور", "en": "Photo credits", "es": "Créditos fotográficos"}

_SKIP = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<title>.*?</title>|<option\b.*?</option>|<textarea\b.*?</textarea>|<[^>]+>)", re.S | re.I)
def nbsp_fr(doc):
    """Typographie française : espace insécable avant ? ! : ; » et après « (jamais de signe seul en début de ligne)."""
    out = []
    for i, part in enumerate(_SKIP.split(doc)):
        if i % 2 == 0:
            part = re.sub(r" ([?!:;»])", "\u00a0\\1", part)
            part = part.replace("« ", "«\u00a0")
        out.append(part)
    return "".join(out)

# Montants : chaque somme en euros ou en dirhams est repérée pour afficher son équivalent dans la devise du visiteur (site.js)
_NUM = r"\d{1,3}(?:[ \u00a0\u202f.,]\d{3})+|\d+"
_CUR = {"€": "EUR", "euros": "EUR", "euro": "EUR", "يورو": "EUR", "EUR": "EUR", "DH": "MAD", "MAD": "MAD", "درهم": "MAD", "dirhams": "MAD", "dírhams": "MAD"}
_AMT = re.compile(r"(?:(€|MAD) ?(" + _NUM + r")(?![\d]))|(?:(?<![\d.,])(" + _NUM + r")[ \u00a0\u202f]?(€|euros?|يورو|EUR|DH|MAD|درهم|dírhams|dirhams)(?![\w]))")
def _amt(m):
    sym, num = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
    v = re.sub(r"[ \u00a0\u202f.,]", "", num)
    return f'<span class="amt" data-v="{v}" data-c="{_CUR[sym]}">{m.group(0)}</span>'
def tag_amounts(doc):
    out = []
    for i, part in enumerate(_SKIP.split(doc)):
        out.append(_AMT.sub(_amt, part) if i % 2 == 0 else part)
    return "".join(out)

CURASK = {"fr": "Votre devise|Les prix du site s'afficheront aussi dans cette devise.|Utiliser|Choisir une autre devise|Fermer",
          "ar": "عملتك|ستظهر أسعار الموقع أيضاً بهذه العملة.|استخدام|اختيار عملة أخرى|إغلاق",
          "en": "Your currency|Prices on the site will also be shown in this currency.|Use|Choose another currency|Close",
          "es": "Su moneda|Los precios del sitio también se mostrarán en esta moneda.|Usar|Elegir otra moneda|Cerrar"}
PAGES = ["index.html", "vols.html", "hotels.html", "destinations.html", "blog.html"] + GUIDES + ["a-propos.html", "affiliation.html", "confidentialite.html", "contact.html", "mentions-legales.html", "cookies.html", "credits-photos.html"] + TOOL_PAGES + LINE_PAGES + ITIN_PAGES
GUIDE_CAT = ["cruise", "destination", "tips"]
BLOG = os.path.join(ROOT, "content", "blog")
# Publication programmée : un article daté dans le futur n'apparaît nulle part avant sa date.
# Le site doit être reconstruit chaque jour (déclencheur quotidien du script Google, voir LISEZMOI.md). VOYAGY_DATE=2026-12-21 simule une date.
TODAY = os.environ.get("VOYAGY_DATE") or date.today().isoformat()
def unlink(h, posts):
    """Un lien vers un article pas encore publié (date future) devient du texte simple, jusqu'à sa publication."""
    ok = {f'blog-{q["slug"]}.html' for q in posts}
    return re.sub(r'<a href="(blog-[^"]+\.html)">(.*?)</a>', lambda m: m.group(0) if m.group(1) in ok else m.group(2), h)
def is_live(p): return not p.get("draft") and str(p.get("date", ""))[:10] <= TODAY
def nice_date(d, lang):
    try: y, m, j = (int(x) for x in str(d)[:10].split("-"))
    except ValueError: return str(d or "")
    return f"{j} {MONTHS[lang][m - 1]} {y}"
def load_posts(lang):
    d = os.path.join(BLOG, lang)
    out = []
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith(".md"):
                p = read_post(os.path.join(d, f)); p["slug"] = f[:-3]; p["source"] = "file"; out.append(p)
    for a in SHEET_ARTS:                              # articles du tableau de bord : remplacent un fichier de même adresse
        if a.get("lang") != lang or not (a.get("body") or "").strip(): continue   # traduction sans texte : pas publiée
        p = {k: a[k] for k in ("title", "seo_title", "description", "category", "image", "date", "cta_partner", "cta_route", "cta_city", "cta_act", "cta_label") if a.get(k)}
        body = a.get("body") or ""
        p.update(slug=a["slug"], source="sheet", html=markdown(body), minutes=max(1, round(len(re.findall(r"\w+", body)) / 200)))
        out = [q for q in out if q["slug"] != p["slug"]] + [p]
    for p in out:
        if lang == "fr":                              # espaces insécables avant : ; ? ! et dans les guillemets
            for k in ("title", "seo_title", "description", "html"):
                if p.get(k): p[k] = re.sub(r" ([:;?!»])", "\u00a0\\1", p[k]).replace("« ", "«\u00a0")
        m = re.match(r"^/assets/maps/article-([a-z-]+)\.svg$", p.get("image") or "")
        dst = m and next((x for x in DEST if x["slug"] == m[1]), None)
        if dst:                                       # image d'article dessinée : carte Casablanca → destination
            sv = flight_map(dst, lang, "")
            os.makedirs(OUT + "/assets/maps", exist_ok=True)
            open(f"{OUT}/assets/maps/article-{m[1]}.svg", "w", encoding="utf-8").write(cover(sv, "vol-" + m[1]))
    return sorted(out, key=lambda p: str(p.get("date", "")), reverse=True)
POSTS_ALL = {}
# Ville : (requête envoyée à Booking, image)
CITY = [("Marrakech", "marrakech"), ("Istanbul", "istanbul"), ("Paris", "paris"), ("Agadir", "agadir"),
        ("Barcelona", "barcelone"), ("Dubai", "dubai"), ("Chefchaouen", "chefchaouen"), ("Merzouga", "desert")]
ROUTES = ["CMN-IST", "CMN-PAR", "RAK-LON", "TNG-MAD", "CMN-JED", "CMN-DXB"]
POP = [("Marrakech", "RAK"), ("Istanbul", "IST"), ("Paris", "PAR"), ("Agadir", "AGA"), ("Dubai", "DXB")]

def url(lang, f):
    """Adresse publique d'une page. Cloudflare Pages sert les pages sans « .html » (voyaveo.com/vols) :
    les adresses données à Google (canonique, hreflang, sitemap) sont écrites ainsi, pour éviter une redirection."""
    f = re.sub(r"(^|/)index\.html$", r"\1", f)
    f = re.sub(r"\.html(?=$|#)", "", f)
    return f"{DOMAIN}/{'' if lang == 'fr' else lang + '/'}{f}"

def rel(frm, to, f):
    """Lien relatif d'une page en langue `frm` vers la même page en langue `to`."""
    if frm == to: return f
    up = "" if frm == "fr" else "../"
    return up + ("" if to == "fr" else to + "/") + f

def build(lang):
    S = LC[lang]
    rtl = S["dir"] == "rtl"
    P = "" if lang == "fr" else "../"
    D = "270deg" if rtl else "90deg"
    dest = OUT if lang == "fr" else os.path.join(OUT, lang)
    os.makedirs(dest, exist_ok=True)
    U, TT = S["ui"], TOOLS_T[lang]
    # Assistant IA : fenêtre cachée tant que /api/assistant ne répond pas (clé absente ou aperçu local)
    ai_box = f"""<div class="ai" id="ai" hidden data-wait="{html.escape(TT['ai_wait'])}" data-err="{html.escape(TT['ai_err'])}" data-kinds="{html.escape(json.dumps(TT['ai_kinds'], ensure_ascii=False))}">
<button type="button" class="ai-fab" id="ai-open" aria-expanded="false" aria-controls="ai-panel"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h.01M12 10h.01M16 10h.01"/></svg><span>{TT['ai_fab']}</span></button>
<section class="ai-panel" id="ai-panel" role="dialog" aria-labelledby="ai-title" hidden>
<div class="ai-hd"><div><strong id="ai-title">{TT['ai_h']}</strong><span>{TT['ai_sub']}</span></div><button type="button" class="ai-reset" id="ai-reset">{TT['ai_new']}</button><button type="button" class="ai-x" id="ai-close" aria-label="{TT['ai_close']}">×</button></div>
<div class="ai-log" id="ai-log" aria-live="polite"><p class="ai-m bot">{TT['ai_hello']}</p></div>
<div class="ai-sugg" id="ai-sugg">{"".join(f'<button type="button">{html.escape(q)}</button>' for q in TT['ai_sugg'])}</div>
<form class="ai-f" id="ai-form"><input id="ai-q" maxlength="1000" autocomplete="off" placeholder="{TT['ai_ph']}" aria-label="{TT['ai_ph']}"><button class="btn" type="submit">{TT['ai_send']}</button></form>
<p class="ai-note">{TT['ai_note']}</p>
</section></div>
<script defer src="{P}assets/assistant.js?v={AV['assistant.js']}"></script>""" if AI_ON else ""
    U["nav"].update(where=TT["nav_where"], visa=TT["nav_visa"], budget=TT["nav_budget"])
    def head_bg(img):
        return f'background-image:linear-gradient({D},#002a6bee,#01388599),url({P}assets/img/{img}.jpg)'

    def page(fname, title, desc, body, active=None, head="", only=None, img=None, og="website"):
        body = full_photo(body)
        avail = only or LANGS                     # langues où la page existe vraiment
        title, desc = html.escape(title, quote=False), html.escape(desc)
        nav = "".join(f'<a href="{h}"{" aria-current=page" if h==active else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ICO[i]}</svg>{U["nav"][k]}</a>' for h, k, i in NAV)
        alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{url(c, fname)}">\n' for c in avail) + f'<link rel="alternate" hreflang="x-default" href="{url("fr" if "fr" in avail else avail[0], fname)}">'
        langs = "".join(f'<a href="{rel(lang, c, fname if c in avail else "blog.html")}" hreflang="{c}" lang="{c}" data-setlang="{c}"{" aria-current=true" if c==lang else ""}>{LC[c]["name"]}<small>{LC[c]["short"]}</small></a>' for c in LANGS)
        fonts = (f'<link rel="stylesheet" href="{P}assets/fonts/fonts-ar.css">' if lang == "ar" else "")
        bn = U["bnav"]
        bnav = "".join(f'<a href="{h}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICO[i]}</svg><span>{t}</span></a>' for h, t, i in [
            ("index.html", bn[0], "home"), ("vols.html", bn[1], "plane"), ("hotels.html", bn[2], "bed"),
            ("croisieres.html", bn[3], "ship"), ("destinations.html", TT["nav_where"], "map")])
        doc = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{S['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{U['search_meta']}">
<meta name="description" content="{desc}">
<link rel="canonical" href="{url(lang, fname)}">
{alts}
<meta property="og:locale" content="{S['locale']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{og}">
<meta property="og:image" content="{img or DOMAIN + "/assets/img/hero.jpg"}">
<meta property="og:url" content="{url(lang, fname)}">
<meta name="twitter:card" content="summary_large_image">
{head}
<link rel="stylesheet" href="{P}assets/fonts/fonts.css">{fonts}
<link rel="stylesheet" href="{P}assets/style.css?v={AV['style.css']}">
<link rel="stylesheet" href="{P}assets/tools.css?v={AV['tools.css']}">
<link rel="icon" type="image/png" href="{P}assets/favicon.png">
<link rel="apple-touch-icon" href="{P}assets/apple-touch-icon.png">
<meta name="theme-color" content="#013885">
{TP_SCRIPT}
</head>
<body data-curask="{CURASK[lang]}" data-consent="{U['consent'][0]}" data-consent-yes="{U['consent'][1]}" data-consent-no="{U['consent'][2]}" data-consent-more="{CK_MORE[lang]}" data-consent-href="{P}cookies.html">
<a class="skip" href="#contenu">{SKIP[lang]}</a>
<div class="tb"><div class="wrap"><span class="trust">{"".join(f"<span>{t}</span>" for t in U["trust"])}</span><span class="tbr"><a href="a-propos.html">{U["how"]}</a><a data-contact="whatsapp" data-hide-self href="#">WhatsApp</a></span></div></div>
<header class="top"><div class="wrap"><a class="logo" href="index.html"><img src="{P}assets/logo-header.png" alt="Voyaveo" width="900" height="299"></a>
<nav id="menu" aria-label="{U['nav_aria']}">{nav}</nav>
<div class="hact"><div class="lang"><button type="button" id="langbtn" aria-expanded="false" aria-controls="langmenu" aria-label="{U['lang_aria']}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9s1.3-6.3 3.8-9z"/></svg>{S['short']}<span class="curlab" data-cur-label></span></button><div class="langmenu" id="langmenu" hidden>{langs}<label class="cursel">{TT['cur_lbl']}<select id="cursel">{CUR_OPTS}</select></label></div></div>
<a class="btn hcta" href="budget.html">{U['cta']}</a>
<button class="burger" id="burger" aria-expanded="false" aria-controls="menu" aria-label="{U['menu']}"><span></span><span></span><span></span></button></div></div></header>
<main id="contenu" tabindex="-1">
{body}
</main>
<footer>
<div class="wrap fwrap">
<div><a class="logo" href="index.html"><img src="{P}assets/logo-white.png" alt="Voyaveo" width="900" height="389" loading="lazy"></a><p>{U['tagline']}</p>{social()}</div>
<div><strong>{U['f_guides']}</strong>{"".join(f'<a href="{g}">{S["posts"][i][2]}</a>' for i, g in enumerate(GUIDES))}<a href="blog.html">{U["nav"]["blog"]}</a></div>
<div><strong>{TT["nav_where"]}</strong><a href="destinations.html">{U["nav"]["destinations"]}</a><a href="visa.html">{TT["v_h1"]}</a><a href="budget.html">{TT["bud_btn"]}</a><a href="croisieres.html">{U["nav"]["cruises"]}</a><a href="compagnies-croisiere.html">{LINES_X["compare"][["fr","ar","en","es"].index(lang)]}</a><a href="transport.html">{TT["k_nav"]}</a><a href="avant-de-partir.html">{TT["p_nav"]}</a></div>
<div><strong>Voyaveo</strong><a href="a-propos.html">{S['legal']['a-propos.html'][0]}</a><a href="affiliation.html">{S['legal']['affiliation.html'][0]}</a><a href="confidentialite.html">{S['legal']['confidentialite.html'][0]}</a><a href="contact.html">{S['legal']['contact.html'][0]}</a><a href="mentions-legales.html">{S['legal']['mentions-legales.html'][0]}</a><a href="cookies.html">{CK_LINK[lang]}</a><a href="credits-photos.html">{CR_LINK[lang]}</a></div>
<div class="fnl"><strong>{TT['nl_title']}</strong><p>{TT['nl_sub']}</p>
<form class="nl-f" id="nl" novalidate data-ok="{html.escape(TT['nl_ok'])}" data-err="{html.escape(TT['nl_err'])}" data-okmail="{html.escape(TT['nl_ok_mail'])}">
<div class="fnl-row"><input type="email" name="email" required autocomplete="email" placeholder="{TT['nl_ph']}" aria-label="{TT['nl_ph']}"><button class="btn" type="submit">{TT['nl_btn']}</button></div>
<p class="fnl-note">{TT['nl_note']} <a href="confidentialite.html">{TT['nl_priv_link']}</a></p>
<input type="text" name="site" tabindex="-1" autocomplete="off" class="nl-hp" aria-hidden="true">
<p class="nl-msg" role="status" hidden></p></form></div>
</div><div class="fbot"><p>{U['f_disc']}</p><p>© {__import__("datetime").date.today().year} Voyaveo. {COPY[lang]}</p></div></footer>
<nav class="bnav" aria-label="{U['bnav_aria']}">{bnav}</nav>
<a class="wa" data-contact="whatsapp" data-hide-self href="#" aria-label="WhatsApp Voyaveo">WhatsApp</a>
<script defer src="{P}assets/affiliates.js?v={AV['affiliates.js']}"></script>
<script defer src="{P}assets/site.js?v={AV['site.js']}"></script>
<script defer src="{P}assets/tools.js?v={AV['tools.js']}"></script>
<script defer src="{P}assets/handoff.js?v={AV['handoff.js']}"></script>
{ai_box}
{ORG_LD if fname == "index.html" else ""}
</body>
</html>"""
        if lang in ("fr", "ar"):
            doc = nbsp_fr(doc)
        doc = tag_amounts(doc)
        # adresse e-mail écrite en clair (lisible sans JavaScript et par les lecteurs d'écran)
        if CONTACT: doc = re.sub(r'<a data-contact="email" href="#"([^>]*)></a>', lambda m: f'<a data-contact="email" href="mailto:{CONTACT}"{m.group(1)}>{CONTACT}</a>', doc)
        doc = light(doc, P, lang == "ar")
        if fname == "404.html":     # servie à n'importe quelle adresse : liens absolus, jamais indexée
            doc = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>\n?', "", doc).replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
            base = "/" if lang == "fr" else f"/{lang}/"
            fix = lambda u: u if re.match(r"[a-z]+:|/|#|$", u) else urljoin(base, re.sub(r"(?:404|index)\.html$", "", u) or "./")
            doc = re.sub(r'\b(href|src|data-consent-href)="([^"]*)"', lambda m: f'{m[1]}="{fix(m[2])}"', doc)
            doc = re.sub(r'url\(([^)]*)\)', lambda m: f'url({fix(m[1])})', doc)
        doc = fast(doc, "/" if fname == "404.html" else P, lang == "ar")
        open(os.path.join(dest, fname), "w", encoding="utf-8").write(doc)

    def box(title, text, key, label):
        return f'<div class="box"><h3>{title}</h3><p>{text}</p><a class="btn" data-aff="{key}" href="#">{label}</a></div>'
    DISC = ""   # encadré « liens affiliés » retiré à la demande ; la page affiliation.html reste liée en haut et en pied de page

    cards = "".join(f'<a class="post" href="{g}"><img class="art" src="{P}assets/img/{PIMG[i]}.jpg" alt="" loading="lazy"><div class="t"><h3>{S["posts"][i][0]}</h3><p>{S["posts"][i][1]}</p></div></a>' for i, g in enumerate(GUIDES))
    city_tiles = "".join(f'<a class="city" data-city="{q}" href="#"><img src="{P}assets/img/{img}.jpg" alt="{S["cities"][i]}" loading="lazy"><span>{S["cities"][i]}<small>{U["see_hotels"]}</small></span></a>' for i, (q, img) in enumerate(CITY))
    FAQS = S["faq"][:3] + [TT["faq_cur"], TT["faq_pay"]] + S["faq"][3:]   # devises et paiement
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
    H = S["home"]
    faq_ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    prev_g, next_g = ("&#8594;", "&#8592;") if rtl else ("&#8592;", "&#8594;")
    def cnav(t):
        return f'<div class="cnav"><button type="button" data-for="{t}" data-dir="-1" aria-label="{U["prev"]}">{prev_g}</button><button type="button" data-for="{t}" data-dir="1" aria-label="{U["next"]}">{next_g}</button></div>'
    opts = lambda L: "".join(f'<option value="{n} ({c})"></option>' for n, c in L)
    sel_n = lambda i: f'<select id="{i}">' + "".join(f'<option{" selected" if k==2 else ""}>{k}</option>' for k in range(1, 7)) + "</select>"
    RIMG = {"IST": "istanbul", "PAR": "paris", "DXB": "dubai", "BCN": "barcelone", "RAK": "marrakech", "AGA": "agadir", "LON": "londres", "MAD": "madrid", "JED": "djeddah"}
    RIMG = {k: v for k, v in RIMG.items() if os.path.exists(os.path.join(SRC, "img", v + ".jpg"))}
    routes = "".join(f'<a class="route rimg" data-route="{r}" href="#"><img src="{P}assets/img/{RIMG.get(r[-3:], "flight")}.jpg" alt="" loading="lazy"><b>{H["routes"][i]}</b><span>{H["compare"]}</span></a>' for i, r in enumerate(ROUTES))
    pop = " ".join(f'<a href="#" data-q="{q}" data-iata="{c}" data-label="{S["pop"][i]}">{S["pop"][i]}</a>' for i, (q, c) in enumerate(POP))
    T = H["tabs"]

    PTN = [("Aviasales", "fl"), ("Kiwi.com", "fl"), ("AirHelp", "fl"), ("Booking.com", "ho"), ("GetYourGuide", "ac"), ("Expedia", "cr"), ("Klook", "ac"), ("Go City", "ac"), ("KKday", "ac"), ("WeGoTrip", "ac"), ("Airalo", "es"), ("Yesim", "es"), ("Localrent", "ca"), ("BikesBooking", "ca"), ("Kiwitaxi", "tr"), ("Intui", "tr"), ("GetTransfer", "tr"), ("Welcome Pickups", "tr"), ("EKTA", "in")]
    PICO = {"fl": "plane", "ho": "bed", "ac": "ticket", "cr": "ship", "es": "sim", "ca": "car", "tr": "car", "in": "doc"}
    ptn = "".join(f'<li><span class="pi"><svg viewBox="0 0 24 24" aria-hidden="true">{ICO[PICO[c]]}</svg></span><div><small>{TT["pt_cat"][c]}</small><b>{n}</b></div></li>' for n, c in PTN)
    flight_form = f"""<form class="sf" id="f-flight" data-tab="flight">
<div class="trip" role="radiogroup" aria-label="{H['trip_aria']}"><label><input type="radio" name="trip" id="t-rt" value="rt" checked> {H['rt']}</label><label><input type="radio" name="trip" id="t-ow" value="ow"> {H['ow']}</label></div>
<label>{H['from']}<input id="v-from" list="dl-from" value="{H['from_list'][0][0]} ({H['from_list'][0][1]})" autocomplete="off" required></label>
<label>{H['to']}<input id="v-to" list="dl-to" placeholder="{H['to_ph']}" autocomplete="off" required></label>
<label>{H['out']}<input id="v-out" type="date" required></label>
<label id="v-retl">{H['ret']}<input id="v-ret" type="date"></label>
<label>{H['pax']}{sel_n('v-n')}</label>
<button class="btn" type="submit">{H['search']}</button>
<datalist id="dl-from">{opts(H['from_list'])}</datalist><datalist id="dl-to">{opts(H['to_list'])}</datalist>
<p class="ferr" id="v-err" role="alert" hidden>{H['err']}</p></form>"""

    # Pages Vols et Hôtels (vh_pages.py)
    build_vh(lang, P, page, head_bg, DISC, url, flight_form, routes, H, TT)
    build_credits(lang, P, page, head_bg, json.load(open(os.path.join(SRC, "photo_credits.json"), encoding="utf8")) if os.path.exists(os.path.join(SRC, "photo_credits.json")) else {})

    page("index.html", H["title"], H["desc"], f"""<section class="hero" style="background-image:linear-gradient({D},#002a6bf2 0%,#013885cc 45%,#01388500 80%),url({P}assets/img/hero.jpg)"><div class="wrap hw">
<div class="htxt"><p class="kicker">Dream <i>•</i> Plan <i>•</i> Travel</p><h1>{TT['h1']}</h1>
<p>{TT['lead']}</p></div></div>
<div class="wrap"><div class="search" id="search">
<div class="tabs" role="tablist" aria-label="{H['tabs_aria']}">
<button role="tab" id="tab-flight" aria-selected="true" data-tab="flight">{T[0]}</button>
<button role="tab" id="tab-hotel" aria-selected="false" data-tab="hotel">{T[1]}</button>
<button role="tab" id="tab-car" aria-selected="false" data-tab="car">{TT['k_tab']}</button>
<button role="tab" id="tab-act" aria-selected="false" data-tab="act">{T[2]}</button>
<button role="tab" id="tab-cruise" aria-selected="false" data-tab="cruise">{T[3]}</button>
<button role="tab" id="tab-esim" aria-selected="false" data-tab="esim">{T[4]}</button>
</div>
{flight_form}
<form class="sf" id="f-hotel" data-tab="hotel" hidden>
<label class="w2">{H['dest']}<input id="h-dest" name="dest" placeholder="{H['dest_ph']}" required></label>
<label>{H['in']}<input id="h-in" name="in" type="date"></label>
<label>{H['out2']}<input id="h-out" name="out" type="date"></label>
<label>{H['guests']}{sel_n('h-n')}</label>
<button class="btn" type="submit">{H['search']}</button></form>
<form class="sf" id="f-car" data-tab="car" hidden>
<div class="trip" role="radiogroup" aria-label="{TT['k_aria']}"><label><input type="radio" name="move" value="rent" checked> {TT['k_rent']}</label><label><input type="radio" name="move" id="k-ride" value="ride"> {TT['k_ride']}</label></div>
<label class="w2" id="k-cityl">{TT['k_city']}<select id="k-city">{"".join(f'<option value="{k}">{n}</option>' for k, n in names(CARS, lang))}</select></label>
<label class="w2" id="k-countryl" hidden>{TT['k_country']}<select id="k-country">{"".join(f'<option value="{k}">{n}</option>' for k, n in names(TRANSFERS, lang))}</select></label>
<p class="w2 hint khint">{TT['k_hint']}</p>
<button class="btn" type="submit" data-rent="{TT['k_btn1']}" data-ride-label="{TT['k_btn2']}">{TT['k_btn1']}</button></form>
<form class="sf" id="f-act" data-tab="act" hidden>
<label class="w3">{H['where']}<input id="a-dest" name="dest" placeholder="{H['where_ph']}" required></label>
<button class="btn" type="submit">{H['act_btn']}</button></form>
<form class="sf" id="f-cruise" data-tab="cruise" hidden>
<label class="w2">{H['dest']}<select id="c-dest">{"".join(f"<option>{o}</option>" for o in H['cruise_opts'])}</select></label>
<label class="w2">{H['advice']}<span class="hint">{H['advice_txt']} <a href="croisieres.html">{TT['c_h1']}</a></span></label>
<button class="btn" type="submit">{H['cruise_btn']}</button></form>
<form class="sf" id="f-esim" data-tab="esim" hidden>
<label class="w3">{H['country']}<input id="e-dest" placeholder="{H['country_ph']}"></label>
<button class="btn" type="submit">{H['esim_btn']}</button></form>
<p class="pop">{H['popular']} {pop}</p>
</div></div>
<div class="wrap perks">{"".join(f"<span>{p}</span>" for p in H['perks'])}</div>
</section>

{home_where(lang, P, cnav)}

<section class="band sand"><div class="wrap"><div class="hd"><h2>{H['routes_h']}</h2><span class="small">{H['routes_sub']}</span></div>
<div class="routes">{routes}</div></div></section>

{home_budget(lang)}

<section class="band sand" id="hotels"><div class="wrap"><div class="hd"><div><h2>{H['hotels_h']}</h2><span class="small">{H['hotels_sub']}</span></div>{cnav('trk-c')}</div>
<div class="track cities-row" id="trk-c">{city_tiles}</div></div></section>

{home_cruises(lang, P, cnav, '')}

<section class="band sand"><div class="wrap"><h2>{H['steps_h']}</h2>
<ol class="steps">{"".join(f"<li><b>{b}</b><span>{s}</span></li>" for b, s in H['steps'])}</ol></div></section>

<section class="band ptn"><div class="wrap"><div class="hd"><div><h2>{TT['pt_h']}</h2><span class="small">{TT['pt_sub']}</span></div></div>
</div><div class="ptn-mq"><div class="ptn-track"><ul class="ptn-grid">{ptn}</ul><ul class="ptn-grid" aria-hidden="true">{ptn}</ul></div></div></section>

<section class="band sand" id="paiement"><div class="wrap"><div class="hd"><div><h2>{TT['pay_h']}</h2><span class="small">{TT['pay_sub']}</span></div></div>
<ul class="why prep pay">{"".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in TT['pay'])}</ul></div></section>

{home_prep(lang)}

{home_why(lang, ICO)}

<section class="band sand"><div class="wrap"><div class="hd"><h2>{H['guides_h']}</h2><span class="small">{S["blog"]["sub"]}</span></div>
<div class="posts">{cards}</div></div></section>

<section class="band"><div class="wrap faqw"><div><h2>{H['faq_h']}</h2><p>{H['faq_more']}</p></div><div class="faq">{faq}</div></div></section>
""", "index.html", faq_ld)

    # ---------- Guides
    for i, g in enumerate(GUIDES):
        G = S["guides"][g]
        img = ["med", "marrakech", "flight"][i]
        body = G["body"](box)
        page(g, G["title"], G["desc"], f"""<section class="band ahead" style="{head_bg(img)}"><div class="wrap"><p class="meta">{G['kicker']}</p><h1>{S['posts'][i][0]}</h1><p class="meta">{G['sub']}</p></div></section>
<section class="band"><article>
{DISC}
{body}
</article></section>""", "croisieres.html" if i == 0 else "blog.html")

    # ---------- Pages légales
    lt, lh, lb = S["legal"]["confidentialite.html"]
    S["legal"]["confidentialite.html"] = (lt, lh, (re.sub(r"<p>(Le formulaire « Planifier|استمارة «خطّط|The \"Plan my trip\"|El formulario «Planificar)[^\n]*?</p>\n", f"<p>{TT['pv_form']}</p>\n<p>{TT['pv_stats']}</p>\n", lb, count=1) if API else lb) + f"<p>{TT['privacy']}</p><p>{TT['pv_rates']}</p><p>{TT['nl_priv']}</p>" + (f"<p>{TT['ai_priv']}</p>" if AI_ON else ""))
    # Politique de confidentialité complète et politique de cookies (privacy_pages.py) : remplacent les anciens morceaux
    S["legal"]["confidentialite.html"] = privacy_page(lang, api=bool(API), ai=AI_ON)
    S["legal"]["cookies.html"] = cookies_page(lang)
    for f, (t, h1, body) in S["legal"].items():
        soc = f'<h2>{TT["soc_h"]}</h2>{social("soc big", True)}' if f in ("a-propos.html", "contact.html") else ""
        page(f, t + " | Voyaveo", t, f'<section class="band"><article><h1>{h1}</h1>{body}{soc}</article></section>', f)

    # ---------- Blog : guides intégrés + articles écrits dans le CMS (content/blog/<langue>/*.md)
    B = S["blog"]
    posts = [p for p in load_posts(lang) if is_live(p)]
    POSTS_ALL[lang] = load_posts(lang)
    def img_src(v):
        v = (v or "").strip()
        if not v: return f"{P}assets/img/hero.jpg"
        if v.startswith("/assets/"): return P + v[1:]
        return v
    def bcard(href, img, cat, title, desc, meta=""):
        return (f'<a class="post bpost" href="{href}" data-cat="{cat}"><img class="art" src="{img}" alt="" loading="lazy">'
                f'<div class="t"><span class="bcat">{B["cats"].get(cat, B["cats"]["tips"])}</span><h3>{title}</h3><p>{desc}</p>'
                f'{f"<span class=small>{meta}</span>" if meta else ""}</div></a>')
    items = [bcard(f'blog-{p["slug"]}.html', img_src(p.get("image")), p.get("category", "tips"), p.get("title", ""), p.get("description", ""),
                   f'{nice_date(p.get("date"), lang)} · {p["minutes"]} {B["min"]}') for p in posts]
    items += [bcard(g, f"{P}assets/img/{PIMG[i]}.jpg", GUIDE_CAT[i], S["posts"][i][0], S["posts"][i][1], B["guide"]) for i, g in enumerate(GUIDES)]
    chips = f'<button type="button" class="chip" aria-pressed="true" data-filter="">{B["all"]}</button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-filter="{k}">{v}</button>' for k, v in B["cats"].items())
    page("blog.html", B["title"], B["desc"], f"""<section class="band ahead" style="{head_bg('grece')}"><div class="wrap"><p class="meta">Voyaveo</p><h1>{B['h1']}</h1><p class="meta">{B['sub']}</p></div></section>
<section class="band"><div class="wrap"><div class="chips" role="group" aria-label="{B['filter']}">{chips}</div>
<div class="posts blist">{"".join(items)}</div>
<p class="bempty" hidden>{B['empty']}</p></div></section>""", "blog.html")
    for p in posts:
        cta = ""
        if p.get("cta_partner"):
            cta = f'<a class="btn" data-aff="{p["cta_partner"]}" href="#">{p.get("cta_label") or B["cta"]}</a>'
        for k in ("route", "city", "act", "car", "ride"):         # bouton vers un vol, une ville ou une activité précise
            if p.get("cta_" + k):
                cta = f'<a class="btn" data-{k}="{html.escape(str(p["cta_" + k]))}" href="#">{p.get("cta_label") or B["cta"]}</a>'
        if cta: cta = f'<div class="box gbox"><h3>{TT["g_h"]}</h3><p>{TT["g_p"]}</p>{cta}</div>'   # positionnement : guide personnel
        fname = f'blog-{p["slug"]}.html'
        big = (p.get("image") or "/assets/img/hero.jpg").strip()
        if big.endswith(".svg"): big = "/assets/img/flight.jpg"      # Google et WhatsApp n'affichent pas le SVG
        big = DOMAIN + big if big.startswith("/") else big
        only = [c for c in LANGS if any(q["slug"] == p["slug"] and is_live(q) for q in load_posts(c))]
        org = {"@type": "Organization", "name": "Voyaveo", "url": url("fr", ""), "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/logo.png"}, "sameAs": [u for _, u, _ in SOCIAL]}
        ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": p.get("title", ""), "description": p.get("description", ""), "image": [big],
               "datePublished": str(p.get("date", ""))[:10], "dateModified": str(p.get("updated") or p.get("date", ""))[:10], "inLanguage": lang,
               "mainEntityOfPage": url(lang, fname), "author": org, "publisher": org},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Voyaveo", "item": url(lang, "index.html")},
                  {"@type": "ListItem", "position": 2, "name": B["title"], "item": url(lang, "blog.html")},
                  {"@type": "ListItem", "position": 3, "name": p.get("title", "")}]}]
        head = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
        others = sorted((o for o in posts if o is not p), key=lambda o: o.get("category") != p.get("category"))[:3]
        more = "".join(bcard(f'blog-{o["slug"]}.html', img_src(o.get("image")), o.get("category", "tips"), o.get("title", ""), o.get("description", "")) for o in others)
        more = f'<section class="band"><div class="wrap"><h2>{dict(fr="À lire aussi", ar="اقرأ أيضاً", en="Read next", es="Lea también")[lang]}</h2><div class="posts blist">{more}</div></div></section>' if more else ""
        page(fname, f'{p.get("seo_title") or p.get("title", "")} | Voyaveo', p.get("description", ""),
             f"""<section class="band ahead" style="background-image:linear-gradient({D},#002a6bee,#01388599),url({img_src(p.get('image'))})"><div class="wrap"><nav class="crumbs" aria-label="breadcrumb"><a href="index.html">{TT["crumb_home"]}</a><span aria-hidden="true">/</span><a href="blog.html">{dict(fr="Blog", ar="المدونة", en="Blog", es="Blog")[lang]}</a><span aria-hidden="true">/</span><span aria-current="page">{B["cats"].get(p.get("category", "tips"), "")}</span></nav><h1>{p.get('title', '')}</h1><p class="meta"><time datetime="{str(p.get('date', ''))[:10]}">{nice_date(p.get('date'), lang)}</time> · {p['minutes']} {B['min']} · {TT['g_by']}</p></div></section>
<section class="band"><article>
{DISC}
{unlink(p['html'], posts)}
{cta}
<p><a href="blog.html">← {B['back']}</a></p>
</article></section>{more}""", "blog.html", head=head, only=only, img=big, og="article")

    # ---------- Planifier mon voyage : prépare un e-mail vers l'adresse de contact (rien n'est enregistré par le site)
    F = dict(S["plan"])
    if API: F.update(title=TT["pl_title"], desc=TT["pl_desc"], kicker=TT["pl_kicker"], sub=TT["pl_sub"], send=TT["pl_send"], ok=TT["pl_ok"], how=TT["pl_how"])
    consent = f'<label class="ck pconsent"><input type="checkbox" name="consentement" value="oui"> <span>{F["consent"]}</span></label>' if API else ""
    dest_names = html.escape(json.dumps({d["slug"]: d["name"][lang] for d in DEST}, ensure_ascii=False), quote=True)
    svc = "".join(f'<label class="ck"><input type="checkbox" name="services" value="{k}"> <span>{v}</span></label>' for k, v in F["services"])
    if PLAN_ON: page("planifier.html", F["title"], F["desc"], f"""<section class="band ahead" style="{head_bg('hero')}"><div class="wrap"><p class="meta">{F['kicker']}</p><h1>{F['h1']}</h1><p class="meta">{F['sub']}</p></div></section>
<section class="band"><div class="wrap planw">
<form class="plan" id="plan" novalidate data-need="{html.escape(TT['pl_need_ok'], quote=True)}" data-err="{html.escape(F['err'], quote=True)}" data-dests="{dest_names}" data-mail="voyagymaroc@gmail.com" data-subject="{html.escape(F['subject'], quote=True)}">
<div class="pg">
<label>{F['name']}<input name="nom" required autocomplete="name"></label>
<label>{F['phone']}<input name="telephone" type="tel" required autocomplete="tel" dir="ltr" placeholder="+212 6…"></label>
<label>{F['email']}<input name="email" type="email" autocomplete="email" dir="ltr"></label>
<label>{F['dest']}<input name="destination" required placeholder="{F['dest_ph']}"></label>
<label>{F['when']}<input name="date_depart" type="date"></label>
<label>{F['nights']}<input name="nuits" type="number" min="1" max="60" value="7"></label>
<label>{F['pax']}<input name="voyageurs" type="number" min="1" max="20" value="2"></label>
<label>{F['budget']}<input name="budget" type="number" min="0" step="500" placeholder="{F['budget_ph']}"></label>
</div>
<fieldset><legend>{F['need']}</legend><div class="cks">{svc}</div></fieldset>
<label>{F['msg']}<textarea name="message" rows="4" placeholder="{F['msg_ph']}"></textarea></label>
{consent}
<input type="text" name="site" tabindex="-1" autocomplete="off" class="nl-hp" aria-hidden="true">
<button class="btn" type="submit">{F['send']}</button>
<p class="pmsg ok" id="plan-ok" role="status" hidden>{F['ok']}</p>
<p class="pmsg err" id="plan-err" role="alert" hidden></p>
</form>
<aside class="box"><h3>{F['how_h']}</h3><ol>{"".join(f"<li>{x}</li>" for x in F['how'])}</ol><p class="small">{F['legal']}</p></aside>
</div></section>""", "planifier.html")

    # ---------- Page introuvable (Cloudflare la sert avec le code 404)
    N = dict(fr=("Page introuvable", "Cette page a changé d'adresse ou n'existe plus. Votre voyage continue ici :", "Page introuvable", "Accueil"),
             ar=("الصفحة غير موجودة", "تغيّر عنوان هذه الصفحة أو لم تعد موجودة. تابع رحلتك من هنا:", "الصفحة غير موجودة", "الرئيسية"),
             en=("Page not found", "This page has moved or no longer exists. Your trip continues here:", "Page not found", "Home"),
             es=("Página no encontrada", "Esta página ha cambiado de dirección o ya no existe. Su viaje sigue aquí:", "Página no encontrada", "Inicio"))[lang]
    links = "".join(f'<a class="chip" href="{h}">{x}</a>' for h, x in [("index.html", N[3])] + [(h, U["nav"][k]) for h, k, i in NAV if h != "index.html"])
    page("404.html", N[0] + " | Voyaveo", N[1], f"""<section class="band ahead" style="{head_bg('maldives')}"><div class="wrap"><p class="meta">404</p><h1>{N[2]}</h1><p class="meta">{N[1]}</p></div></section>
<section class="band"><div class="wrap"><div class="chips">{links}</div></div></section>""")
    build_tools(lang, P, page, head_bg, DISC, url)
    build_lines(lang, P, page, head_bg, url, TT["crumb_home"])
    build_itins(lang, P, page, head_bg, url, TT["crumb_home"])

for c in LANGS:
    build(c)

# Liste des articles pour le tableau de bord
arts = [{"slug": g, "type": "guide", "title": {c: LC[c]["posts"][i][0] for c in LANGS}, "category": GUIDE_CAT[i],
         "langs": LANGS, "url": g} for i, g in enumerate(GUIDES)]
keys = sorted({p["slug"] for c in LANGS for p in POSTS_ALL[c]})
for k in keys:
    v = {c: next((p for p in POSTS_ALL[c] if p["slug"] == k), None) for c in LANGS}
    first = next(p for p in v.values() if p)
    arts.append({"slug": k, "type": "cms", "title": {c: p.get("title", "") for c, p in v.items() if p}, "category": first.get("category", "tips"),
                 "date": str(first.get("date", "")), "source": first.get("source", "file"), "draft": bool(first.get("draft")), "scheduled": not first.get("draft") and not is_live(first), "langs": [c for c, p in v.items() if p and not p.get("draft")],
                 "url": f"blog-{k}.html"})
json.dump(sorted(f for f in os.listdir(SRC + "/img") if f.endswith(".jpg")), open(OUT + "/admin/images.json", "w"))
json.dump({"generated": date.today().isoformat(), "api": bool(API), "articles": arts}, open(OUT + "/admin/articles.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

open(OUT + "/robots.txt", "w", newline="\n").write(f"User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: {DOMAIN}/sitemap.xml\n")
sm = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n']
for f in PAGES:
    alt = "".join(f'    <xhtml:link rel="alternate" hreflang="{c}" href="{url(c, f)}"/>\n' for c in LANGS) + f'    <xhtml:link rel="alternate" hreflang="x-default" href="{url("fr", f)}"/>\n'
    for c in LANGS:
        sm.append(f"  <url><loc>{url(c, f)}</loc>\n{alt}  </url>\n")
for c in LANGS:
    for p in POSTS_ALL[c]:
        if is_live(p):
            sm.append(f"  <url><loc>{url(c, 'blog-' + p['slug'] + '.html')}</loc><lastmod>{str(p.get('updated') or p.get('date'))[:10]}</lastmod></url>\n")
sm.append("</urlset>\n")
open(OUT + "/sitemap.xml", "w").write("".join(sm))
os.makedirs(OUT + "/assets/maps", exist_ok=True)
for k, v in LAND.items(): open(f"{OUT}/assets/maps/{k}.svg", "w", encoding="utf-8").write(v)
live = {f"blog-{p['slug']}.html" for c in LANGS for p in POSTS_ALL[c] if is_live(p)}
for c in LANGS:                                       # retire les articles dépubliés ou pas encore parus
    d = OUT if c == "fr" else os.path.join(OUT, c)
    for f in os.listdir(d):
        if f.startswith("blog-") and f.endswith(".html") and f not in live: os.remove(os.path.join(d, f))
print("ok", len(PAGES) * len(LANGS), "+", len(live), "articles, date", TODAY)
