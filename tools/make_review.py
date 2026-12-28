"""Baut die Review-Seiten konzepte/review-bits-and-bolts/, konzepte/review-wacht/ und konzepte/review-lines-and-loads/ (Prüfung vom 28.12.2026).
Quelle: tools/review/*.md (Berichte der Prüfer) und tools/review/auswahl.py (Titel, Doppelte, Urteil).
Aufruf: python tools/make_review.py"""
import html, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "review"))
import auswahl as A

HIER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HIER)
SCHWERE = ["kritisch", "hoch", "mittel", "klein"]
FELDER = ["Was", "Beleg", "Folge für Spieler", "Vorschlag", "Aufwand"]


def inline(t):
    codes = []
    t = re.sub(r"`([^`]+)`", lambda m: codes.append(m[1]) or f"\0{len(codes) - 1}\0", t)
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"~~(.+?)~~", r"<del>\1</del>", t)
    return re.sub(r"\0(\d+)\0", lambda m: "<code>" + html.escape(codes[int(m[1])], quote=False) + "</code>", t)


def md(t):
    aus, zeilen, i = [], t.strip("\n").split("\n"), 0
    absatz = []

    def leeren():
        if absatz:
            aus.append("<p>" + inline(" ".join(absatz)) + "</p>")
            absatz.clear()
    while i < len(zeilen):
        z = zeilen[i].strip()
        if not z:
            leeren()
        elif z.startswith("|"):
            leeren()
            tab = []
            while i < len(zeilen) and zeilen[i].strip().startswith("|"):
                tab.append([c.strip() for c in zeilen[i].strip().strip("|").split("|")])
                i += 1
            kopf, rest = tab[0], [r for r in tab[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            aus.append('<div class="tab"><table><tr>' + "".join(f"<th>{inline(c)}</th>" for c in kopf) + "</tr>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rest) + "</table></div>")
            continue
        elif re.match(r"(- |\d+\. )", z):
            leeren()
            tag, punkte = ("ul" if z.startswith("- ") else "ol"), []
            while i < len(zeilen) and zeilen[i].strip():
                m = re.match(r"\s*(- |\d+\. )(.*)", zeilen[i])
                if m:
                    punkte.append(m[2])
                else:
                    punkte[-1] += " " + zeilen[i].strip()
                i += 1
            aus.append(f"<{tag}>" + "".join(f"<li>{inline(p)}</li>" for p in punkte) + f"</{tag}>")
            continue
        else:
            absatz.append(z)
        i += 1
    leeren()
    return "\n".join(aus)


def lies(name):
    t = open(os.path.join(HIER, "review", name + ".md"), encoding="utf-8").read().replace("\r\n", "\n")
    teile = dict((m[1].strip(), m[2]) for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", t, re.S | re.M))
    funde = {}
    for m in re.finditer(r"^### F(\d+) \|(.+?)\n(.*?)(?=^### F|\Z)", teile["Funde"], re.S | re.M):
        kopf = dict((k.strip(), v.strip()) for k, v in (x.split(":", 1) for x in m[2].split("|")))
        rumpf = m[3]
        stellen = [(x.start(), x.end(), x[1]) for x in re.finditer(r"\*\*(" + "|".join(FELDER) + r"):\*\*", rumpf)]
        f = {"kopf": kopf}
        for k, (_, e, n) in enumerate(stellen):
            f[n] = rumpf[e:stellen[k + 1][0] if k + 1 < len(stellen) else len(rumpf)].strip()
        funde[int(m[1])] = f
    return teile, funde


def bild(slug, datei, text):
    return (f'<figure><a href="bilder/{datei}"><img loading="lazy" src="bilder/{datei}" alt="{html.escape(text)}"></a>'
            f"<figcaption>{inline(text)}</figcaption></figure>")


def seite(spiel):
    S = A.SPIELE[spiel]
    berichte, alle = {}, []
    for b in S["bereiche"]:
        teile, funde = lies(b["datei"])
        berichte[b["kz"]] = (teile, funde)
        for n, f in funde.items():
            kz = f"{b['kz']}{n}"
            nur = f["kopf"].get("Spiel", "")
            if kz not in S["titel"]:
                if nur and not nur.startswith((S["marke"], "beide")):
                    continue
                raise SystemExit(f"{spiel}: Titel fehlt für {kz}: {f.get('Was', '')[:120]}")
            f["id"], f["titel"], f["bereich"] = kz, S["titel"][kz], b
            f["schwere"] = S.get("schwere", {}).get(kz, f["kopf"]["Schwere"].split()[0])
            f["doppelt"] = S["doppelt"].get(kz)
            f["auch"] = [k for k, v in S["doppelt"].items() if v == kz]
            alle.append(f)
    ids = {f["id"] for f in alle}
    unbekannt = [k for k in list(S["titel"]) + list(S["doppelt"].values()) + S["geprueft"] if k not in ids]
    assert not unbekannt, unbekannt
    einzeln = [f for f in alle if not f["doppelt"]]
    fertig = S.get("erledigt", {})
    assert not [k for k in fertig if k not in ids]
    weg = lambda k: k in fertig or next((f["doppelt"] for f in alle if f["id"] == k), None) in fertig
    offen = [f for f in einzeln if not weg(f["id"])]
    zahl = {s: sum(f["schwere"] == s for f in offen) for s in SCHWERE}
    st = lambda k, t: f"<del>{t}</del>" if weg(k) else t
    link = lambda k: f'<a href="#{k}">{k}</a>'
    o = []
    # Kopf
    o.append(f'<header class="hero"><div class="in"><h1>{S["name"]}</h1><div class="sub">Review · {A.DATUM} · {S["stand"]}</div>')
    o.append(md(S["urteil"]))
    o.append('<div class="kacheln">' + "".join(f'<div class="s-{s}"><b>{zahl[s]}</b><span>{s}</span></div>' for s in SCHWERE)
             + f"<div><b>{len(offen)}</b><span>Funde offen</span></div>" + (f'<div class="s-klein"><b>{len(einzeln) - len(offen)}</b><span>erledigt</span></div>' if fertig else "") + "</div></div></header>")
    o.append('<main id="doc" class="in">')
    o.append('<nav class="inhalt">' + "".join(f'<a href="#{a}">{t}</a>' for a, t in
             [("zuerst", "Zuerst beheben"), ("noten", "Noten"), ("gut", "Was gut ist"), ("entscheiden", "Entscheidungen"), ("liste", "Alle Funde")]
             + [("b-" + b["kz"], b["name"]) for b in S["bereiche"]] + [("bilder", "Bilder"), ("pruefung", "So wurde geprüft")]) + "</nav>")
    o.append('<h2 id="zuerst">Zuerst beheben</h2>' + md(S["zuerst_text"]) + '<ol class="zuerst">')
    for ks, titel, text in S["zuerst"]:
        zu = all(weg(k) for k in ks)
        t1, t2 = (f"<del>{inline(x)}</del>" if zu else inline(x) for x in (titel, text))
        o.append(f"<li{' class=fertig' if zu else ''}><strong>{t1}</strong>{' <span class=\"s ok\">erledigt</span>' if zu else ''}<p>{t2}</p><span class=\"ref\">{' · '.join(link(k) for k in ks)}</span></li>")
    o.append("</ol>")
    o.append('<h2 id="noten">Noten je Bereich</h2><div class="tab"><table><tr><th>Bereich</th><th>Note</th><th>Kurz</th></tr>'
             + "".join(f'<tr><td><a href="#b-{b["kz"]}">{b["name"]}</a></td><td class="note">{b["note"]}/10</td><td>{inline(b["kurz"])}</td></tr>' for b in S["bereiche"])
             + "</table></div>")
    o.append('<h2 id="gut">Was gut ist</h2>' + md(S["gut"]))
    if S.get("entscheiden"):
        o.append('<h2 id="entscheiden">Das musst du entscheiden</h2>' + md(S["entscheiden"]))
    # Liste mit Filter (ohne Skript)
    o.append('<h2 id="liste">Alle Funde</h2><p>Die Kürzel führen zum ausführlichen Eintrag. ✔ = beim Zusammenstellen noch einmal selbst nachgeprüft.</p><div class="filterbox">')
    o.append("".join(f'<input type="radio" name="f" id="f-{s}"{" checked" if s == "alle" else ""}><label for="f-{s}">{s}</label>' for s in ["alle"] + SCHWERE))
    o.append('<div class="tab"><table><tr><th>Nr.</th><th>Schwere</th><th>Fund</th><th>Bereich</th><th>Aufwand</th></tr>')
    for f in sorted(einzeln, key=lambda f: (weg(f["id"]), SCHWERE.index(f["schwere"]))):
        auch = f' <small>auch {", ".join(link(k) for k in f["auch"])}</small>' if f["auch"] else ""
        o.append(f'<tr class="z-{f["schwere"]}{" fertig" if weg(f["id"]) else ""}"><td>{link(f["id"])}</td><td><span class="s s-{f["schwere"]}">{f["schwere"]}</span></td>'
                 f'<td>{st(f["id"], inline(f["titel"]))}{" ✔" if f["id"] in S["geprueft"] else ""}{auch}</td><td>{f["bereich"]["name"]}</td><td>{inline(re.split(r"[ ,.(]", f.get("Aufwand", "–"))[0])}</td></tr>')
    o.append("</table></div><p><small>Aufwand: S = klein, M = mittel, L = groß.</small></p></div>")
    # Bereiche
    for b in S["bereiche"]:
        teile, funde = berichte[b["kz"]]
        o.append(f'<h2 id="b-{b["kz"]}">{b["name"]} <span class="noteh">{b["note"]}/10</span></h2>')
        if "kurzurteil" in b:
            o.append(md(b["kurzurteil"]))
        else:
            kurz = re.sub(r"^\**(Kurz)?Note.*$", "", teile["Kurzurteil"], flags=re.M)
            o.append(md(re.sub(r"^Belegbilder:.*$", "", kurz, flags=re.M)))
        o.append("<h3>Gut</h3>" + md(b.get("gut") or teile["Gut"]) + "<h3>Funde</h3>")
        for n, f in funde.items():
            if "id" not in f:
                continue
            marken = f'<span class="s s-{f["schwere"]}">{f["schwere"]}</span><span class="s">{f["kopf"]["Art"]}</span><span class="s">{inline(f["kopf"]["Status"])}</span>'
            if f["id"] in S["geprueft"]:
                marken += '<span class="s ok">✔ nachgeprüft</span>'
            if weg(f["id"]):
                marken += '<span class="s ok">erledigt</span>'
            o.append(f'<details class="fund r-{f["schwere"]}" id="{f["id"]}"{" open" if f["schwere"] in ("kritisch", "hoch") and not f["doppelt"] and not weg(f["id"]) else ""}><summary><b>{f["id"]}</b> {st(f["id"], inline(f["titel"]))}<br>{marken}</summary>')
            if f["doppelt"]:
                o.append(f'<p class="hin">Derselbe Punkt wie {link(f["doppelt"])}, von einem zweiten Prüfer gefunden.</p>')
            if f["id"] in fertig:
                o.append('<div class="hin">' + md("**Erledigt am 28.12.2026:** " + fertig[f["id"]]) + "".join(bild(spiel, d, t) for d, t in S.get("danach", {}).get(f["id"], [])) + "</div>")
            if f["id"] in S.get("nachtrag", {}):
                o.append('<div class="hin">' + md(S["nachtrag"][f["id"]]) + "</div>")
            for feld in FELDER:
                if f.get(feld):
                    o.append(f'<div class="feld"><span>{feld}</span><div>{md(f[feld])}</div></div>')
            o.append("".join(bild(spiel, d, t) for d, t in S["belege"].get(f["id"], [])) + "</details>")
        if "Passt der Stil zur Welt?" in teile:
            o.append("<h3>Passt der Stil zur Welt?</h3>" + md(teile["Passt der Stil zur Welt?"]))
        for t in teile:
            if t.startswith("Checkliste"):
                m = re.search(r"\*\*" + re.escape(S["check"]) + r".*?\*\*\n(.*?)(?=\n\*\*|\Z)", teile[t], re.S)
                o.append("<h3>Checkliste bis zur Veröffentlichung</h3>" + md(m[1].replace("- [ ] ", "- ")))
    o.append('<h2 id="bilder">Bilder vom heutigen Stand</h2><div class="galerie">' + "".join(bild(spiel, d, t) for d, t in S["galerie"]) + "</div>")
    o.append('<h2 id="pruefung">So wurde geprüft</h2>' + md(S["pruefung"]))
    for b in S["bereiche"]:
        o.append(f'<details class="fund"><summary>{b["name"]}: Vorgehen und was nicht geprüft wurde</summary>{md(berichte[b["kz"]][0]["So habe ich geprüft"])}</details>')
    o.append("</main>")
    kopf = ('<!DOCTYPE html>\n<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{S["name"]}: Review</title>\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<style>{open(os.path.join(HIER, "review", "review.css"), encoding="utf-8").read()}</style></head><body>\n'
            f'<nav class="oben"><a href="../">‹ Alle Konzepte</a>{"".join(f'<a href="../{x["slug"]}/">{x["name"]}: Review ›</a>' for k, x in A.SPIELE.items() if k != spiel)}</nav>\n')
    ziel = os.path.join(ROOT, "konzepte", S["slug"])
    seite_html = kopf + "\n".join(o) + "\n</body></html>\n"
    seite_html = seite_html.replace("rev/arbeit/", "arbeit/")
    assert "C:\\Users" not in seite_html and "/c/Users" not in seite_html
    fehlt = [d for d in set(re.findall(r'src="bilder/([^"]+)"', seite_html)) if not os.path.exists(os.path.join(ziel, "bilder", d))]
    assert not fehlt, fehlt
    with open(os.path.join(ziel, "index.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(seite_html)
    print(spiel, zahl, len(einzeln), "von", len(alle), len(seite_html) // 1024, "KB")


if __name__ == "__main__":
    for sp in A.SPIELE:
        seite(sp)
