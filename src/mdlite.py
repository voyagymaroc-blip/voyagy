"""Lecture des articles du blog (Markdown + en-tête YAML écrits par le CMS), sans dépendance."""
import html, re


def _scalar(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
        return v.replace("\\\"", "\"")
    if v.lower() in ("true", "false"):
        return v.lower() == "true"
    return v


def front_matter(text):
    """Renvoie (dict, corps). Gère `clé: valeur`, les guillemets et les blocs `>-` / `|`."""
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end < 0:
        return {}, text
    head, body = text[3:end].strip("\n").split("\n"), text[end + 4:].lstrip("\n")
    data, i = {}, 0
    while i < len(head):
        m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", head[i])
        i += 1
        if not m:
            continue
        k, v = m.group(1), m.group(2)
        if v in (">", ">-", "|", "|-", ">+", "|+"):
            lines = []
            while i < len(head) and (head[i].startswith(" ") or not head[i].strip()):
                lines.append(head[i].strip()); i += 1
            data[k] = (" " if v.startswith(">") else "\n").join(lines).strip()
        else:
            data[k] = _scalar(v)
    return data, body


def _inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img src="\2" alt="\1" loading="lazy">', t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", t)
    return t


def markdown(md):
    """Markdown simple : titres, paragraphes, listes, citations, gras, italique, liens, images."""
    out, para, lst = [], [], None

    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + _inline(" ".join(para)) + "</p>"); para = []
        if lst:
            tag, items = lst
            out.append(f"<{tag}>" + "".join(f"<li>{_inline(x)}</li>" for x in items) + f"</{tag}>"); lst = None

    for raw in md.replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        s = line.strip()
        if not s:
            flush(); continue
        h = re.match(r"^(#{1,4})\s+(.*)$", s)
        ul = re.match(r"^[-*+]\s+(.*)$", s)
        ol = re.match(r"^\d+[.)]\s+(.*)$", s)
        if h:
            flush(); n = max(2, len(h.group(1)))
            out.append(f"<h{n}>{_inline(h.group(2))}</h{n}>")
        elif ul or ol:
            if para:
                out.append("<p>" + _inline(" ".join(para)) + "</p>"); para = []
            tag = "ul" if ul else "ol"
            if not lst or lst[0] != tag:
                flush(); lst = (tag, [])
            lst[1].append((ul or ol).group(1))
        elif s.startswith(">"):
            flush(); out.append("<blockquote><p>" + _inline(s.lstrip("> ")) + "</p></blockquote>")
        else:
            if lst:
                flush()
            para.append(s)
    flush()
    return "\n".join(out)


def read_post(path):
    data, body = front_matter(open(path, encoding="utf-8").read())
    data["html"] = markdown(body)
    words = len(re.findall(r"\w+", body))
    data["minutes"] = max(1, round(words / 200))
    return data
