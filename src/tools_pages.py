"""Pages outils : où partir, fiches destination, visa, budget, croisières."""
import json, math, unicodedata
from html import escape
from travel_data import DEST, CRUISES, VISAS, COUNTRY, MONTHS, VISA_DATE, VISA_SOURCES, MONEY_SOURCES, visa_code, CRUISE_MAP, MAP_COUNTRY, LG
from content_tools import T
from vh_pages import dest_search, has_img
from seamap import seamap
from lines_pages import BY_NAME, X as LX

CMN = (33.57, -7.59)
STATUS = ["free", "online", "visa", "ma"]
from transport import CARS, TRANSFERS, BY_DEST, names
TOOL_PAGES = ["avant-de-partir.html", "transport.html", "visa.html", "budget.html", "croisieres.html"] + [f"voyage-{d['slug']}.html" for d in DEST]


def mixed(ds):
    """Alterne les fiches avec photo et celles avec carte de route."""
    a, b = [d for d in ds if d["img"]], [d for d in ds if not d["img"]]
    return [x for i in range(max(len(a), len(b))) for x in (a[i:i + 1] + b[i:i + 1])]


def km(a, b):
    la, lo, lb, lp = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((lb - la) / 2) ** 2 + math.cos(la) * math.cos(lb) * math.sin((lp - lo) / 2) ** 2
    return int(round(12742 * math.asin(math.sqrt(h)) / 10.0) * 10)


def num(n, lang):
    s = f"{n:,}"
    return s if lang in ("ar", "en") else s.replace(",", "&#8239;")


def sort_key(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))


def fdate(lang):
    y, m, d = VISA_DATE.split("-")
    mo = MONTHS[lang][int(m) - 1]
    return f"{int(d)} de {mo} de {y}" if lang == "es" else f"{int(d)} {mo} {y}"


def flight_map(d, lang, P):
    """Carte Casablanca → destination, en ligne courbe."""
    a, b = CMN, (d["lat"], d["lon"])
    mid = ((a[0] + b[0]) / 2 + abs(a[1] - b[1]) * .09 + abs(a[0] - b[0]) * .02, (a[1] + b[1]) / 2 + (abs(a[0] - b[0]) * .14 if abs(a[1] - b[1]) < 25 else 0))
    home = dict(fr="Casablanca", ar="الدار البيضاء", en="Casablanca", es="Casablanca")[lang]
    return seamap([(*a, home, ""), (*b, dest_label(d, lang), "")], [[mid]], "vol-" + d["slug"], P, rtl=lang == "ar")


def cruise_map(c, lang, P):
    t = T[lang]
    stops, legs = CRUISE_MAP[c["key"]]
    days = " – ".join(str(int(x) + 1) for x in c["nights"].split(" – "))
    sv = seamap([(la, lo, nm[LG.index(lang)], MAP_COUNTRY[cc][LG.index(lang)]) for la, lo, cc, nm in stops], legs, "croisiere-" + c["key"], P, rtl=lang == "ar", badges=True,
                title=t["c_map"] + " : " + ", ".join(s[3][LG.index(lang)] for s in stops))
    return (f'<div class="dv cmap">{sv}<span class="bdg bd"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16v14H4zM4 10h16M8 3v4M16 3v4"/></svg>{t["c_days"].format(days)}</span>'
            f'<span class="bdg bi"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="5" r="2.5"/><path d="M8.5 19H16a3.5 3.5 0 0 0 0-7H8a3.5 3.5 0 0 1 0-7h7.5"/></svg>{t["c_map"]}</span></div>')


def month_strip(months, lang, t):
    names = ", ".join(MONTHS[lang][m - 1] for m in months)
    cells = "".join(f'<i{" class=on" if m in months else ""}></i>' for m in range(1, 13))
    return f'<span class="ms" role="img" aria-label="{t["best"]} : {names}">{cells}</span>'


def month_text(months, lang):
    """Regroupe les mois qui se suivent : « avril – juin, septembre »."""
    ms, runs = set(months), []
    for m in months:
        if (m - 2) % 12 + 1 in ms:
            continue
        e = m
        while e % 12 + 1 in ms:
            e = e % 12 + 1
        runs.append((m, e))
    N = MONTHS[lang]
    sep = "، " if lang == "ar" else ", "
    return sep.join(N[a - 1] if a == b else f"{N[a - 1]} – {N[b - 1]}" for a, b in runs)


def badge(st, t, days=None):
    extra = f' · {t["days"].format(n=days)}' if days else ""
    return f'<span class="vb {st}">{t["st_" + st]}{extra}</span>'


def dest_days(d):
    return None if d["cc"] == "MA" else VISAS[visa_code(d["cc"])][1]


def dest_label(d, lang):
    n = d["name"][lang]
    return d["q"] if lang != "ar" and len(n) > 18 else n


def dest_card(d, lang, P):
    t = T[lang]
    im = d["img"] or (d["slug"] if has_img(d["slug"]) else None)
    pic = (f'<img src="{P}assets/img/{im}.jpg" alt="{d["name"][lang]}" loading="lazy">' if im
           else flight_map(d, lang, P))
    return (f'<a class="dc" href="voyage-{d["slug"]}.html" data-visa="{d["visa"]}" data-months="{" ".join(map(str, d["months"]))}" data-tags="{" ".join(d["tags"])}">'
            f'<div class="dv">{pic}</div><div class="t">{badge(d["visa"], t, dest_days(d) if d["visa"] == "free" else None)}<h3>{d["name"][lang]}</h3>'
            f'<span class="small">{COUNTRY[d["cc"]][lang]}</span>{month_strip(d["months"], lang, t)}<span class="mt">{month_text(d["months"], lang)}</span></div></a>')


def status_chips(t, sts=STATUS):
    return (f'<div class="chips" role="group" aria-label="{t["formality"]}"><button type="button" class="chip" aria-pressed="true" data-fv="">{t["all"]}</button>'
            + "".join(f'<button type="button" class="chip" aria-pressed="false" data-fv="{s}">{t["st_" + s]}</button>' for s in sts) + "</div>")


def month_select(t, lang):
    return (f'<label>{t["month"]}<select data-fm><option value="">{t["anymonth"]}</option>'
            + "".join(f'<option value="{i + 1}">{m}</option>' for i, m in enumerate(MONTHS[lang])) + "</select></label>")


def count_attrs(t):
    return f'data-n="{t["count"]}" data-n1="{t["count1"]}"'


CRUISE_PHOTO = {"bresil": "rio", "asie": "singapour", "caraibes": "caraibes"}


def cruise_photo(c, lang, P):
    """Photo de la région (ou paquebot générique) avec la durée en badge."""
    t = T[lang]
    days = " – ".join(str(int(x) + 1) for x in c["nights"].split(" – "))
    return (f'<div class="dv cph"><img src="{P}assets/img/{c["img"] or next((n for n in (CRUISE_PHOTO.get(c["key"]),) if has_img(n)), "hero")}.jpg" alt="{c["name"][lang]}" loading="lazy">'
            f'<span class="bdg bd"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16v14H4zM4 10h16M8 3v4M16 3v4"/></svg>{t["c_days"].format(days)}</span></div>')


def cruise_card(c, lang, P):
    t = T[lang]
    return (f'<article class="cc" id="cr-{c["key"]}" data-visa="{c["visa"]}" data-months="{" ".join(map(str, c["months"]))}" data-tags="">{cruise_photo(c, lang, P)}<div class="t">'
            f'{badge(c["visa"], t)}<h3>{c["name"][lang]}</h3><dl><dt>{t["c_ports"]}</dt><dd>{c["ports"][lang]}</dd><dt>{t["c_nights"]}</dt><dd dir="ltr">{c["nights"]}</dd>'
            f'<dt>{t["c_season"]}</dt><dd>{month_text(c["months"], lang)}</dd></dl><p>{c["note"][lang]}</p>'
            f'<details class="cmapd"><summary>{t["c_map"]}</summary>{cruise_map(c, lang, P)}</details>'
            f'<a class="btn" data-aff="expedia_croisieres" href="#">{t["c_btn"]}</a></div></article>')


def cruise_links(lang, P):
    """Bloc de liens croisières : régions, vols vers les ports de départ, préparation."""
    t = T[lang]
    ico = {"ship": '<path d="M4 15l2 5h12l2-5H4zM6 15V9h12v6M10 9V5h4v4"/>', "plane": '<path d="M21 15.5v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V8.5l-8 5v2l8-2.5V18l-2 1.5V21l3.5-1 3.5 1v-1.5L13 18v-5z"/>',
           "list": '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>'}
    def col(i, h, items):
        return (f'<div class="cx"><h3><span><svg viewBox="0 0 24 24" aria-hidden="true">{ico[i]}</svg></span>{h}</h3><ul>'
                + "".join(f"<li>{a}</li>" for a in items) + "</ul></div>")
    reg = [f'<a href="#cr-{c["key"]}">{c["name"][lang]}</a>' for c in CRUISES]
    fly = [f'<a data-route="CMN-{i}" href="#">{t["cx_from"]} {"←" if lang == "ar" else "→"} {n}</a>' for i, n in t["cx_ports"]]
    prep = [f'<a href="{h}">{x}</a>' for h, x in t["cx_links"]]
    return (f'<section class="band sand"><div class="wrap"><div class="hd"><div><h2>{t["cx_h"]}</h2><span class="small">{t["cx_sub"]}</span></div></div>'
            f'<div class="cxs">{col("ship", t["cx_reg"], reg)}{col("plane", t["cx_fly"], fly)}{col("list", t["cx_prep"], prep)}</div></div></section>')


def sources(lst, t):
    return f'<p class="small src">{t["sources"]} : ' + " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in lst) + "</p>"


# ---------- sections de la page d'accueil
def home_where(lang, P, cnav):
    t = T[lang]
    return f"""<section class="band" id="ou-partir"><div class="wrap" data-filterset><div class="hd"><div><h2>{t['home_where']}</h2><a class="small" href="destinations.html">{t['home_where_all']}</a></div>{cnav('trk-d')}</div>
{status_chips(t)}
<div class="track dest-row" id="trk-d">{"".join(dest_card(d, lang, P) for d in mixed(DEST))}</div></div></section>"""


def home_budget(lang):
    t = T[lang]
    bars = "".join(f'<li style="--w:{w}%"><span>{n}</span></li>' for n, w in zip(t["b_s"], (100, 82, 46, 22, 38, 18, 24)))
    return f"""<section class="band budh"><div class="wrap soon"><div><h2>{t['bud_h']}</h2><p>{t['bud_p']}</p><a class="btn" href="budget.html">{t['bud_btn']}</a></div>
<ul class="bars" aria-hidden="true">{bars}</ul></div></section>"""


def home_cruises(lang, P, cnav, guide):
    t = T[lang]
    cs = [c for c in CRUISES if c["visa"] != "visa"]
    return f"""<section class="band" id="croisieres"><div class="wrap"><div class="hd"><div><h2>{t['cr_h']}</h2><a class="small" href="croisieres.html">{t['cr_all']}</a></div></div>
<div class="ccs">{"".join(cruise_card(c, lang, P) for c in cs)}</div><p class="small">{t['c_note']}</p></div></section>"""


def home_why(lang, ico):
    t = T[lang]
    return f"""<section class="band"><div class="wrap"><h2>{t['why_h']}</h2>
<ul class="why">{"".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{ico[i]}</svg><b>{a}</b><span>{b}</span></li>' for i, a, b in t['why'])}</ul></div></section>"""


def prep_cards(lang):
    t = T[lang]
    c = lambda k, h, p, b, need="": f'<li{need}><b>{h}</b><span>{p}</span><a class="btn" data-aff="{k}" href="#">{b}</a></li>'
    return ('<ul class="why prep">' + c("ekta", t["p_i_h"], t["p_i_p"], t["p_i_b"]) + c("airalo", t["p_e_h"], t["p_e_p"], t["p_e_b"])
            + f'<li><b>{t["k_h1"]}</b><span>{t["p_k_p"]}</span><a class="btn" href="transport.html">{t["k_nav"]}</a></li>'
            + c("nordvpn", t["p_v_h"], t["p_v_p"], t["p_v_b"], ' data-needs="nordvpn" hidden') + "</ul>")


def home_prep(lang):
    t = T[lang]
    return f"""<section class="band"><div class="wrap"><div class="hd"><div><h2>{t['p_h1']}</h2><span class="small">{t['p_sub']}</span></div></div>{prep_cards(lang)}</div></section>"""


# ---------- Croisières : sommaire, sans Schengen, ports, compagnies, FAQ
# Ports d'embarquement : (iata, pays, statut visa pour embarquer, régions, nom fr/ar/en/es)
PORTS = [
 ("BCN", "ES", "visa", ["medouest"], ("Barcelone", "برشلونة", "Barcelona", "Barcelona")),
 ("MRS", "FR", "visa", ["medouest"], ("Marseille", "مرسيليا", "Marseille", "Marsella")),
 ("GOA", "IT", "visa", ["medouest"], ("Gênes", "جنوة", "Genoa", "Génova")),
 ("ROM", "IT", "visa", ["medouest"], ("Civitavecchia (Rome)", "تشيفيتافيكيا (روما)", "Civitavecchia (Rome)", "Civitavecchia (Roma)")),
 ("ATH", "GR", "visa", ["grece"], ("Le Pirée (Athènes)", "بيرايوس (أثينا)", "Piraeus (Athens)", "El Pireo (Atenas)")),
 ("LPA", "ES", "visa", ["canaries"], ("Las Palmas", "لاس بالماس", "Las Palmas", "Las Palmas")),
 ("CPH", "DK", "visa", ["fjords"], ("Copenhague", "كوبنهاغن", "Copenhagen", "Copenhague")),
 ("DXB", "AE", "online", ["golfe"], ("Dubaï", "دبي", "Dubai", "Dubái")),
 ("DOH", "QA", "online", ["golfe"], ("Doha", "الدوحة", "Doha", "Doha")),
 ("SIN", "SG", "online", ["asie"], ("Singapour", "سنغافورة", "Singapore", "Singapur")),
 ("GRU", "BR", "free", ["bresil"], ("Santos (São Paulo)", "سانتوس (ساو باولو)", "Santos (São Paulo)", "Santos (São Paulo)")),
 ("RIO", "BR", "free", ["bresil"], ("Rio de Janeiro", "ريو دي جانيرو", "Rio de Janeiro", "Río de Janeiro")),
 ("MIA", "US", "visa", ["caraibes"], ("Miami", "ميامي", "Miami", "Miami")),
 ("LRM", "DO", "free", ["caraibes"], ("La Romana", "لا رومانا", "La Romana", "La Romana")),
]
# Compagnies : (nom, régions, style fr/ar/en/es)
LINES = [
 ("MSC Croisières", ["medouest", "golfe", "bresil", "caraibes"],
  ("Compagnie européenne très présente en Méditerranée, dans le Golfe et au Brésil. Grands navires pensés pour les familles.",
   "شركة أوروبية حاضرة بقوة في المتوسط والخليج والبرازيل. سفن كبيرة مناسبة للعائلات.",
   "A European line with a strong presence in the Mediterranean, the Gulf and Brazil. Large ships designed for families.",
   "Naviera europea muy presente en el Mediterráneo, el Golfo y Brasil. Grandes barcos pensados para familias.")),
 ("Costa Croisières", ["medouest", "canaries"],
  ("Compagnie italienne à l'ambiance méditerranéenne et familiale, avec des départs fréquents d'Espagne, de France et d'Italie.",
   "شركة إيطالية بأجواء متوسطية وعائلية، مع رحلات متكررة من إسبانيا وفرنسا وإيطاليا.",
   "An Italian line with a Mediterranean, family feel and frequent departures from Spain, France and Italy.",
   "Naviera italiana de ambiente mediterráneo y familiar, con salidas frecuentes desde España, Francia e Italia.")),
 ("Royal Caribbean", ["caraibes", "medouest", "asie"],
  ("Très grands navires avec beaucoup d'activités à bord. La référence aux Caraïbes.",
   "سفن ضخمة بأنشطة كثيرة على متنها. المرجع في منطقة الكاريبي.",
   "Very large ships with plenty of on-board activities. The benchmark in the Caribbean.",
   "Barcos muy grandes con muchas actividades a bordo. La referencia en el Caribe.")),
 ("Norwegian Cruise Line", ["caraibes", "grece", "fjords"],
  ("Formule libre : pas d'horaire fixe pour le dîner et une tenue décontractée.",
   "صيغة حرة: لا موعد ثابت للعشاء ولباس غير رسمي.",
   "Freestyle cruising: no fixed dinner time and a relaxed dress code.",
   "Fórmula libre: sin horario fijo para cenar y vestimenta informal.")),
 ("Celebrity Cruises", ["caraibes", "grece"],
  ("Gamme premium : ambiance plus calme, cuisine soignée, idéale pour les couples.",
   "فئة راقية: أجواء أهدأ ومطبخ متقن، مثالية للأزواج.",
   "Premium range: a calmer atmosphere and refined food, ideal for couples.",
   "Gama premium: ambiente más tranquilo y cocina cuidada, ideal para parejas.")),
]


def pbadge(cc, st, t):
    lab = t["c_v_sch"] if cc in ("ES", "FR", "IT", "GR", "DK") else t["c_v_us"] if cc == "US" else None
    return f'<span class="vb {st}">{lab}</span>' if lab else badge(st, t)


def cruise_prep(t):
    ico = {"croisiere-depuis-le-maroc.html": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
           "visa.html": '<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 16h6"/>',
           "budget.html": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M14 11h2M8 15h2M14 15h2"/>',
           "avant-de-partir.html": '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
           "esim-voyage.html": '<path d="M5 9a10 10 0 0 1 14 0M8 12.5a5.5 5.5 0 0 1 8 0"/><circle cx="12" cy="16.5" r="1.2"/>',
           "destinations.html": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'}
    cards = "".join(f'<a class="cpc" href="{h}"><span><svg viewBox="0 0 24 24" aria-hidden="true">{ico.get(h, "")}</svg></span><b>{x}</b><i aria-hidden="true">{"←" if t is T["ar"] else "→"}</i></a>' for h, x in t["cx_links"])
    return f'<section class="band sand" id="preparer"><div class="wrap"><h2>{t["cx_prep"]}</h2><p class="lead">{t["c_prep_p"]}</p><div class="cpcs">{cards}</div></div></section>'


def cruise_search(lang, t):
    ico = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg>'
    srch = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>'
    sel = lambda name, lab, allt, opts: (f'<label class="cs-f"><span>{lab}</span><select name="{name}"><option value="">{allt}</option>{opts}</select></label>')
    regs = "".join(f'<option value="{c["key"]}">{c["name"][lang]}</option>' for c in CRUISES)
    months = "".join(f'<option value="{i + 1}">{m}</option>' for i, m in enumerate(MONTHS[lang]))
    lines = "".join(f'<option value="{nm}" data-keys="{" ".join(k)}">{nm}</option>' for nm, k, _ in LINES)
    return (f'<div class="csw"><div class="wrap"><form class="cs" id="csearch" role="search" aria-label="{t["cs_h"]}"><h2 class="cs-h"><span>{ico}</span>{t["cs_h"]}</h2>'
            f'<div class="cs-row">{sel("r", t["cs_dest"], t["cs_dest_all"], regs)}{sel("m", t["cs_month"], t["cs_month_all"], months)}{sel("c", t["cs_line"], t["cs_line_all"], lines)}'
            f'<button class="btn cs-b" type="submit">{srch}{t["cs_btn"]}</button></div></form></div></div>')


def cruise_toc(t):
    items = zip(("regions", "sans-schengen", "ports", "compagnies", "preparer", "faq"), t["c_nav"])
    return ('<div class="csub"><nav class="ctoc wrap" id="ctoc" aria-label="' + t["c_toc"] + '">'
            + "".join(f'<a href="#{a}">{b}</a>' for a, b in items) + "</nav></div>")


def cruise_stats(t):
    ns = sum(c["visa"] != "visa" for c in CRUISES)
    items = [(len(CRUISES), t["c_st_reg"]), (ns, t["c_st_ns"]), (len(PORTS), t["c_st_pt"]), (len(LINES), t["c_st_co"])]
    return '<div class="wstats"><div class="wrap">' + "".join(f"<span><b>{a}</b>{b}</span>" for a, b in items) + "</div></div>"


def cruise_faq(lang, t):
    ns = ", ".join(c["name"][lang] for c in CRUISES if c["visa"] != "visa") if lang != "ar" else "، ".join(c["name"][lang] for c in CRUISES if c["visa"] != "visa")
    return [(t["c_q1"], t["c_a1"]), (t["c_q2"], t["c_a2"].format(l=ns)), (t["c_q3"], t["c_a3"]), (t["c_q4"], t["c_a4"]), (t["c_q5"], t["c_a5"])]


def cruise_more(lang, t, P):
    cname = {c["key"]: c["name"][lang] for c in CRUISES}
    reg = lambda keys: "".join(f'<a href="#cr-{k}">{cname[k]}</a>' for k in keys)
    arrow = "←" if lang == "ar" else "→"
    ns = "".join(f'<a class="nsc" href="#cr-{c["key"]}">{badge(c["visa"], t)}<b>{c["name"][lang]}</b><span>{c["note"][lang]}</span></a>' for c in CRUISES if c["visa"] != "visa")
    ICO_PIN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
    ICO_PLANE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 15.5v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V8.5l-8 5v2l8-2.5V18l-2 1.5V21l3.5-1 3.5 1v-1.5L13 18v-5z"/></svg>'
    SCH = ("ES", "FR", "IT", "GR", "DK")
    groups = [("free", "free", t["st_free"], t["c_g_free"], lambda cc, st: st == "free"),
              ("online", "online", t["st_online"], t["c_g_online"], lambda cc, st: st == "online"),
              ("sch", "visa", t["c_v_sch"], t["c_g_sch"], lambda cc, st: cc in SCH),
              ("us", "visa", t["c_v_us"], t["c_g_us"], lambda cc, st: cc == "US")]
    def pcard(i, cc, keys, n):
        nm = n[LG.index(lang)]
        return (f'<div class="pt"><div class="pt-h"><span class="pt-i">{ICO_PIN}</span><div><h3>{nm}</h3><span>{(COUNTRY.get(cc) or {}).get(lang, "")}</span></div></div>'
                f'<div class="pt-r">{reg(keys)}</div>'
                f'<a class="pt-f" data-route="CMN-{i}" href="#">{ICO_PLANE}<span>{t["c_pt_fly"]}</span><b aria-hidden="true">{arrow}</b></a></div>')
    ports = ""
    for gk, st, lab, desc, f in groups:
        ps = [p for p in PORTS if f(p[1], p[2])]
        if ps:
            ports += (f'<div class="pg pg-{gk}"><div class="pg-h"><span class="vb {st}">{lab}</span><p>{desc}</p><span class="pg-n">{t["c_n_ports"].format(n=len(ps))}</span></div>'
                      f'<div class="pts">{"".join(pcard(i, cc, keys, n) for i, cc, st_, keys, n in ps)}</div></div>')
    lines = "".join(
        f'<div class="ln"><div class="ln-h"><span class="ln-m" aria-hidden="true">{nm[0]}</span><h3>{nm}</h3></div><p>{d[LG.index(lang)]}</p>'
        f'<div class="pt-r">{reg(keys)}</div>'
        + (f'<a class="ln-s" href="{BY_NAME[nm]["slug"]}">{LX["see"][LG.index(lang)]} {arrow}</a>' if nm in BY_NAME else "")
        + f'<a class="pt-f" data-aff="expedia_croisieres" href="#"><span>{t["c_co_btn"]}</span><b aria-hidden="true">{arrow}</b></a></div>'
        for nm, keys, d in LINES)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in cruise_faq(lang, t))
    return (f'<section class="band sand" id="sans-schengen"><div class="wrap"><h2>{t["c_ns_h"]}</h2><p class="lead">{t["c_ns_p"]}</p><div class="nscs">{ns}</div></div></section>'
            f'<section class="band" id="ports"><div class="wrap"><h2>{t["c_pt_h"]}</h2><p class="lead">{t["c_pt_p"]}</p>{ports}</div></section>'
            f'<section class="band sand" id="compagnies"><div class="wrap"><h2>{t["c_co_h"]}</h2><p class="lead">{t["c_co_p"]}</p><div class="lns">{lines}</div><p class="lmore"><a href="compagnies-croisiere.html">{LX["compare"][LG.index(lang)]} {arrow}</a> · <a href="itineraires-croisiere.html">{LX["itins_all"][LG.index(lang)]} {arrow}</a></p><p class="small">{t["c_co_note"]}</p></div></section>'
            + cruise_prep(t) +
            f'<section class="band" id="faq"><div class="wrap faqw"><div><h2>{t["w_faq_h"]}</h2><p>{t["w_cta_p"]}</p><a class="btn" href="budget.html">{t["bud_btn"]}</a></div><div class="faq">{faq}</div></div></section>')


def cruise_ld(lang, t, url):
    if not url:
        return ""
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": url(lang, "index.html")},
              {"@type": "ListItem", "position": 2, "name": t["c_crumb"], "item": url(lang, "croisieres.html")}]},
          {"@context": "https://schema.org", "@type": "ItemList", "name": t["c_h1"], "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "name": c["name"][lang], "url": url(lang, "croisieres.html") + "#cr-" + c["key"]} for i, c in enumerate(CRUISES)]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in cruise_faq(lang, t)]}]
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"


# ---------- Où partir : chiffres, liens par envie, FAQ (tout vient des données)
def _join(xs, lang):
    return ("، " if lang == "ar" else ", ").join(xs)


def where_stats(t):
    n = lambda v: sum(d["visa"] == v for d in DEST)
    items = [(len(DEST), t["w_n"]), (n("free"), t["st_free"]), (n("online"), t["st_online"]), (n("visa"), t["st_visa"])]
    return '<div class="wstats"><div class="wrap">' + "".join(f"<span><b>{a}</b>{b}</span>" for a, b in items if a) + "</div></div>"


def where_faq(lang, t):
    nm = lambda f: _join((d["name"][lang] for d in DEST if f(d)), lang)
    return [(t["w_q1"], t["w_a1"].format(l=nm(lambda d: d["visa"] == "free"))),
            (t["w_q2"], t["w_a2"].format(l=nm(lambda d: d["visa"] == "online"))),
            (t["w_q3"], t["w_a3"].format(l=nm(lambda d: 12 in d["months"]))),
            (t["w_q4"], t["w_a4"])]


def where_extra(lang, t):
    col = lambda h, links: f'<div><h3>{h}</h3>' + "".join(f'<a href="{u}">{x}</a>' for u, x in links) + "</div>"
    moods = "".join(col(t["t_" + m], [(f'voyage-{d["slug"]}.html', d["name"][lang]) for d in DEST if m in d["tags"]]) for m in ("city", "beach", "nature", "culture"))
    prep = col(t["w_prep_h"], [("visa.html", t["v_h1"]), ("budget.html", t["bud_btn"]), ("croisieres.html", t["cr_h"]), ("transport.html", t["k_nav"]), ("avant-de-partir.html", t["p_nav"])])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in where_faq(lang, t))
    return (f'<section class="band sand"><div class="wrap"><h2>{t["w_more_h"]}</h2><div class="wmore">{moods}{prep}</div></div></section>'
            f'<section class="band"><div class="wrap faqw"><div><h2>{t["w_faq_h"]}</h2><p>{t["w_cta_p"]}</p><a class="btn" href="budget.html">{t["bud_btn"]}</a></div><div class="faq">{faq}</div></div></section>')


def where_ld(lang, t, url):
    if not url:
        return ""
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": t["crumb_home"], "item": url(lang, "index.html")},
              {"@type": "ListItem", "position": 2, "name": t["w_h1"], "item": url(lang, "destinations.html")}]},
          {"@context": "https://schema.org", "@type": "ItemList", "name": t["w_h1"], "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "name": d["name"][lang], "url": url(lang, f'voyage-{d["slug"]}.html')} for i, d in enumerate(DEST)]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in where_faq(lang, t)]}]
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"


# ---------- pages
def build_tools(lang, P, page, head_bg, disc, url=None):
    t = T[lang]

    def head(img, h1, sub, extra=""):
        return f'<section class="band ahead wide" style="{head_bg(img)}"><div class="wrap">{extra}<h1>{h1}</h1><p class="meta">{sub}</p></div></section>'
    checked = f'<p class="small chk">{t["checked"].format(d=fdate(lang))}</p>' + sources(VISA_SOURCES, t)

    # Où partir
    moods = "".join(f'<option value="{m}">{t["t_" + m]}</option>' for m in ("city", "beach", "nature", "culture"))
    crumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="index.html">{t["crumb_home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{t["w_h1"]}</span></nav>'
    page("destinations.html", t["w_title"], t["w_desc"], head("istanbul", t["w_h1"], t["w_sub"], crumbs) + dest_search(lang, t, STATUS, MONTHS, moods) + where_stats(t) + f"""
<section class="band" id="liste"><div class="wrap" data-filterset data-sync>{status_chips(t)}
<div class="fbar"><span hidden>{month_select(t, lang)}<label>{t['mood']}<select data-ft><option value="">{t['all']}</option>{moods}</select></label></span><p class="cnt" role="status" {count_attrs(t)}></p></div>
<div class="dgrid">{"".join(dest_card(d, lang, P) for d in mixed(DEST))}</div><p class="none" hidden>{t['noresult']}</p>{checked}</div></section>""" + where_extra(lang, t), "destinations.html", head=where_ld(lang, t, url))

    # Avant de partir : assurance, eSIM, transport, VPN
    page("avant-de-partir.html", t["p_title"], t["p_desc"], head("flight", t["p_h1"], t["p_sub"]) + f"""
<section class="band"><div class="wrap">{disc}{prep_cards(lang)}</div></section>
<section class="band sand"><div class="wrap"><h2>{t['p_c_h']}</h2><ul class="todo">{"".join(f"<li>{x}</li>" for x in t['p_tips'])}</ul></div></section>""")

    # Voitures et transferts
    links = lambda lst, attr, btn: "".join(f'<a class="route" data-{attr}="{k}" href="#"><b>{n}</b><span>{btn}</span></a>' for k, n in names(lst, lang))
    page("transport.html", t["k_title"], t["k_desc"], head("desert", t["k_h1"], t["k_sub"]) + f"""
<section class="band"><div class="wrap">{disc}<h2>{t['k_h2a']}</h2><div class="routes">{links(CARS, "car", t["k_btn1"])}</div><p class="lead" style="margin-top:18px">{t["k_bk"][0]} <a data-aff="bikesbooking" href="#">{t["k_bk"][1]} {"←" if lang == "ar" else "→"}</a></p></div></section>
<section class="band sand"><div class="wrap"><h2>{t['k_h2b']}</h2><div class="routes">{links(TRANSFERS, "ride", t["k_btn2"])}</div><p class="lead" style="margin-top:18px">{t["k_gt"][0]} <a data-aff="gettransfer" href="#">{t["k_gt"][1]} {"←" if lang == "ar" else "→"}</a></p><p class="lead">{t["k_wp"][0]} <a data-aff="welcomepickups" href="#">{t["k_wp"][1]} {"←" if lang == "ar" else "→"}</a></p></div></section>
<section class="band"><div class="wrap"><h2>{t['k_h2c']}</h2><ul class="todo">{"".join(f"<li>{x}</li>" for x in t['k_tips'])}</ul></div></section>""")

    # Pass Go City : villes vérifiées sur gocity.com le 20/12/2026
    GOCITY = {"paris", "barcelone", "rome", "dubai", "hong-kong", "singapour"}
    # KKday : villes d'Asie, recherche vérifiée sur kkday.com le 20/12/2026
    KKDAY = {"bangkok", "bali", "singapour", "hong-kong", "kuala-lumpur"}
    # WeGoTrip : villes vérifiées sur wegotrip.com/destinations le 20/12/2026
    WEGO = {"istanbul", "tunis", "kuala-lumpur", "bakou", "rio", "nairobi", "dubai", "bangkok", "zanzibar", "le-caire", "bali", "singapour", "maurice", "petra", "hong-kong", "rome", "paris", "barcelone", "grece", "marrakech", "chefchaouen"}
    # Intui : transferts là où Kiwitaxi manque, pages vérifiées sur intui.travel le 20/12/2026
    INTUI = {"maldives", "doha", "bali", "singapour", "maurice", "petra", "hong-kong"}
    # Fiches destination
    for d in DEST:
        n, st, days = d["name"][lang], d["visa"], dest_days(d)
        note = VISAS[visa_code(d["cc"])][2] if d["cc"] != "MA" else None
        note = f'<p><strong>{note[["fr", "ar", "en", "es"].index(lang)]}.</strong></p>' if note else ""
        dist = km(CMN, (d["lat"], d["lon"]))
        fl = f'<a class="btn" data-route="CMN-{d["iata"]}" href="#">{t["d_flights"]}</a>' if d["iata"] else ""
        car, ride = BY_DEST[d["slug"]]
        move = (f'<a class="btn alt" data-car="{car}" href="#">{t["k_rent"]}</a>' if car else "") + (f'<a class="btn alt" data-ride="{ride}" href="#">{t["k_ride"]}</a>' if ride else "")
        if not ride and d["slug"] in INTUI:
            move += f'<a class="btn alt" data-aff="intui_{d["slug"].replace("-", "_")}" href="#">{t["k_ride"]}</a>'
        if d["slug"] in WEGO:
            move += f'<a class="btn alt" data-aff="wegotrip_{d["slug"].replace("-", "_")}" href="#">{t["d_audio"]}</a>'
        if d["slug"] in KKDAY:
            move += f'<a class="btn alt" data-aff="kkday_{d["slug"].replace("-", "_")}" href="#">{t["d_kkday"]}</a>'
        if d["slug"] in GOCITY:
            move += f'<a class="btn alt" data-aff="gocity_{d["slug"].replace("-", "_")}" href="#">{t["d_pass"]}</a>'
        if d["cc"] != "MA":
            move += f'<a class="btn alt" data-aff="ekta" href="#">{t["p_i_h"]}</a>'
        rel = sorted((x for x in DEST if x is not d), key=lambda x: (x["visa"] != st, -len(set(x["tags"]) & set(d["tags"])), -len(set(x["months"]) & set(d["months"]))))[:3]
        im = d["img"] or (d["slug"] if has_img(d["slug"]) else "hero")      # grande photo de la destination
        home = dict(fr="Casablanca", ar="الدار البيضاء", en="Casablanca", es="Casablanca")[lang]
        route = "" if d["cc"] == "MA" else f'<figure class="dmap"><div class="dv it-map">{flight_map(d, lang, P)}</div><figcaption class="small">{home} – {n} : <bdi>{num(dist, lang)} km</bdi></figcaption></figure>'
        desc = escape(d["intro"][lang], quote=True)
        page(f"voyage-{d['slug']}.html", t["d_title"].format(n=n), desc, f"""<section class="band ahead wide dhead" style="background-image:url({P}assets/img/{im}.jpg)"><div class="wrap">{badge(st, t, days if st == 'free' else None)}<h1>{n}</h1><p class="meta">{d['intro'][lang]}</p></div></section>
<section class="band"><div class="wrap dpage"><div>
<dl class="facts"><div><dt>{t['d_country']}</dt><dd>{COUNTRY[d['cc']][lang]}</dd></div><div><dt>{t['best']}</dt><dd>{month_text(d['months'], lang)}</dd></div><div><dt>{t['d_dist']}</dt><dd><bdi>{num(dist, lang)} km</bdi></dd></div></dl>
{month_strip(d['months'], lang, t)}
<h2>{t['d_todo']}</h2><ul class="todo">{"".join(f"<li>{x}</li>" for x in d['todo'][lang])}</ul>
<h2>{t['d_visa_h']}</h2>{note}<p>{t['d_v_' + st].format(n=days)}</p>{"" if st == "ma" else checked + f'<p><a href="visa.html">{t["d_allvisa"]}</a></p>'}
{route}
</div><aside class="box bk"><h3>{t['d_book']}</h3>{fl}<a class="btn {'alt' if fl else ''}" data-city="{d['q']}" href="#">{t['d_hotels']}</a><a class="btn alt" data-act="{d['q']}" href="#">{t['d_acts']}</a>{move}
<hr><a class="lnk" href="budget.html?d={d['slug']}">{t['bud_btn']}</a>{disc}</aside></div></section>
<section class="band sand"><div class="wrap"><div class="hd"><h2>{t['d_more']}</h2></div><div class="dgrid">{"".join(dest_card(x, lang, P) for x in rel)}</div></div></section>""", "destinations.html")

    # Visa
    i = ["fr", "ar", "en", "es"].index(lang)
    by_cc = {visa_code(d["cc"]): d for d in DEST if d["cc"] not in ("FR", "ES", "GR", "MA")}
    rows = []
    order = {"free": 0, "online": 1, "visa": 2}
    for cc, (st, days, note, sch) in sorted(VISAS.items(), key=lambda kv: (order[kv[1][0]], sort_key(COUNTRY[kv[0]][lang]) if kv[0] != "SCH" else "")):
        nm = COUNTRY[cc][lang]
        if cc in by_cc:
            nm = f'<a href="voyage-{by_cc[cc]["slug"]}.html">{nm}</a>'
        s = f'<span class="sch" hidden>{t["v_with"]} {sch[i]}</span>' if sch else ""
        search = escape(" ".join(COUNTRY[cc].values()).lower(), quote=True)
        rows.append(f'<li data-visa="{st}" data-name="{search}"{" data-sch" if sch else ""}><b>{nm}</b>{badge(st, t, days)}<span class="nt">{note[i] if note else ""}{s}</span></li>')
    money = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["m_rows"])
    page("visa.html", t["v_title"], t["v_desc"], head("flight", t["v_h1"], t["v_sub"]) + f"""
<section class="band"><div class="wrap" id="visa"><div class="fbar"><label>{t['v_search']}<input type="search" id="vq" placeholder="{t['v_ph']}" autocomplete="off"></label><label class="ck"><input type="checkbox" id="vs"> <span>{t['v_sch']}</span></label><p class="cnt" role="status" {count_attrs(t)}></p></div>
{status_chips(t, STATUS[:3])}<ul class="vl">{"".join(rows)}</ul><p class="none" hidden>{t['v_none']}</p>{checked}</div></section>
<section class="band sand"><div class="wrap"><h2>{t['v_doc_h']}</h2><ul class="todo two">{"".join(f"<li>{x}</li>" for x in t['v_docs'])}</ul><p><a class="btn" data-aff="ekta" href="#">{t['p_i_b']}</a> <a class="lnk" href="avant-de-partir.html">{t['p_c_h']}</a></p>{disc}</div></section>
<section class="band"><div class="wrap"><h2>{t['m_h']}</h2><ul class="money">{money}</ul><p class="small">{t['m_note']}</p>{sources(MONEY_SOURCES, t)}</div></section>""", "visa.html")

    # Budget
    data = [{"s": d["slug"], "n": d["name"][lang], "i": d["iata"], "ma": d["cc"] == "MA"} for d in DEST]
    opts = "".join(f'<option value="{d["slug"]}">{d["name"][lang]}</option>' for d in DEST)

    def f(i_, label, v, step, extra=""):
        return f'<label for="{i_}">{label}{extra}<input id="{i_}" type="number" inputmode="numeric" min="0" step="{step}" data-step="{step}" value="{v}"></label>'
    msg = {k: t["b_" + k] for k in ("under", "over", "total", "pp", "noflight")}
    msg.update(seg=t["b_s"], nights=t["b_nights"], pax=t["b_pax"], other=t["b_other"])
    page("budget.html", t["b_title"], t["b_desc"], head("souk", t["b_h1"], t["b_sub"]) + f"""
<section class="band"><div class="wrap bw"><form class="plan" id="bud"><fieldset><legend>{t['b_trip']}</legend><div class="pg">
<label for="b-dest">{t['b_dest']}<select id="b-dest">{opts}<option value="">{t['b_other']}</option></select></label>
{f('b-pax', t['b_pax'], 2, 1)}{f('b-nights', t['b_nights'], 7, 1)}<label for="b-date">{t['b_date']}<input id="b-date" type="date"></label></div></fieldset>
<fieldset><legend>{t['b_cost']} <span class="bunit">(<span id="b-unit">MAD</span>)</span></legend><div class="chips" role="group" aria-label="{t['b_style']}"><span class="small">{t['b_style']}</span><button type="button" class="chip" data-st="eco" aria-pressed="false">{t['b_eco']}</button><button type="button" class="chip" data-st="mid" aria-pressed="true">{t['b_mid']}</button><button type="button" class="chip" data-st="top" aria-pressed="false">{t['b_top']}</button></div>
<div class="pg"><div class="ff">{f('b-flight', t['b_flight'], '', 50)}<a class="lnk" id="b-see" href="#" target="_blank" rel="sponsored nofollow noopener">{t['b_see']}</a></div>
{f('b-hotel', t['b_hotel'], 800, 50)}{f('b-food', t['b_food'], 300, 10)}{f('b-move', t['b_move'], 80, 10)}{f('b-acts', t['b_acts'], 800, 50)}{f('b-paper', t['b_paper'], 600, 50)}
<label for="b-safe">{t['b_safe']}<select id="b-safe"><option value="0">0 %</option><option value="5">5 %</option><option value="10" selected>10 %</option><option value="15">15 %</option></select></label>{f('b-max', t['b_max'], '', 500)}</div></fieldset></form>
<aside class="bres"><p class="lab">{t['b_total']}</p><output id="b-total" for="bud" aria-live="polite"></output><p class="nofl" id="b-nofl" hidden>{t['b_noflight']}</p>
<dl><div><dt>{t['b_pp']}</dt><dd id="b-pp"></dd></div><div><dt>{t['b_day']}</dt><dd id="b-day"></dd></div><div id="b-savew" hidden><dt>{t['b_save']}</dt><dd id="b-save"></dd></div></dl>
<ul class="bars" id="b-bars"></ul><p id="b-msg" hidden></p><p id="b-allow" hidden>{t['b_allow']} <a href="visa.html">{t['nav_visa']}</a></p>
<div class="acts"><a class="btn" id="b-send" href="https://wa.me/" target="_blank" rel="noopener">{t['b_wa']}</a><button type="button" class="btn alt" id="b-print">{t['b_print']}</button></div><p class="small">{t['b_local']}</p></aside>
<script type="application/json" id="b-data">{json.dumps({"d": data, "m": msg}, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script></div></section>""", "budget.html")

    # Croisières
    ccrumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="index.html">{t["crumb_home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{t["c_crumb"]}</span></nav>'
    page("croisieres.html", t["c_title"], t["c_desc"], head("hero", t["c_h1"], t["c_sub"], ccrumbs) + cruise_search(lang, t) + cruise_stats(t) + cruise_toc(t) + f"""
<section class="band" id="regions"><div class="wrap" data-filterset data-sync><h2>{t["c_it_h"]}</h2><p class="lead">{t["c_it_p"]}</p>{status_chips(t, STATUS[:3])}<div class="fbar"><span hidden>{month_select(t, lang)}</span><p class="cnt" role="status" {count_attrs(t)}></p></div>
<div class="ccs">{"".join(cruise_card(c, lang, P) for c in CRUISES)}</div><p class="none" hidden>{t['noresult']}</p>
<div class="cinfo"><p class="small">{t['c_note']}</p>{checked}</div></div></section>""" + cruise_more(lang, t, P), "croisieres.html", head=cruise_ld(lang, t, url))
