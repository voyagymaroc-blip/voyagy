"""Cartes d'itinéraire en SVG : vraies côtes, trajet, flèches et noms des escales.

Côtes : Natural Earth 1:50m (domaine public), fichier src/geo/land-50m.json (paquet npm world-atlas 2.0.2).
"""
import json, math, os
from functools import lru_cache
from html import escape

W, H = 640, 420
BADGES = [(0, 0, 275, 88), (0, H - 88, 275, H)]   # coins réservés aux badges


@lru_cache(None)
def _rings():
    t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "geo", "land-50m.json"), encoding="utf-8"))
    (sx, sy), (tx, ty) = t["transform"]["scale"], t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in a:
            x += dx; y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    out = []
    def poly(p):
        for ring in p:
            r = []
            for i in ring:
                a = arcs[i] if i >= 0 else arcs[~i][::-1]
                r += a[1:] if r else a
            # anneaux qui franchissent la ligne de changement de date : on déroule les longitudes
            u, off = [r[0]], 0
            for p0, p1 in zip(r, r[1:]):
                off += 360 if p1[0] - p0[0] < -180 else -360 if p1[0] - p0[0] > 180 else 0
                u.append((p1[0] + off, p1[1]))
            r = u
            out.append((r, min(q[0] for q in r), min(q[1] for q in r), max(q[0] for q in r), max(q[1] for q in r)))
    def walk(g):
        if g["type"] == "GeometryCollection":
            for x in g["geometries"]: walk(x)
        elif g["type"] == "Polygon": poly(g["arcs"])
        elif g["type"] == "MultiPolygon":
            for p in g["arcs"]: poly(p)
    walk(t["objects"]["land"])
    return out


def cover(svg, key):
    """Version autonome d'une carte (image d'article) : côtes et styles inclus dans le fichier."""
    land = LAND[key][LAND[key].index("<path"):LAND[key].index("</svg>")]
    i, j = svg.index("<image"), svg.index("/>", svg.index("<image")) + 2
    css = ("<style>.way{fill:none;stroke:#0b1f45;stroke-width:3}.arr path,.dot circle,text{fill:#0b1f45}.dot circle{stroke:#fff;stroke-width:2}"
           "text{font:700 25px Arial,sans-serif;paint-order:stroke;stroke:#e9f1fd;stroke-width:6px}</style>")
    return (svg[:i] + css + f'<rect width="{W}" height="{H}" fill="#dfeafb"/>' + land + svg[j:]).replace("<svg ", f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" ', 1)


def _clip(r, x0, y0, x1, y1):
    """Découpe un polygone au cadre (Sutherland-Hodgman)."""
    for ax, lim, sign in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for i, b in enumerate(r):
            a = r[i - 1]
            ia, ib = (a[ax] - lim) * sign >= 0, (b[ax] - lim) * sign >= 0
            if ia != ib:
                k = (lim - a[ax]) / (b[ax] - a[ax])
                out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k))
            if ib: out.append(b)
        r = out
        if not r: break
    return r


def _spline(p):
    """Courbe douce (Catmull-Rom centripète) passant par tous les points."""
    out = [p[0]]
    for i in range(len(p) - 1):
        p1, p2 = p[i], p[i + 1]
        p0 = p[i - 1] if i else (2 * p1[0] - p2[0], 2 * p1[1] - p2[1])
        p3 = p[i + 2] if i + 2 < len(p) else (2 * p2[0] - p1[0], 2 * p2[1] - p1[1])
        d = lambda a, b: max(math.hypot(a[0] - b[0], a[1] - b[1]) ** .5, 1e-3)
        t0 = 0; t1 = d(p0, p1); t2 = t1 + d(p1, p2); t3 = t2 + d(p2, p3)
        for s in range(1, 13):
            t = t1 + (t2 - t1) * s / 12
            L = lambda a, b, ta, tb: tuple(((tb - t) * a[j] + (t - ta) * b[j]) / (tb - ta) for j in (0, 1))
            a1, a2, a3 = L(p0, p1, t0, t1), L(p1, p2, t1, t2), L(p2, p3, t2, t3)
            out.append(L(L(a1, a2, t0, t2), L(a2, a3, t1, t3), t1, t2))
    return out


LAND = {}   # fonds de carte (nom → SVG), écrits par build.py dans assets/maps/ et partagés entre les langues


def seamap(stops, legs, name_key, P_, rtl=False, badges=False, title=""):
    """stops : [(lat, lon, nom, pays)] · legs : pour chaque étape, les points de passage en mer [(lat, lon)…] jusqu'à l'escale suivante.
    Autant d'étapes que d'escales = retour au départ."""
    n = len(stops)
    seqs = [[stops[i][:2]] + list(v) + [stops[(i + 1) % n][:2]] for i, v in enumerate(legs)]
    allp = [p for s in seqs for p in s]
    merc = lambda la: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(la) / 2)))
    xs, ys = [p[1] for p in allp], [merc(p[0]) for p in allp]
    k = min(W * .60 / max(max(xs) - min(xs), .6), H * .52 / max(max(ys) - min(ys), .6))
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    P = lambda lo, la: (W / 2 + (lo - cx) * k, H / 2 - (merc(la) - cy) * k)

    # côtes
    x0, x1 = cx - W / 2 / k - 1, cx + W / 2 / k + 1
    inv = lambda m: math.degrees(2 * math.atan(math.exp(math.radians(m))) - math.pi / 2)
    y0, y1 = inv(cy - H / 2 / k - 1), inv(cy + H / 2 / k + 1)
    land = []
    for r, a, b, c, d in _rings():
        for sh in (-360, 0, 360):
            if c + sh < x0 or a + sh > x1 or d < y0 or b > y1: continue
            q = []
            for lo, la in _clip([(o + sh, l) for o, l in r], x0, y0, x1, y1):
                x, y = P(lo, la)
                if not q or math.hypot(x - q[-1][0], y - q[-1][1]) >= 1.3: q.append((x, y))
            if len(q) > 2: land.append("M" + "L".join(f"{x:.0f} {y:.0f}" if k < 4 else f"{x:.1f} {y:.1f}" for x, y in q) + "Z")

    LAND[name_key] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><path fill="#b3c6ec" d="{"".join(land)}"/></svg>'

    # trajet et flèches
    route, arrows, line = [], "", []
    for s in seqs:
        c = _spline([P(lo, la) for la, lo in s])
        route.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in c)); line += c
        ln = [math.hypot(c[i + 1][0] - c[i][0], c[i + 1][1] - c[i][1]) for i in range(len(c) - 1)]
        if sum(ln) < 34: continue
        acc, half = 0, sum(ln) * .55
        for i, l in enumerate(ln):
            if acc + l >= half:
                f = (half - acc) / l
                x, y = (c[i][j] + (c[i + 1][j] - c[i][j]) * f for j in (0, 1))
                deg = math.degrees(math.atan2(c[i + 1][1] - c[i][1], c[i + 1][0] - c[i][0]))
                arrows += f'<path d="M10 0L-8 -7L-4 0L-8 7Z" transform="translate({x:.1f} {y:.1f}) rotate({deg:.0f})"/>'
                break
            acc += l

    # noms : on essaie plusieurs positions et on garde celle qui gêne le moins
    xy = [P(s[1], s[0]) for s in stops]
    used = [(W - c, b, W - a, d) if rtl else (a, b, c, d) for a, b, c, d in BADGES] if badges else []
    txt = ""
    for (x, y), (_, _, name, land_name) in zip(xy, stops):
        if not name: continue
        w = max(len(name) * 12.6, len(land_name) * 10.5) + 4
        h = 46 if land_name else 24
        best = None
        for gap in (14, 26):
            for px, py, pen in ((x + gap, y - h / 2, 0), (x - gap - w, y - h / 2, 1), (x - w / 2, y + gap, 2), (x - w / 2, y - gap - h, 2),
                                (x + gap * .7, y + gap * .7, 3), (x - gap * .7 - w, y + gap * .7, 3), (x + gap * .7, y - gap * .7 - h, 3), (x - gap * .7 - w, y - gap * .7 - h, 3)):
                bx = (px, py, px + w, py + h)
                cost = pen + gap / 10
                cost += 400 * (px < 8 or py < 6 or px + w > W - 8 or py + h > H - 6)
                cost += sum(300 for u in used if bx[0] < u[2] and bx[2] > u[0] and bx[1] < u[3] and bx[3] > u[1])
                cost += sum(60 for q in xy if bx[0] - 8 < q[0] < bx[2] + 8 and bx[1] - 8 < q[1] < bx[3] + 8)
                cost += sum(2 for q in line if bx[0] < q[0] < bx[2] and bx[1] < q[1] < bx[3])
                if best is None or cost < best[0]: best = (cost, bx)
        bx = best[1]; used.append(bx)
        mid = (bx[0] + bx[2]) / 2
        side = "start" if bx[0] >= x else "end" if bx[2] <= x else "middle"
        tx = {"start": bx[0], "end": bx[2], "middle": mid}[side]
        if rtl and side != "middle": side = "end" if side == "start" else "start"   # en arabe, « start » est à droite
        txt += f'<text class="n" x="{tx:.0f}" y="{bx[1] + 19:.0f}" text-anchor="{side}">{escape(name)}</text>'
        if land_name: txt += f'<text class="l" x="{tx:.0f}" y="{bx[1] + 39:.0f}" text-anchor="{side}">{escape(land_name)}</text>'
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7"/>' for x, y in xy)
    aria = f'role="img" aria-label="{escape(title)}"' if title else 'aria-hidden="true"'
    return (f'<svg class="smap" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" {aria} direction="{"rtl" if rtl else "ltr"}">'
            f'<image href="{P_}assets/maps/{name_key}.svg" width="{W}" height="{H}"/><path class="way" d="{"".join(route)}"/><g class="arr">{arrows}</g><g class="dot">{dots}</g>{txt}</svg>')
