"""Ausführliche Abschnitte für die Seiten von Bits & Bolts und Bots & Buddies im Bereich B.A.B.E.L.

Wird von make_babel.py benutzt. Roboter, Gegner und Bilder aus Bots & Buddies liegen fest in babel/img/,
copy_images() holt nur die Bildschirmfotos aus dem Ordner Bits-and-Bolts daneben.
"""
import os

from archiv_data import ORDER, BASE, TRAIT, PUZZLE, UNLOCK, ROLE, ATTR, LAYERS, HOME, KEEPSAKE, COLORS, SAYS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IMG = os.path.join(OUT, "babel", "img")


## Gegner aus Bots & Buddies (früher in make_archiv.py)
FOES = [
    ("bug", "Bug", "Gegner", "FF5252", 12, 3, 14, 3, 3, "ab Kampf 1", "alle Ebenen",
     "Der häufigste Gegner. Schwach, aber oft in Gruppen. Steht vorn.", False, "Rückt in der Formation vor."),
    ("drone", "Spam-Drohne", "Gegner", "B46CFF", 9, 4, 13, 4, 3, "ab Kampf 2", "alle Ebenen",
     "Fliegt über die vorderen Reihen hinweg und zielt auf den hintersten Roboter.", False, "Fliegt mit und wirft Bomben."),
    ("turret", "Firewall", "Gegner", "FF5252", 12, 8, 8, 6, 6, "ab Kampf 3", "alle Ebenen",
     "Langsam, schießt aber wild und hart auf irgendwen im Team.", False, "Schießt auf zufällige Blöcke."),
    ("worm", "Rostwurm", "Gegner", "D9773A", 34, 7, 7, 6, 6, "ab Kampf 4", "alle Ebenen, im Kabelsalat und im Netzteil doppelt so oft",
     "Zäh und gepanzert (1 Panzerung). Hält lange durch.", False, "Braucht mehrere Treffer."),
    ("frost", "Frostbug", "Gegner", "4DE8FF", 16, 4, 11, 5, 5, "ab Kampf 21", "Lüftergrund (vor allem), Netzteil",
     "Seine Treffer kühlen ab: Wer getroffen wird, ist später wieder dran.", True, ""),
    ("spark", "Wackelkontakt", "Gegner", "FF9A3D", 11, 4, 16, 5, 5, "ab Kampf 11", "Kabelsalat (vor allem), Lüftergrund, Netzteil",
     "Schnell und geladen: Wer ihn trifft, bekommt einen Schlag zurück, der tiefer im Schacht stärker wird.", True, ""),
    ("heat", "Überhitzer", "Gegner", "FF5252", 18, 6, 9, 7, 7, "ab Kampf 31", "Netzteil (vor allem)",
     "Strahlt Hitze ab und trifft das ganze Team zugleich, jeden mit 60 % seines Schadens.", True, ""),
    ("boss", "Bluescreen", "Boss", "3B6BFF", 80, 8, 9, 25, 25, "Kampf 5, 10, 15",
     "Mitte von Schraubenhalde und Kabelsalat (dort mit Wackelkontakten), Wächter der Schraubenhalde, im Netzteil im Wechsel",
     "Trifft das ganze Team zugleich. Hinterlässt ein seltenes Teil und einen Akku.", False, "Boss-Welle alle 5 Wellen."),
    ("short", "Kurzschluss", "Wächter", "FFB000", 75, 9, 14, 30, 30, "Kampf 20, 25",
     "Wächter des Kabelsalats, Boss in der Mitte des Lüftergrunds, im Netzteil im Wechsel",
     "Schnell, schlägt wild um sich und landet viele Volltreffer (25 %). Kommt mit Wackelkontakt und Spam-Drohne.", True, ""),
    ("chiller", "Kältekern", "Wächter", "4DE8FF", 95, 7, 8, 35, 35, "Kampf 30, 35",
     "Wächter des Lüftergrunds, Boss in der Mitte des Netzteils, dort auch im Wechsel",
     "Trifft das ganze Team und kühlt alle zugleich ab. Kommt mit Frostbug und Bug.", True, ""),
    ("trafo", "Brummtrafo", "Wächter", "FF7A45", 110, 7, 7, 40, 40, "Kampf 40, danach im Wechsel",
     "Wächter des Netzteils, dort im Wechsel mit den anderen drei",
     "Brummt so laut, dass er das ganze Team zugleich trifft. Wer ihn trifft, verbrennt sich: 3 Schaden zurück. Kommt mit Überhitzer und Frostbug.", True, ""),
]

SHOTS = [("01", "Nur Logik, kein Raten"), ("02", "42 Roboter"), ("03", "Immer neue Regeln"),
         ("04", "10 Etagen bis zum Hauptrechner"), ("05", "Tipps erklären statt verraten"), ("06", "Der Hauptrechner"),
         ("07", "Werkstatt mit Meisterlacken"), ("08", "BABEL im Archiv")]


def copy_images():
    os.makedirs(os.path.join(IMG, "bots"), exist_ok=True)
    os.makedirs(os.path.join(IMG, "foes"), exist_ok=True)
    # Roboter, Gegner und Bilder aus Bots & Buddies liegen fest in babel/img (bots/, foes/, bb_*.png)
    # Bildschirmfotos aus dem Store, verkleinert
    src = os.path.join(OUT, "..", "Bits-and-Bolts", "store", "de", "screenshots")
    if os.path.isdir(src):
        from PIL import Image
        for key, _ in SHOTS:
            p = os.path.join(src, key + ".png")
            if os.path.exists(p):
                Image.open(p).convert("RGB").resize((360, 720), Image.LANCZOS).save(os.path.join(IMG, "bnb_" + key + ".jpg"), quality=82)


def table(head, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "\n".join("        <tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="babel-table-wrap"><table class="babel-table{cls}">\n        <thead><tr>{th}</tr></thead>\n        <tbody>\n{tr}\n        </tbody>\n      </table></div>'


def bot_img(b, size=40):
    return f'<img class="pix" src="../img/bots/{b.lower()}.png" alt="" width="{size}" height="{int(size * 1.2)}" loading="lazy">'


# ── Bits & Bolts ─────────────────────────────────────────────────────────────
## Seit 08.12.2026 (Stand 1.2.3): Roboter, Freischaltungen, Ereignisse und Stufen kommen direkt aus dem Spiel
## (Bits-and-Bolts/i18n/de.json und core/run_logic.gd daneben), damit die Seite nicht wieder veraltet.
BNB = os.path.join(OUT, "..", "Bits-and-Bolts")
## Die Seite beschreibt die Fassung im Store, nicht den Arbeitsstand: Commit von 1.5.0 (Code 64). Beim nächsten Update anheben.
BNB_REV = "9af5f20"


def _bnb_file(rel):
    import subprocess
    return subprocess.run(["git", "-C", BNB, "show", f"{BNB_REV}:{rel}"], capture_output=True, check=True).stdout.decode("utf-8")


BNB_SECRET = {"UNI": ("Joker", "Stufe 5 ohne Kurzschluss gewinnen, oder ein Geheimnis auf der Startseite"),
              "REX": ("Gast aus Amps &amp; Arcs", "kommt, sobald er in Amps &amp; Arcs frei ist"),
              "LUNA": ("Gast aus Echoes &amp; Encores", "kommt, sobald sie in Echoes &amp; Encores frei ist"),
              "DUO": ("Gast aus Lines &amp; Loads", "kommt, sobald es in Lines &amp; Loads frei ist"),
              "LILY": ("Gast aus Bots &amp; Boots", "kommt, sobald sie in Bots &amp; Boots frei ist")}
## Art der Roboter, die nach den ersten 22 dazukamen (die anderen stehen in archiv_data.ROLE)
ROLE_NEW = {**{b: "Rätselhinweis" for b in ("SWAP", "SYM", "CLUMP")}, **{b: "Zusatzregel" for b in ("QUAD", "STEP", "EDGE", "FLICK")},
            **{b: "Ereignis" for b in ("DIMM", "AMP", "FUZZ")}, **{b: "Fähigkeit" for b in ("FUSE", "VOLT", "SORT", "PING", "PROBE")}}
SECRET_COLORS = {"UNI": "FF9EDB", "REX": "9CC46E", "LUNA": "E0A84A", "DUO": "EDE24A", "LILY": "FF8FC7"}


def _bnb_text():
    import json
    return json.loads(_bnb_file("i18n/de.json"))


def _bnb_logic():
    """BOTS und UNLOCKS aus core/run_logic.gd."""
    import re
    src = _bnb_file("core/run_logic.gd")
    bots = re.findall(r'"(\w+)"', re.search(r"^const BOTS := \[(.*?)\]", src, re.S | re.M).group(1))
    unlocks = {}
    for m in re.finditer(r'"(\w+)": \{"(wins|stat)": (\d+|\[[^\]]*\])(?:, "need": (\d+))?', src[src.index("const UNLOCKS"):]):
        if m.group(2) == "wins":
            unlocks[m.group(1)] = ("wins", int(m.group(3)), [])
        else:
            unlocks[m.group(1)] = ("stat", int(m.group(4)), re.findall(r'"([\w:]+)"', m.group(3)))
    return bots, unlocks


def bnb_regular():
    """Die 37 Roboter ohne die geheimen, in der Reihenfolge des Spiels."""
    return [b for b in _bnb_logic()[0] if b not in BNB_SECRET]


def _bnb_colors():
    """ROBOT_COLORS aus ui/style.gd."""
    import re
    src = _bnb_file("ui/style.gd")
    return dict(re.findall(r'"(\w+)": Color\("(\w+)"\)', src[src.index("const ROBOT_COLORS"):].split("\n}", 1)[0]))


def copy_bnb_bots():
    """Bilder aller Roboter aus Bits & Bolts."""
    import shutil
    os.makedirs(os.path.join(IMG, "bots"), exist_ok=True)
    for b in _bnb_logic()[0]:
        shutil.copyfile(os.path.join(BNB, "assets", "robots", b.lower() + ".png"), os.path.join(IMG, "bots", b.lower() + ".png"))


def _bnb_unlock(bot, unlocks, t):
    if bot == "BYTE":
        return "Von Anfang an dabei"
    kind, need, stats = unlocks[bot]
    if kind == "wins":
        return "Frei nach %d %s" % (need, "Sieg" if need == 1 else "Siegen")
    key = stats[0]
    if key.startswith("rule:"):
        return "Frei nach %d Rätseln mit „%s“" % (need, t["rule_%s_name" % key[5:]])
    if key.startswith("event:"):
        return "Frei nach %d Rätseln mit %s" % (need, " oder ".join("„%s“" % t["curse_" + s[6:]] for s in stats))
    return {"zap_solved": "Frei nach %d Rätseln, die trotz Kurzschluss gelöst sind", "tips": "Frei nach %d genutzten Tipps",
            "two_events": "Frei nach %d Rätseln mit zwei Ereignissen", "size8": "Frei nach %d Rätseln in 8×8",
            "bots_won": "Frei nach Siegen mit %d verschiedenen Robotern"}[key] % need


def bits_and_bolts():
    t = _bnb_text()
    bots, unlocks = _bnb_logic()
    shots = "\n".join(f'        <figure><img src="../img/bnb_{k}.jpg" alt="{n}" width="180" height="360" loading="lazy"><figcaption>{n}</figcaption></figure>'
                      for k, n in SHOTS)
    regular = [b for b in bots if b not in BNB_SECRET]
    colors, role = _bnb_colors(), {**ROLE, **ROLE_NEW}
    memories = 3 * len(bots)
    awards = _bnb_file("core/achievements.gd").count('{"id":')
    bot_items = "\n".join(
        f'        <li class="babel-bot" style="--bc:#{colors[b]}">{bot_img(b)}<div><b>{b}</b> <span class="babel-tag">{role[b]}</span>'
        f'<p>{t["bot_%s_d" % b.lower()]}</p><small>{_bnb_unlock(b, unlocks, t)}</small></div></li>'
        for b in regular)
    secret_items = "\n".join(
        f'        <li class="babel-bot" style="--bc:#{SECRET_COLORS[b]}">{bot_img(b)}<div><b>{b}</b> <span class="babel-tag">{BNB_SECRET[b][0]}</span>'
        f'<p>{t["bot_%s_d" % b.lower()]}</p><small>{BNB_SECRET[b][1][0].upper() + BNB_SECRET[b][1][1:]}</small></div></li>'
        for b in bots if b in BNB_SECRET)
    ev = lambda k: f'<b>{t["curse_" + k]}:</b> {t["curse_" + k + "_d"]}'
    events = "\n".join(f"      <li>{ev(k)}</li>" for k in ["dark", "surge", "noise", "err", "virus", "rush", "fog"])
    bosses = "\n".join(f'      <li><b>{t["boss_%s_name" % k]}:</b> {t["boss_%s_short" % k]}.</li>' for k in ("silence", "mirror", "feedback"))
    levels = [["0", t["level_none"].replace("6x6", "6×6")]] + [[str(n), t["level_fx_%d" % n].replace("8x8", "8×8")] for n in range(1, 6)]
    return f"""
    <h2>Bilder</h2>
    <div class="babel-shots">
{shots}
    </div>

    <h2>Die Regeln</h2>
    <p>Immer gilt:</p>
    <ol class="babel-list">
      <li>Jede Zelle bekommt eine 0 oder eine 1.</li>
      <li>Nie drei gleiche Ziffern direkt nebeneinander oder untereinander.</li>
      <li>Jede Zeile und jede Spalte hat gleich viele Nullen und Einsen.</li>
    </ol>
    <p>Nur wenn ein Rätsel es anzeigt: Keine zwei Zeilen und keine zwei Spalten sind gleich (Einzigartig), und Zeichen zwischen Zellen: <code>=</code> heißt gleich, <code>×</code> heißt verschieden. Jedes Rätsel hat genau eine Lösung und lässt sich ohne Raten lösen.</p>
    <p><b>Zahlensysteme:</b> Zeigt ein Rätsel Oktal-, Hex- oder ASCII-Hinweise, stehen über den Spalten die Stellenwerte (4 2 1, 8 4 2 1 oder alle Zweierpotenzen). Umrechnen im Kopf ist nicht nötig.</p>
    <p><b>Bedienung:</b> nach oben wischen setzt eine 1, nach unten eine 0, Tippen setzt eine Notiz. Erst das Loslassen trägt ein, Zurückziehen bricht ab.</p>

    <h2>Ein Run</h2>
    <ul class="babel-list">
      <li><b>Kurzschluss:</b> Eine falsche Ziffer wird nicht eingetragen, sie kostet eine Ladung, und der Roboter hilft weiter. Ab Stufe 2 verrät er die richtige Ziffer nicht mehr, die Lernhilfe lässt sich einstellen. Ist der Akku leer, ist der Run vorbei.</li>
      <li><b>5 Ladungen und 3 Tipps</b> zum Start, für jeden Roboter gleich. Tipps erklären den nächsten Schritt, statt die Lösung zu verraten.</li>
      <li><b>10 Etagen:</b> 7 Rätsel, 2 Zwischenrechner (Etage 4 und 7, schwerer, mit Ereignis, danach +2 Ladungen, ab Stufe 4 +3, oder +1 Tipp) und oben der Hauptrechner mit 1 bis 4 Sektoren, nach jedem +1 Ladung.</li>
      <li><b>Gastroboter:</b> Die ersten zwei Etagen kommen vom gewählten Roboter, danach mischen andere freigeschaltete Roboter mit ihren Regeln mit.</li>
      <li><b>Der Roboter spielt mit:</b> Er lebt unter dem Raster, atmet, schaut zu, nickt bei einer fertigen Linie und zuckt beim Kurzschluss. Wer mag, hört freche Sprüche, passiv-sarkastisch, nie beleidigend. Abschaltbar.</li>
      <li><b>Punkte:</b> Jeder Run bringt Punkte, höhere Stufen bis zum Fünffachen. Ohne Kurzschluss, ohne Tipp und mit Tempo gibt es mehr dazu, und jeder Roboter hat seine eigene Bestmarke.</li>
      <li><b>Nächstes Ziel:</b> Nach jedem Run steht da, was als Nächstes erreichbar ist.</li>
      <li>Ein unterbrochener Run geht genau so weiter, mit derselben Karte und denselben Rätseln.</li>
    </ul>

    <h2>Der Weg nach oben</h2>
    {table(["Etage", "Gegend", "Wetter dort"], [
        ["1–2", "Steckkarten", "keins, so weit unten wird kein Rätsel verflucht"],
        ["3–4", "Knopfzelle", "Stromausfall"],
        ["5–7", "Chipsatz", "Überspannung oder Ansteckung"],
        ["8–9", "Arbeitsspeicher", "Störsignal oder Nebel"],
        ["10", "Hauptrechner", "Alles kommt zusammen. Jeder Sektor bringt eine Erinnerung zurück."],
    ])}
    <p>Wird ein Rätsel verflucht, bringt es in der Hälfte der Fälle das Wetter seiner Gegend, sonst ein zufälliges Ereignis. Ereignisse zählen in Zügen, nicht in Sekunden, und alles, was sie verlangen, lässt sich logisch herleiten:</p>
    <ul class="babel-list">
{events}
    </ul>

    <h2>Der Hauptrechner wehrt sich</h2>
    <p>Ab Stufe 1 hat jeder Sektor im Hauptrechner eine eigene Boss-Regel, auf Stufe 5 kommen am Ende zwei zusammen:</p>
    <ul class="babel-list">
{bosses}
    </ul>

    <h2>Sechs Stufen</h2>
    <p>Jeder Sieg öffnet die nächste Stufe. Die Stufe ändert nicht Ladung und Tipps, sie macht die Rätsel schwerer.</p>
    {table(["Stufe", "Was dazukommt"], levels)}

    <h2>Endlos und Rangliste</h2>
    <ul class="babel-list">
      <li><b>Endlos</b> öffnet sich nach dem ersten Sieg: ein Rätsel nach dem anderen, Etage um Etage, jede etwas schwerer, ab Etage 91 so schwer wie Stufe 5 und nach Etage 100 noch härter. Akku und Tipps bleiben, jede 10. Etage gibt Ladung oder einen Tipp. Eine Tabelle zeigt vorher, ab welcher Etage welche Stufe, welches Raster und wie viel Vorausdenken kommt, und markiert die eigene Bestmarke.</li>
      <li><b>Rangliste</b> über Google Play Games, mit Freunden oder allen. Nach jeder Etage steht der eigene Platz da, im Rätsel sogar live: wie viele Etagen bis zum nächsten Platz fehlen. Ohne Anmeldung zählt einfach die eigene Bestmarke.</li>
    </ul>

    <h2>Die {len(regular)} Roboter</h2>
    <p>Fast jeder Roboter bringt einen Hinweis, eine Zusatzregel, ein Ereignis oder eine Fähigkeit mit, jeder mit einem kurzen Probespiel. Die ersten sechs kommen mit den Siegen, alle anderen schaltet frei, was man gespielt hat. Jeder Roboter hat seine eigene Ansicht: Farben und ein leises Motiv im Hintergrund, auf der Karte und in seinen Rätseln.</p>
    <ul class="babel-bots">
{bot_items}
    </ul>

    <h2>Geheim-Roboter</h2>
    <p>Dazu kommen fünf Geheim-Roboter, zusammen sind es {len(bots)}. Bis sie frei sind, bleiben sie verborgen. Wer einen spielt, bekommt sein Thema mit Farben und Gästen im Rätsel und einmal je Run eine eigene Fähigkeit.</p>
    <ul class="babel-bots">
{secret_items}
    </ul>

    <h2>Werkstatt und BABEL</h2>
    <ul class="babel-list">
      <li><b>Meisterlack:</b> Gewinnt ein Roboter einen Run auf Stufe 5, bekommt er die Bernsteinglut, einen Lack in der Farbe des Spiels mit leuchtendem Schein. Jeder Roboter verdient seinen eigenen. Dazu LED-Lacke für einen Sieg ohne Tipp oder mit der letzten Ladung und der Einhornlack.</li>
      <li><b>Zwischen den Spielen:</b> Sind mehrere BABEL-Spiele auf demselben Gerät, wandern Meisterlacke und freigeschaltete Geheim-Roboter hin und her. Ohne Konto und ohne Internet. Wer in jedem BABEL-Spiel einen Meisterlack hat, bekommt die BABEL-Glut.</li>
      <li><b>BABEL:</b> Ein kurzes Intro stellt beim ersten Start den alten Tower-PC vor. Die Run-Karte zeigt auf einem kleinen Lageplan, wo man gerade klettert, und den Fortschritt der anderen BABEL-Spiele. Das Archiv zeigt den ganzen PC mit den Wohnorten aller Roboter.</li>
    </ul>

    <h2>Erinnerungen und Archiv</h2>
    <ul class="babel-list">
      <li><b>{memories} Erinnerungen:</b> Der Hauptrechner ist das Gedächtnis des PCs. Jeder gelöste Sektor bringt eine Erinnerung des Roboters zurück, von dem er stammt, drei je Roboter. Roboter mit offenen Erinnerungen kommen dort zuerst dran.</li>
      <li><b>{awards} Errungenschaften</b> im Spiel, jede mit einem eigenen Abzeichen im Pixelstil der Roboter, Reihen in Bronze, Silber und Gold. Wer mag, sammelt sie zusätzlich bei Google Play Games.</li>
      <li><b>Üben</b> in 6×6 und 8×8, auch mit mehreren Robotern zugleich, ein Verlauf aller Runs und eine Statistik über alles Gespielte.</li>
      <li>Deutsch und Englisch. Musik im 8-Bit-Stil: ein ruhiger Leerlauf in den Menüs, im Run ein eigenes Stück, im Hauptrechner noch eine Spur mehr. Alles abschaltbar, und nichts im Spiel braucht den Ton.</li>
    </ul>
"""


# ── Bots & Buddies ───────────────────────────────────────────────────────────
## Seit 08.12.2026 ein Rundenkampf (Bots-and-Buddies/docs/KONZEPT-Crew.md). Bilder aus dessen Store-Paket.
BB_SHOTS = [("01", "Du wählst jeden Zug"), ("02", "Kurzschluss im Kabelsalat"), ("03", "Team wählen"), ("04", "Items finden"),
            ("05", "Wähle deinen Weg"), ("06", "Endlos"), ("07", "Werkbank"), ("08", "Startseite")]
BB_TEAM = [  # Roboter, Rolle, Farbe, Fähigkeiten, Eigenheit, wie er ins Team kommt
    ("BYTE", "Nahkampf", "3DFF7A", "Lötschlag · Stromstoß · Lötkolben", "Repariert sich jede Runde ein wenig.", "von Anfang an dabei"),
    ("GATE", "Schutz", "FFD34D", "Rammen · Sperre · Wegschieben", "Dickes Gehäuse, zieht Angriffe auf sich.", "3 Firewalls besiegen (oder nach 2 Siegen wählen)"),
    ("PATCH", "Medi", "5C8DFF", "Tackern · Flicken · Isolierband", "Flicken gibt dazu einen Schild.", "3 Kämpfe ohne Ausfall (oder nach 2 Siegen wählen)"),
    ("OKTA", "Fernkampf", "FF9E2C", "Bitschuss · Oktett-Salve · Zielbit", "Die Salve wird stärker, je mehr Gegner stehen.", "den Bluescreen besiegen"),
    ("LOOP", "Technik", "7CFFB0", "Kühlspritzer · Wiederholen · Zurückspulen", "Früh dran, lässt Freunde nochmal ran.", "3 Kämpfe im Kabelsalat gewinnen"),
    ("LILY", "Medi", "FF8FC7", "Tackern · Flicken · Blütenstaub", "Zweite Blüte: einmal je Run bleibt der Erste, der ausfallen würde, mit 1 Leben stehen.", "geheim: drei Blüten auf der Startseite"),
    ("UNI", "Gast", "FF9EDB", "wie BYTE · Regenbogen", "Einmal je Run heilt der Regenbogen alle.", "Gast aus Bits &amp; Bolts"),
    ("REX", "Gast", "9CC46E", "wie BYTE · Stampfen", "Einmal je Run trifft Stampfen alle Gegner hart.", "Gast aus Amps &amp; Arcs"),
    ("LUNA", "Gast", "E0A84A", "wie BYTE · Bellen", "Einmal je Run macht Bellen alle Gegner Offen.", "Gast aus Echoes &amp; Encores"),
    ("DUO", "Gast", "EDE24A", "wie BYTE · Schwarm", "Einmal je Run sticht der Schwarm dreimal.", "Gast aus Lines &amp; Loads"),
]
BB_LAYERS = [  # Ebene, Farbe, Neues, Gegner, Boss
    ("Schraubenhalde", "C9D3DC", "Nass, Heiß, Offen", ["bug", "drone", "worm", "turret"], ("boss", "Bluescreen", "Friert den Schnellsten ein, flackert über alle, ruft ab halbem Leben Bugs.")),
    ("Kabelsalat", "FF9A3D", "Rückschlag: Wer im Nahkampf trifft, bekommt selbst etwas ab", ["bug", "spark", "drone", "worm"], ("short", "Kurzschluss", "Funkenflug auf alle, dann Doppelschlag.")),
    ("Lüftergrund", "4DE8FF", "Vereist: später dran, Heiß taut auf", ["frost", "drone", "spark", "turret"], ("chiller", "Kältekern", "Kältewelle auf alle, Eiszapfen auf den Schwächsten, dann ein Schild.")),
    ("Netzteil", "FF5252", "Heiß auf alle", ["heat", "spark", "frost", "worm"], ("trafo", "Brummtrafo", "Brummt alle heiß, ab halbem Leben Überlast.")),
]
BB_FOE_NAMES = {"bug": "Bug", "drone": "Spam-Drohne", "worm": "Rostwurm", "turret": "Firewall", "spark": "Wackelkontakt",
                "frost": "Frostbug", "heat": "Überhitzer"}


def copy_bb_images():
    """Bildschirmfotos aus dem Store-Paket von Bots & Buddies daneben, verkleinert."""
    src = os.path.join(OUT, "..", "Bots-and-Buddies", "store", "de", "screenshots")
    if os.path.isdir(src):
        from PIL import Image
        for key, _ in BB_SHOTS:
            p = os.path.join(src, key + ".png")
            if os.path.exists(p):
                Image.open(p).convert("RGB").resize((360, 720), Image.LANCZOS).save(os.path.join(IMG, "bb_" + key + ".jpg"), quality=82)


def bots_and_buddies():
    copy_bb_images()
    shots = "\n".join(f'        <figure><img src="../img/bb_{k}.jpg" alt="{t}" width="180" height="360" loading="lazy"><figcaption>{t}</figcaption></figure>'
                       for k, t in BB_SHOTS)
    team = "\n".join(
        f'        <li class="babel-bot" style="--bc:#{c}">{bot_img(b)}<div><b>{b}</b> <span class="babel-tag">{r}</span>'
        f'<p>{sk}. {t}</p><small>{how}</small></div></li>' for b, r, c, sk, t, how in BB_TEAM)
    layers = ""
    for name, col, new, foes, boss in BB_LAYERS:
        items = "".join(
            f'<li class="babel-foe" style="--bc:#{col}"><img class="pix" src="../img/foes/{k}.png" alt="" width="48" height="48" loading="lazy"><div><b>{BB_FOE_NAMES[k]}</b></div></li>'
            for k in foes)
        items += (f'<li class="babel-foe" style="--bc:#{col}"><img class="pix" src="../img/foes/{boss[0]}.png" alt="" width="48" height="48" loading="lazy">'
                  f'<div><b>{boss[1]}</b> <span class="babel-tag">Boss</span><p>{boss[2]}</p></div></li>')
        layers += f"""
    <h3 style="color:#{col}">{name}</h3>
    <p>Neu: {new}.</p>
    <ul class="babel-bots babel-foes">{items}</ul>
"""
    return f"""
    <h2>Bilder</h2>
    <div class="babel-shots">
{shots}
    </div>

    <h2>Ein Run</h2>
    <ul class="babel-list">
      <li><b>Rundenkampf mit offenen Karten:</b> Die Gegner zeigen vorher, was sie vorhaben. Fähigkeit antippen, dann zeigt jedes mögliche Ziel die Wirkung, zum Beispiel „−7, wird Offen“. Im Kampf gibt es keinen Zufall.</li>
      <li><b>Team</b> aus bis zu drei Robotern in vorderer und hinterer Reihe, eine Tempo-Leiste zeigt, wer wann dran ist. Jeder hat einen Grundangriff und zwei Fähigkeiten mit Abklingzeit.</li>
      <li><b>Zustände</b> spielen zusammen: Nass und Strom, Heiß und Wasser, Offen für den nächsten Treffer, Vereist und Hitze.</li>
      <li><b>Zwölf Kämpfe</b> in vier Ebenen, jede mit einem Boss. Vor jedem Kampf wählt man den Weg: Hauptschacht, Elite mit besserer Beute oder Wartungsgang mit Heilung.</li>
      <li><b>Items:</b> zwölf für Werkzeug, Gehäuse und Chip in vier Seltenheiten. Sie bleiben im Lager, auch nach einer Niederlage, und zwei gleiche verschmelzen an der Werkbank.</li>
      <li>Gespeichert wird nach jeder Aktion, ein Run geht genau dort weiter.</li>
    </ul>

    <h2>Die vier Ebenen</h2>
    <p>Keine Feinde mit Absicht, sondern Getier, das im Schacht wuchert, wo kein Roboter wohnt. Jede Ebene bringt eine neue Regel.</p>
{layers}
    <h2>Das Team</h2>
    <p>BYTE ist von Anfang an da. Die anderen kommen über Aufgaben, die man anpinnen kann, die Gäste über die anderen B.A.B.E.L.-Spiele auf dem Gerät.</p>
    <ul class="babel-bots">
{team}
    </ul>

    <h2>Sechs Stufen und Endlos</h2>
    {table(["Stufe", "Was sich ändert"], [
        ["0", "Schwächere Gegner, Items höchstens episch"],
        ["1", "Normal"],
        ["2", "Gegner zäher und stärker, ab jetzt legendäre Items"],
        ["3–4", "Noch zäher und stärker"],
        ["5", "Die härteste Stufe. Ein Sieg bringt dem ganzen Team die Grünglut"],
    ])}
    <p><b>Endlos</b> ist frei nach dem ersten Sieg: Kampf um Kampf ohne Items, jeder dritte ein Boss, alle zwölf Kämpfe eine Stufe härter. Es zählen die gewonnenen Kämpfe.</p>

    <h2>Dazu</h2>
    <ul class="babel-list">
      <li><b>22 Errungenschaften</b> und am Ende jedes Runs das nächste Ziel.</li>
      <li>Ein Archiv mit Robotern, Gegnern und Items, Verlauf und Statistik.</li>
      <li>Die Werkstatt mit Lackierungen, auch aus den anderen B.A.B.E.L.-Spielen.</li>
    </ul>
"""


# ── Amps & Arcs ──────────────────────────────────────────────────────────────
## Neu gebaut seit 0.30 (28.12.2026). Roboter, Gegner, Stufen und Karten kommen aus aa_daten.json (siehe aa_neu.py).
AA_SHOTS = ["Tower Defense mit kleinen Robotern", "Bauen auf Sechsecken", "Die Welle läuft", "Karte 2: Netzwerkkarte",
            "Karte 3: Grafikkarte", "BIOS: Vorteil gegen Nachteil", "13 Roboter", "Lacke und Glows"]
AA_FAM = [("wacht", "Türme", "FF5252"), ("werk", "Werke", "FFB000"), ("netz", "Netze", "4DE8FF"), ("sperre", "Sperren", "B8BEC6")]


def _aa_bot(b, r, note):
    col = SECRET_COLORS.get(b) or COLORS.get(b, "9AA5A0")
    return (f'        <li class="babel-bot" style="--bc:#{col}">{bot_img(b)}<div><b>{b}</b> <span class="babel-tag">{r["stil"]}</span>'
            f'<p>{r["text"]}. Fähigkeit „{r["faehigkeit"]}“: {r["f_text"]}.</p><small>{note}</small></div></li>')


def _aa_foe(typ, g, text, col, label=""):
    tag = f' <span class="babel-tag">{label}</span>' if label else ""
    return (f'<li class="babel-foe" style="--bc:#{col}"><img class="pix" src="../img/aa_noise/{typ}.png" alt="" loading="lazy">'
            f'<div><b>{g["name"]}</b>{tag}<p>{text}</p></div></li>')


def amps_and_arcs():
    import aa_neu
    d = aa_neu.load()
    shots = "\n".join(f'        <figure><img src="../img/aa_{i + 1:02d}.jpg" alt="{t}" width="180" height="360" loading="lazy"><figcaption>{t}</figcaption></figure>'
                      for i, t in enumerate(AA_SHOTS))
    bots = d["roboter"]
    free = "\n".join(_aa_bot(b, r, "Von Anfang an frei.") for b, r in bots.items() if r["frei"][0] == "")
    earn = "\n".join(_aa_bot(b, r, "Frei: " + r["frei"][2]) for b, r in bots.items() if r["frei"][0] != "")
    normal, elite, boss = "", "", ""
    for typ, g in d["gegner"].items():
        text = d["gegner_text"].get(typ, "")
        if typ == "rauschen_h" or not text:
            continue
        if g.get("boss"):
            boss += _aa_foe(typ, g, text, "B46CFF", "Welle 10" if typ == "blaeh" else "Welle 20")
        elif g.get("elite"):
            elite += _aa_foe(typ, g, text.removeprefix("Elite. "), "FFD24D", "Elite")
        else:
            normal += _aa_foe(typ, g, text, "E05CC8")
    fams = "\n".join(f'      <li><b style="color:#{c}">{name}:</b> ' + ", ".join(g["name"] for g in d["gebaeude"].values() if g["fam"] == fam) + ".</li>"
                     for fam, name, c in AA_FAM)
    stufen = table(["Stufe", "Name", "Was dazukommt"], [[str(i), s["name"], s["regel"]] for i, s in enumerate(d["stufen"])])
    return f"""
    <p>Amps &amp; Arcs ist seit Dezember 2026 ein neues Spiel. Diese Seite zeigt die neue Fassung, sie ist noch nicht im Store.</p>

    <h2>Bilder</h2>
    <div class="babel-shots">
{shots}
    </div>

    <h2>Ein Run im Detail</h2>
    <ul class="babel-list">
      <li><b>Das Brett:</b> eine Steckkarte aus Sechsecken. Über bis zu drei Kupferbahnen laufen Störungen zum Kern in der Mitte. Kommt eine durch, verliert der Kern Leben.</li>
      <li><b>Bauen:</b> Karten aus dem Laden auf ein freies Feld ziehen. Das Spiel zeigt vorher, was das Gebäude dort bringt. Ausbauen geht bis Stufe III, drei Türme dürfen auf Stufe IV.</li>
      <li><b>Nachbarn zählen:</b> Netze verstärken, was neben ihnen steht. Drei Gleiche nebeneinander werden ein Viertel und geben einen Bonus.</li>
      <li><b>Die Welle</b> läuft von selbst. Du kannst zusehen, das Tempo ändern, Ziele umstellen und die Fähigkeit deines Roboters einsetzen.</li>
      <li><b>20 Wellen.</b> Jeder Abschnitt hat ein Thema, die Reihenfolge wechselt: Panzer, Luft oder Schwarm. In Welle 10 und 20 kommt ein Boss, am Ende einer von zweien.</li>
      <li><b>Danach endlos,</b> so weit du kommst.</li>
    </ul>

    <h2>{len(d["gebaeude"])} Gebäude in vier Familien</h2>
    <ul class="babel-list">
{fams}
    </ul>

    <h2>Drei Steckkarten</h2>
    <ul class="babel-list">
      <li><b>Soundkarte:</b> zwei lange Schlangen, die dritte Spur kommt spät dazu. Hier fängst du an.</li>
      <li><b>Netzwerkkarte:</b> Die Spuren laufen kurz vor dem Kern zusammen, die Störungen kommen in Paketen. Frei, sobald du Welle 10 erreicht hast.</li>
      <li><b>Grafikkarte:</b> Löcher im Brett und ein Lüfter, der Flieger schneller macht. Frei mit einem Sieg auf der Netzwerkkarte.</li>
    </ul>

    <h2>Abmachungen und Chips</h2>
    <p>Alle paar Wellen meldet sich das BIOS mit drei Abmachungen: ein Vorteil, ein Nachteil, fünf Wellen lang. Dazu sammelst du Chips, die bis zum Ende des Runs wirken. Es gibt {d["bios"]} Abmachungen und {d["chips"]} Chips.</p>

    <h2>Die {len(bots)} Roboter</h2>
    <p>Du wählst einen Roboter für den ganzen Run. Er bringt einen Vorteil, eine Fähigkeit und einen ersten Bauplan mit.</p>
    <ul class="babel-bots">
{free}
{earn}
    </ul>

    <h2>Die Störungen</h2>
    <ul class="babel-bots">{normal}</ul>
    <h3>Eliten</h3>
    <ul class="babel-bots">{elite}</ul>
    <h3>Bosse</h3>
    <ul class="babel-bots">{boss}</ul>

    <h2>Sechs Stufen</h2>
    <p>Wie in Bits &amp; Bolts: Ein Sieg auf einer Stufe öffnet die nächste. Alles aus den Stufen davor bleibt.</p>
    {stufen}

    <h2>Dazu</h2>
    <ul class="babel-list">
      <li><b>{d["erfolge"]} Errungenschaften,</b> viele schalten neue Abmachungen und Chips frei.</li>
      <li><b>Archiv, Verlauf und Statistik.</b> Gebäude und Störungen erscheinen im Archiv, sobald du sie gesehen hast.</li>
      <li><b>Lacke und Glows</b> gelten in allen B.A.B.E.L.-Spielen auf deinem Gerät. Jeder Run bringt Rohstoffe für die BABEL Werkstatt.</li>
      <li><b>Wer das alte Amps &amp; Arcs gespielt hat,</b> behält Sprache, Lacke, Glows und passende Errungenschaften.</li>
      <li>Alles ist ohne Ton zu verstehen. Deutsch und Englisch.</li>
    </ul>
"""


# ── Lines & Loads ────────────────────────────────────────────────────────────
## Das Werk (28.12.2026). Bilder aus Lines-and-Loads/store/de/screenshots, Stand der Ziele aus core/werk/kampagne.gd
LL_SHOTS = ["Kleine Roboter, dein Programm", "Programmieren mit Bausteinen", "LOOP erklärt die Schleife", "Im CD-Laufwerk",
            "Im Diskettenlaufwerk", "Vor der Frontblende", "Herausforderungen", "Startseite"]
LL_BOTS = [("BYTE", "Reihenfolge", "Eine Zeile nach der anderen, unten angekommen wieder von vorn."),
           ("LOOP", "Schleifen", "Zweimal abbauen, dann erst loslaufen. Das spart Wege."),
           ("GATE", "Bedingungen", "Nur laden, wenn der Akku leer wird. Erst schauen, dann laufen."),
           ("OKTA", "Zettel", "Ein Bit merkt sich eine Zahl, eine Sorte oder einen Ort."),
           ("PATCH", "Eigene Bausteine", "Einmal bauen, überall benutzen. Eine Änderung gilt für alle."),
           ("ASKI", "Listen", "Aufträge von oben nach unten abarbeiten."),
           ("MORSE", "Signale", "Ein Bit läutet, ein anderes kommt.")]


def lines_and_loads():
    src = os.path.join(OUT, "..", "Lines-and-Loads", "store", "de", "screenshots")
    if os.path.isdir(src):
        from PIL import Image
        for i in range(len(LL_SHOTS)):
            Image.open(os.path.join(src, f"{i + 1:02d}.png")).convert("RGB").resize((360, 720), Image.LANCZOS).save(
                os.path.join(IMG, f"ll_{i + 1:02d}.jpg"), quality=82)
    shots = "\n".join(f'        <figure><img src="../img/ll_{i + 1:02d}.jpg" alt="{t}" width="180" height="360" loading="lazy"><figcaption>{t}</figcaption></figure>'
                      for i, t in enumerate(LL_SHOTS))
    bots = "\n".join(f'        <li class="babel-bot" style="--bc:#{COLORS.get(b, "9AA5A0")}">{bot_img(b)}<div><b>{b}</b> <span class="babel-tag">{was}</span><p>{text}</p></div></li>'
                     for b, was, text in LL_BOTS)
    wege = table(["Abschnitt", "Ziele", "Was du dort lernst"], [
        ["Festplatte", "8", "Reihenfolge, Schleifen, erste Bedingungen"],
        ["CD-Laufwerk", "9", "Über die Werkstatt Bescheid wissen: Ist die Maschine voll? Fehlt etwas?"],
        ["Diskettenlaufwerk", "7", "Zettel und eigene Bausteine, ein Programm für viele Bits"],
        ["Frontblende", "8", "Listen, Signale und Bits, die Bits bauen"]])
    return f"""
    <h2>Bilder</h2>
    <div class="babel-shots">
{shots}
    </div>

    <h2>Vier Laufwerke, 32 Ziele</h2>
    {wege}
    <p>Manche Ziele haben eigene Regeln: höchstens zwei Lieferanten, bunt gemischte Ware oder nur kurze Programme.</p>

    <h2>Wer was erklärt</h2>
    <ul class="babel-bots">
{bots}
    </ul>

    <h2>Dazu</h2>
    <ul class="babel-list">
      <li><b>11 Herausforderungen.</b> Kleine Aufgaben zum Tüfteln: Geht es mit weniger Bausteinen, geht es schneller?</li>
      <li><b>Endlos-Aufträge.</b> Nach dem letzten Ziel will jedes Laufwerk immer schneller beliefert werden, mit Rekord.</li>
      <li><b>Schritt für Schritt testen</b> und sehen, warum ein Bit wartet.</li>
      <li><b>Programme weitergeben.</b> Als Text kopieren und bei jemand anderem einlegen.</li>
      <li>Alles ist ohne Ton zu verstehen. Bisher nur auf Deutsch.</li>
    </ul>
"""


EXTRA = {"bits-and-bolts": bits_and_bolts, "bots-and-buddies": bots_and_buddies, "amps-and-arcs": amps_and_arcs, "lines-and-loads": lines_and_loads}


def extra(slug):
    return EXTRA[slug]() if slug in EXTRA else ""
