"""Seite babel/roboter/: alle Roboter, Lacke und Glows zum Ausprobieren. Ohne Skript, nur CSS.

Versteckte Auswahlknöpfe (Roboter, Lack, Glow) stehen vor dem Inhalt. Über Geschwister-Regeln setzen sie Variablen:
--x wählt den Roboter in den Atlanten; die Bilder setzen Regeln hier in der Seite (url() in einer Variable
würde relativ zu style.css aufgelöst). Die Bilder schreibt
Bits-and-Bolts/tools/lack_art.py (site), die Arten der Glows (Pulsieren, Flackern, Funken …) macht CSS.
"""
import os
import shutil
import sys

from archiv_data import ORDER

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IMG = os.path.join(OUT, "babel", "img")
BNB = os.path.join(OUT, "..", "Bits-and-Bolts")

# Zuhause im PC und Form, wie in Bits-and-Bolts/core/babel.gd (HOME) und docs/BABEL.md
HOME = {"ASKI": "Festplatte", "BYTE": "Arbeitsspeicher", "CHROMA": "Grafikkarte", "DAEMON": "Netzteil", "ERROR": "Netzteil",
        "GATE": "Chipsatz", "GLITCH": "Kabelsalat", "HEXA": "Arbeitsspeicher", "LOOP": "Knopfzelle", "MIRA": "Festplatte",
        "MORSE": "Anschlüsse", "NIBBLE": "Arbeitsspeicher", "NULL": "Lüftergrund", "OKTA": "Arbeitsspeicher",
        "PARI": "Arbeitsspeicher", "PATCH": "Kabelsalat", "PIXA": "Grafikkarte", "QUBIT": "Knopfzelle", "ROOT": "Netzteil",
        "SHIFT": "Chipsatz", "VIRUS": "Lüftergrund", "XOR": "Chipsatz"}
FORM = {"BYTE": "Grüner Kastenroboter mit Antenne, der Allrounder", "OKTA": "Orange Krake mit acht Armen",
        "GATE": "Gelbes UND-Gatter auf Beinen, ein Türsteher", "NULL": "Graues Gespenst mit durchgestrichener Null",
        "HEXA": "Cyanfarben, zwei Antennen, Tasten und Raupen", "PARI": "Türkis, Schachbrett auf der Brust",
        "ASKI": "Weißes Terminal mit großem A, die Tastatur vorn", "QUBIT": "Eisblaue Kugel mit Orbit-Ring",
        "CHROMA": "Weiß-blau, drei Antennen in Rot, Grün und Blau", "NIBBLE": "Limettengrün, oben rechts angebissen",
        "GLITCH": "Violett, verschiedene Augen, verrutschte Bildzeilen", "PATCH": "Blau mit Pflastern, flickt alles",
        "LOOP": "Grüne Kugel in einem Metallring", "XOR": "Orange-rot, ein Auge ein X, die Arme hoch",
        "MIRA": "Lila, Spiegelvisier wie ein Astronautenhelm", "PIXA": "Pinker Monitorkopf auf einem Rollenfuß",
        "SHIFT": "Hellblau, Pfeile auf der Brust, drei Rollen", "ROOT": "Grün mit goldener Krone, der Chef",
        "VIRUS": "Giftgrüne Stachelkugel mit Zyklopenauge", "ERROR": "Rotes Warndreieck mit Augen und „!“",
        "DAEMON": "Lila Teufelchen mit Hörnern, Flügeln und Schweif", "MORSE": "Sandfarben, Funkantenne, Morsezeichen"}
SECRET = [("UNI", "uni", "Bits &amp; Bolts", "Einhorn"), ("REX", "rex", "Amps &amp; Arcs", "Dino"),
          ("ARA", "ara", "Echoes &amp; Encores", "Papagei"), ("DUO", "duo", "Lines &amp; Loads", "zwei Hummeln"),
          ("LILY", "lily", "Bots &amp; Buddies", "Blumenfee")]

# Spiele in der Reihenfolge von B.A.B.E.L.
SPIELE = [("bb", "Bots &amp; Buddies", "#3dff7a"), ("aa", "Amps &amp; Arcs", "#ff5252"), ("bnb", "Bits &amp; Bolts", "#ffb000"),
          ("ee", "Echoes &amp; Encores", "#ff5cf0"), ("ll", "Lines &amp; Loads", "#4de8ff")]
BESUCH = "Kommt als Besucher mit Aufträgen."
FEHLT = "Ist hier noch nicht dabei."
OHNE = "Hat noch kein Rätsel und bleibt gesperrt."
# Was jeder Roboter heute in den Spielen tut: bb, aa, bnb, ee, ll
ROLES = {
    "BYTE": ["Werte 3/3/3/3, heilt 2 je Zug.", "Der Allrounder mit Grundwerten.", "Die Grundregel ohne Zusatz.",
             "Rätsel „Nullen &amp; Einsen“, +2 Tipps.", "Alles läuft 8 % schneller."],
    "OKTA": ["Rundumschlag: trifft alle Gegner.", "8 statt 6 Werkzeugplätze.", "Hinweise als Oktalzahlen.",
             "Rätsel „Futoshiki“, der erste Fehler je Etage kostet nichts.", BESUCH],
    "GATE": ["Tank: zieht Angriffe auf sich, Panzerung +2.", "Nur Nahkampf, Schutz wird zu Schaden.",
             "Zeichen = und × zwischen den Zellen.", "Rätsel „Bauteile“, der erste Fehler je Etage kostet nichts.",
             "Maschinen arbeiten 15 % schneller."],
    "NULL": ["20 % Ausweichen.", "Nur Nahkampf, seine Aura wächst mit dem Akku („Nullfeld“).",
             "Zeigt, wo die erste 0 einer Linie steht.", "Rätsel „Kakurasu“, +1 Ladung.", "Schächte arbeiten 30 % schneller."],
    "HEXA": ["+20 % Volltreffer.", "Jeder 8. Treffer zählt dreifach („Hexschuss“).", "Hinweise als Hexzahlen.",
             "Rätsel „Sterne“, +2 Tipps.", BESUCH],
    "PARI": ["Stromdieb: holt sich 30 % des Schadens zurück.", "Je 4 Funken +1 % Schaden, die Werkbank kostet 20 % mehr.",
             "Blöcke mit gleich vielen Nullen und Einsen.", "Rätsel „Zahlenpaare“.", BESUCH],
    "ASKI": ["+30 % Schrauben fürs Team.", "Bauteile wirken doppelt, die Werkbank zeigt nur 3 Angebote.",
             "Hinweise als ASCII-Zeichen.", "Rätsel „Nonogramm“, Belohnungen doppelt.", "Jede Schicht dauert 30 s länger."],
    "QUBIT": ["30 % Ausweichen.", "Updates werden zufällig eine Güte besser oder schlechter.", "Verschränkte Paare.",
              "Rätsel „Licht an“, +1 Ladung.", BESUCH],
    "CHROMA": ["+50 % Erfahrung fürs Team.", "Wechselt jeden Takt zwischen Fern- und Nahkampf („Prisma“).",
               "Farbbalken als Hinweise.", OHNE, BESUCH],
    "NIBBLE": ["Stromdieb 20 %, +15 % Schrauben.", "Nur 4 Werkzeugplätze, dafür zählen die Werkzeuge doppelt.",
               "Summen-Rahmen über 4 Zellen.", "Rätsel „Nurikabe“, der erste Fehler je Etage kostet nichts.", BESUCH],
    "GLITCH": ["Glaskanone, +30 % Volltreffer.", "Springt bei einem Treffer an eine freie Stelle.",
               "Zwei Pixelmuster, nur eines stimmt.", "Rätsel „Hitori“, +2 Tipps.", BESUCH],
    "PATCH": ["Schild: blockt 2 Treffer.", "Ladeperlen zählen doppelt, Zerlegen bringt den vollen Preis.",
              "Der erste Kurzschluss je Rätsel kostet nichts.", "Rätsel „Flicken“, Belohnungen doppelt.",
              "Zeigt die Anleitung im ersten Run, Bänder 30 % schneller."],
    "LOOP": ["+20 % Tempo.", "Jeder 4. Einsatz wiederholt sich.", "Das Raster hat keinen Rand und läuft an den Seiten weiter.",
             "Rätsel „Stromkreis“, +1 Ladung.", BESUCH],
    "XOR": ["Scharfschütze: zielt auf die hintere Reihe.", "Nur die stärkste Bauart zählt, dafür eine Stufe mehr.",
            "Zählt die Unterschiede zwischen Nachbarlinien.", OHNE, "Aufrüster arbeiten 40 % schneller."],
    "MIRA": ["Stacheln 3: wirft Schaden zurück.", "Schüsse gehen gespiegelt auch nach hinten, mit halbem Schaden.",
             "Verbindet Linien, die Spiegelbilder sind.", OHNE, "Die Lötstation baut jedes 4. Teil doppelt."],
    "PIXA": ["Heilt 3 je Zug.", "Geschosse teilen sich beim Treffer.", "Pixelblöcke an Zeilen und Spalten.",
             "Rätsel „Lieferwege“, Belohnungen doppelt.", BESUCH],
    "SHIFT": ["Ist als Erster dran, 10 % Ausweichen.", "In Fahrt +50 % Schaden, im Stand −25 %.",
              "Nachbarlinien sind um eine Stelle verschoben.", "Rätsel „Rohre“, der erste Fehler je Etage kostet nichts.",
              "Schredder arbeiten 30 % schneller."],
    "ROOT": ["Panzerung +2.", "Wächst mit jedem Update („Wurzelbeben“).", "Keine drei Gleichen auf den Diagonalen.",
             "Rätsel „Zelte“.", BESUCH],
    "VIRUS": ["Getroffene rosten: 2 Schaden je Zug.", "Steckt an, aber das Rauschen kommt 10 % schneller.",
              "Ereignis: Ansteckung nach einem Kurzschluss.", OHNE, FEHLT],
    "ERROR": ["Stacheln 2, +10 % Volltreffer.", "Unter halbem Akku +50 % Schaden („Absturz“).",
              "Ereignis: Eine Vorgabe ist falsch.", "Rätsel „Minen“, +1 Ladung.", FEHLT],
    "DAEMON": ["Ist als Erster dran, Stromdieb 15 %.", "2 Hilfsprozesse, später mehr („Hintergrunddienst“).",
               "Ereignis „Eile“: Aufträge mit Frist.", OHNE, FEHLT],
    "MORSE": ["Zielt nach hinten, +25 % Erfahrung fürs Team.", "Abwechselnd kurz (60 %) und lang (160 %).",
              "Ereignis „Nebel“.", OHNE, BESUCH],
}
# Beschlossene Änderungen (docs/BABEL.md, 04.12.2026), noch nicht in den Spielen: Spiel -> neue Rolle
PLAN = {
    "OKTA": {"ee": "Rätsel „Minen“ (jede Zahl zählt 8 Nachbarn).", "ll": "Wird spielbar."},
    "GATE": {"ee": "+1 Ladung.", "ll": "Filter und Weichen arbeiten schneller."},
    "PATCH": {"ee": "Der erste Fehler je Etage kostet nichts.", "ll": "Abriss gibt alles zurück."},
    "LOOP": {"bb": "Jeder 3. Angriff wird wiederholt."},
    "HEXA": {"aa": "Jeder 16. Treffer zählt fünffach."},
    "ASKI": {"ee": "Rätsel „Lieferwege“."},
    "PIXA": {"ee": "Rätsel „Nonogramm“.", "bb": "Blendet: Gegner verfehlen ihn zu 15 %."},
    "CHROMA": {"bb": "Wechselt jede Runde die Farbe: Rot Angriff, Grün Abwehr, Blau Tempo.", "ee": "Neues Rätsel „Fillomino“."},
    "PARI": {"bb": "Nimmt die Hälfte des Schadens eines Teamkollegen."},
    "MIRA": {"ee": "Neues Rätsel „Spiegellabyrinth“."},
    "SHIFT": {"ll": "Bänder arbeiten 30 % schneller."},
    "XOR": {"ee": "Neues Rätsel „Unterschiede“."},
    "GLITCH": {"bb": "Sein Schaden schwankt zufällig zwischen 50 und 200 %.", "ee": "Rätsel „Futoshiki“."},
    "ROOT": {"bb": "„Admin“: das ganze Team +10 % Angriff."},
    "VIRUS": {"ee": "Neues Rätsel „Ansteckung“.", "ll": BESUCH},
    "ERROR": {"ee": "Rätsel „Hitori“.", "ll": BESUCH, "bb": "Unter halber Energie +50 % Schaden."},
    "DAEMON": {"bb": "Ein Hilfsprozess greift jede Runde mit an.", "ee": "Neues Rätsel „Wolkenkratzer“.", "ll": BESUCH},
    "MORSE": {"bb": "Angriffe abwechselnd kurz (60 %) und lang (160 %).", "ee": "Neues Rätsel „Strichcode“."},
}
# Eigene Aktion beim Antippen auf der Startseite (wie home_crew.gd in Bits & Bolts)
SIGN = {"OKTA": "wackelt mit den Armen", "HEXA": "dreht sich einmal", "ASKI": "wird platt und schnellt hoch",
        "CHROMA": "wechselt Rot, Grün, Blau", "MIRA": "spiegelt sich", "SHIFT": "rutscht zur Seite", "LOOP": "dreht sich rückwärts",
        "GLITCH": "zuckt und flackert", "NULL": "wird fast unsichtbar", "PATCH": "duckt sich", "NIBBLE": "beißt zu",
        "QUBIT": "blinkt zwischen zwei Orten", "ROOT": "springt und landet hart", "VIRUS": "bläht sich auf",
        "ERROR": "blinkt rot und wackelt", "DAEMON": "wird dunkel", "MORSE": "funkt kurz-kurz-kurz"}

# Geheim-Roboter: Aussehen, Spiel (Kürzel wie SPIELE), Errungenschaft, eigene Rolle dort
SECRET_INFO = {
    "UNI": ("Einhorn von der Seite, Regenbogenmähne und goldenes Horn", "bnb",
            "einen Sieg auf Stufe 5 ohne Kurzschluss", "Behält seine eigene Regel, den Joker."),
    "REX": ("Grüner Dino mit Rückenzacken und Bildschirm auf der Brust", "aa",
            "einen Sieg auf Stufe 5", "Behält seine eigenen Werte."),
    "ARA": ("Scharlachroter Papagei mit blau-gelben Flügeln, sitzt auf einer Stange", "ee",
            "einen Lauf auf Stufe 5 ohne einen einzigen Fehler", "Plappert nach wie ein Echo. Seine Rolle kommt noch."),
    "DUO": ("Zwei Hummeln, die zusammen einen Roboter bilden", "ll",
            "einen gewonnenen Run auf Stufe 5", "Seine Rolle kommt noch."),
    "LILY": ("Zierliche Blumenfee mit Blütenflügeln und kleiner Sternlilie", "bb",
             "einen Sieg auf Stufe 5, ohne dass ein Roboter ausfällt", "Ihre Rolle kommt noch."),
}
ALL = ORDER + [s[0] for s in SECRET]
# Rückansichten gibt es in Amps & Arcs nur für diese Geheimen
BACK_SECRET = {"UNI", "REX"}
TAPS = 7

BB, AA, BUB, LL, EE = "Bits &amp; Bolts", "Amps &amp; Arcs", "Bots &amp; Buddies", "Lines &amp; Loads", "Echoes &amp; Encores"
STUFE5 = "Sieg auf Stufe 5 mit diesem Roboter in "
# (id, Name, wo man ihn bekommt)
LACKE = [("werk", "Werkslack", "Hat jeder Roboter von Anfang an."),
         ("bnb", "Bernsteinlack", STUFE5 + BB), ("aa", "Rotlack", STUFE5 + AA), ("bb", "Grünlack", STUFE5 + BUB),
         ("ll", "Blaulack", STUFE5 + LL), ("ee", "Pinklack", STUFE5 + EE),
         ("unicorn", "Einhornlack", "Kommt mit dem Geheim-Roboter UNI aus " + BB + "."),
         ("urzeit", "Urzeitlack", "Kommt mit dem Geheim-Roboter REX aus " + AA + "."),
         ("feder", "Federlack", "Kommt mit dem Geheim-Roboter ARA aus " + EE + "."),
         ("waben", "Wabenlack", "Kommt mit dem Geheim-Roboter DUO aus " + LL + "."),
         ("blueten", "Blütenlack", "Kommt mit dem Geheim-Roboter LILY aus " + BUB + "."),
         ("lights", "LED-Lack", "Errungenschaft in " + BB + ": ein Sieg ohne Tipp."),
         ("negative", "LED-Lack hell", "Errungenschaft in " + BB + ": ein Sieg mit nur noch einer Ladung."),
         ("chrom", "Chromlack", "Errungenschaft in " + AA + ": ein Sieg mit weniger als 10 % Akku."),
         ("schrott", "Schrottlack", "Errungenschaft in " + BUB + ": ein Sieg, in dem nur noch ein Roboter steht."),
         ("platine", "Platinenlack", "Errungenschaft in " + LL + ": 10 000 Teile geliefert."),
         ("noten", "Notenlack", "Errungenschaft in " + EE + ": ein Sieg ohne Tipp.")]
# (id, Name, Art, Farbe für Teilchen und Knopf, wo)
GLOWS = [("aus", "Ohne Glow", "", "transparent", "Einfach nur der Lack."),
         ("bnb", "Bernsteinglut", "ruhig", "#ffb000", STUFE5 + BB), ("aa", "Rotglut", "ruhig", "#ff5252", STUFE5 + AA),
         ("bb", "Grünglut", "ruhig", "#3dff7a", STUFE5 + BUB), ("ll", "Blauglut", "ruhig", "#4de8ff", STUFE5 + LL),
         ("ee", "Pinkglut", "ruhig", "#ff5cf0", STUFE5 + EE),
         ("regenbogen", "Regenbogen", "Regenbogen", "conic-gradient(#ff5252,#ffb000,#ffe14d,#3dff7a,#4de8ff,#b46cff,#ff5252)",
          "Kommt mit UNI aus " + BB + "."),
         ("lava", "Lavaglut", "flackernd", "#ff5a1e", "Kommt mit REX aus " + AA + "."),
         ("tropen", "Tropenschein", "pulsierend", "linear-gradient(135deg,#ff3b4e 33%,#3d7bff 33% 66%,#ffd33d 66%)",
          "Kommt mit ARA aus " + EE + "."),
         ("pollen", "Pollenfunken", "Funken", "#ffd33d", "Kommt mit DUO aus " + LL + "."),
         ("bluete", "Blütenhauch", "Blüten", "#ff9ec8", "Kommt mit LILY aus " + BUB + "."),
         ("funkenregen", "Funkenregen", "Regen", "#ffb000", "Errungenschaft in " + BB + ": ein Sieg ohne Kurzschluss."),
         ("blitz", "Blitzglut", "flackernd", "#bfe8ff", "Errungenschaft in " + AA + ": 10 000 Rauschen entstört."),
         ("team", "Teamglut", "pulsierend", "#3dff7a", "Errungenschaft in " + BUB + ": ein Sieg mit drei Robotern, die noch stehen."),
         ("loet", "Lötfunken", "Funken", "#ff8a2c", "Errungenschaft in " + LL + ": eine Schicht mit weniger als 10 Sekunden Rest."),
         ("klang", "Klangwelle", "pulsierend", "linear-gradient(135deg,#ff5cf0 50%,#b46cff 50%)",
          "Errungenschaft in " + EE + ": 10 Bretter ohne Fehler.")]
DEFAULT_GLOW = "bnb"
SPARKS = 10


def build_images():
    """Roboterbilder aus Bits & Bolts übernehmen, Atlanten für Lacke und Glows schreiben und die Rückansichten
    aus Amps & Arcs (Schritt a und b) als Atlanten zusammensetzen."""
    from PIL import Image
    sys.path.insert(0, os.path.join(BNB, "tools"))
    import lack_art
    for b in [b.lower() for b in ORDER]:
        shutil.copy(os.path.join(BNB, "assets", "robots", b + ".png"), os.path.join(IMG, "bots", b + ".png"))
    bots = [b.lower() for b in ALL]
    lab = os.path.join(IMG, "lab")
    lack_art.site(lab, bots)
    for _, key, _, _ in SECRET:
        lack_art.silhouette(key, os.path.join(lab, f"umriss_{key}.png"))
        src = os.path.join(BNB, "assets", "robots", key + ".png")
        if not os.path.exists(src):
            src = os.path.join(BNB, "assets", "robots", "planned", key + ".png")
        shutil.copy(src, os.path.join(lab, key + ".png"))
    amps = os.path.join(OUT, "..", "Amps-and-Arcs", "assets", "robots")
    for view in ("back_a", "back_b"):
        atlas = Image.new("RGBA", (40 * len(bots), 48), (0, 0, 0, 0))
        for i, b in enumerate(bots):
            src = os.path.join(amps, f"{b}_{view}.png")
            if os.path.exists(src):
                atlas.paste(Image.open(src).convert("RGBA"), (i * 40, 0))
        atlas.save(os.path.join(lab, f"{view}.png"), optimize=True)


# Animationen: (Klasse, Titel, wo im Spiel)
ANIMS = [("steh", "Steht und wippt", "Startseite aller Spiele: die Gruppe wippt sanft in einer Welle."),
         ("lauf", "Läuft hin und her", "Bits &amp; Bolts und Echoes unter dem Raster, Lines &amp; Loads durch die Halle. Er dreht sich in Laufrichtung."),
         ("hops", "Freut sich", "Hüpft bei einer gelösten Zeile oder einem Sieg."),
         ("schuett", "Schüttelt sich", "Bei einem Kurzschluss oder Fehler blinkt er rot und wackelt."),
         ("sig", "Seine eigene Aktion", "Antippen auf der Startseite."),
         ("hinten", "Von hinten", "Amps &amp; Arcs: läuft durch den Schlauch, Schritt für Schritt."),
         ("kampf", "Im Kampf", "Bots &amp; Buddies: wippt in der Reihe und macht einen Ausfallschritt zum Angriff.")]
SIG_KF = {
    "OKTA": "20%{transform:rotate(12deg)}40%{transform:rotate(-12deg)}55%{transform:rotate(9deg)}70%{transform:rotate(-9deg)}80%{transform:none}",
    "HEXA": "60%{transform:rotate(360deg)}60.1%,100%{transform:none}",
    "LOOP": "60%{transform:rotate(-360deg)}60.1%,100%{transform:none}",
    "ASKI": "12%{transform:scale(1.18,.78)}28%{transform:scale(.9,1.14)}42%{transform:scale(1.04,.94)}55%{transform:none}",
    "CHROMA": "15%{filter:sepia(1) saturate(6) hue-rotate(-40deg)}35%{filter:sepia(1) saturate(6) hue-rotate(70deg)}55%{filter:sepia(1) saturate(6) hue-rotate(180deg)}70%{filter:none}",
    "MIRA": "35%,70%{transform:scaleX(-1)}",
    "SHIFT": "15%{transform:translateX(40%)}35%{transform:translateX(-20%)}50%{transform:none}",
    "GLITCH": "5%{transform:translateX(8%);filter:hue-rotate(90deg)}10%{transform:translateX(-6%)}15%{transform:none;filter:hue-rotate(200deg)}20%{transform:translateX(5%)}25%{transform:none;filter:none}",
    "NULL": "30%,50%{opacity:.2}70%{opacity:1}",
    "PATCH": "15%{transform:scaleY(.8)}30%{transform:scaleY(1.1)}45%{transform:none}",
    "NIBBLE": "10%{transform:scaleX(1.2)}20%{transform:scaleX(.9)}30%{transform:scaleX(1.15)}40%{transform:none}",
    "QUBIT": "10%,30%{opacity:.3}20%,40%{opacity:1}",
    "ROOT": "20%{transform:translateY(-30%)}45%{transform:none}52%{transform:translateY(-6%)}58%{transform:none}",
    "VIRUS": "15%{transform:scale(1.25)}30%{transform:scale(.9)}45%{transform:none}",
    "ERROR": "8%,24%{filter:sepia(1) saturate(8) hue-rotate(-50deg);transform:rotate(8deg)}16%{filter:none;transform:rotate(-8deg)}32%{filter:none;transform:none}",
    "DAEMON": "30%,50%{filter:brightness(.45) sepia(1) hue-rotate(220deg) saturate(3)}75%{filter:none}",
    "MORSE": "6%,18%,30%{filter:brightness(2.2)}12%,24%,36%{filter:none}",
}
SIG_DEFAULT = "15%{transform:translateY(-35%)}35%{transform:none}"


def css():
    n = len(ALL)
    rules = [f".lab-body{{--n:{n}}}.lab-paints label{{background-size:calc({n} * 100%) 100%}}"]
    sel, show = [], []
    for i, b in enumerate(ALL):
        k = b.lower()
        if b in SECRET_INFO and b not in BACK_SECRET:
            rules.append(f"#b-{k}:checked~.lab-body .ab-hinten{{display:none}}")
        rules.append(f"#b-{k}:checked~.lab-body{{--x:{i / (n - 1) * 100:.4f}%}}")
        sel.append(f"#b-{k}:checked~.lab-body label[for=b-{k}]")
        show.append(f"#b-{k}:checked~.lab-body .c-b-{k}")
        rules.append(f"#b-{k}:checked~.lab-body .ab-sig .ab{{animation-name:sig-{k}}}"
                     f"@keyframes sig-{k}{{{SIG_KF.get(b, SIG_DEFAULT)}}}")
    for lid, *_ in LACKE:
        rules.append(f"#l-{lid}:checked~.lab-body :is(.lab-bot,.ab-paint){{background-image:url(../img/lab/lack_{lid}.png)}}")
        sel.append(f"#l-{lid}:checked~.lab-body label[for=l-{lid}]")
        show.append(f"#l-{lid}:checked~.lab-body .c-l-{lid}")
        rules.append(f".lab-paints label[for=l-{lid}]{{background-image:url(../img/lab/lack_{lid}.png)}}")
    for gid, name, kind, col, _ in GLOWS:
        sel.append(f"#g-{gid}:checked~.lab-body label[for=g-{gid}]")
        show.append(f"#g-{gid}:checked~.lab-body .c-g-{gid}")
        rules.append(f".lab-glows label[for=g-{gid}] i{{background:{col}}}")
        if gid == "aus":
            continue
        anim = {"pulsierend": "lab-tropen 4.2s ease-in-out infinite", "flackernd": "lab-flacker 1.7s steps(1) infinite",
                "Regenbogen": "lab-hue 3s linear infinite", "Blüten": "lab-atmen 3s ease-in-out infinite"}.get(kind, "none")
        # Nur der Tropenschein wechselt die Farbe, die anderen pulsierenden pochen in ihrer eigenen
        if kind == "pulsierend" and gid != "tropen":
            anim = "lab-puls 1.1s ease-in-out infinite"
        rules.append(f"#g-{gid}:checked~.lab-body .lab-glow{{background-image:url(../img/lab/glow_{gid}.png);animation:{anim}}}")
        if kind in ("Funken", "Blüten", "Regen"):
            rules.append(f"#g-{gid}:checked~.lab-body .lab-fx{{display:block;--pc:{col}}}")
    rules.append(",".join(sel) + "{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent)}")
    rules.append(",".join(show) + "{display:block}")
    rules.append("#g-bluete:checked~.lab-body .lab-fx i{width:3%;height:2.5%;border-radius:50% 0;background:#ffd6e8;"
                 "animation-name:lab-schweben}")
    rules.append("#g-funkenregen:checked~.lab-body .lab-fx i{animation-name:lab-fallen}")
    rules.append(".ab-step-a{background-image:url(../img/lab/back_a.png)}.ab-step-b{background-image:url(../img/lab/back_b.png)}")
    # Trick: 7× auf die Überschrift tippen. Jeder Schalter zeigt den nächsten, der siebte deckt die Geheimen auf.
    rules.append(".lab-tap label[for=t1]{display:block}")
    rules += [f"#t{k}:checked~.lab-head .lab-tap label[for=t{k + 1}]{{display:block}}" for k in range(1, TAPS)]
    rules += [f"#t{k}:checked~.lab-head .lab-tap label[for=t{k}]{{display:none}}" for k in range(1, TAPS + 1)]
    rules.append(f"#t{TAPS}:checked~.lab-body .lab-secret{{display:none}}"
                 f"#t{TAPS}:checked~.lab-body .lab-bots .lab-sbot{{display:grid}}"
                 f"#t{TAPS}:checked~.lab-body .lab-bots{{animation:lab-reveal 1.4s ease-out}}"
                 f"#t{TAPS}:checked~.lab-head .page-title{{animation:lab-hue 1.4s linear}}")
    return "\n".join(rules)


def roles_html(b):
    rows = []
    if b in SECRET_INFO:
        form, home, ach, own = SECRET_INFO[b]
        for gid, gname, col in SPIELE:
            txt = own if gid == home else "Spielt wie BYTE mit Grundwerten, ohne Sonderregel, und bringt sein Thema mit."
            rows.append(f'<li style="--c:{col}"><b>{gname}</b><span>{txt}</span></li>')
        return "".join(rows)
    for gid, gname, col in SPIELE:
        now = ROLES[b][[s[0] for s in SPIELE].index(gid)]
        plan = PLAN.get(b, {}).get(gid)
        extra = f'<span class="lab-plan">geplant: {plan}</span>' if plan else ""
        rows.append(f'<li style="--c:{col}"><b>{gname}</b><span>{now}{extra}</span></li>')
    return "".join(rows)


def about_html(b):
    if b in SECRET_INFO:
        form, home, ach, own = SECRET_INFO[b]
        game = dict((g, n) for g, n, _ in SPIELE)[home]
        return (f'        <div class="lab-about c-b-{b.lower()}">\n'
                f'          <h2 class="lab-name">{b} <span class="lab-tag">geheim</span></h2>\n'
                f'          <p class="lab-desc">{form}. Versteckt in {game}: frei mit einem Trick auf der Startseite oder durch {ach}. '
                f'Einmal frei, lebt er in allen BABEL-Spielen.</p>\n'
                f'          <h3 class="lab-h">Was er in den Spielen macht</h3>\n'
                f'          <ul class="lab-roles">{roles_html(b)}</ul>\n'
                f'        </div>')
    return (f'        <div class="lab-about c-b-{b.lower()}">\n'
            f'          <h2 class="lab-name">{b}</h2>\n'
            f'          <p class="lab-desc">{FORM[b]}. Zuhause: {HOME[b]}.</p>\n'
            f'          <h3 class="lab-h">Was er in den Spielen macht</h3>\n'
            f'          <ul class="lab-roles">{roles_html(b)}</ul>\n'
            f'        </div>')


def anim_html(cls, title, where, sig_cap):
    if cls == "hinten":
        sprite = '<div class="ab ab-step-a"></div><div class="ab ab-step-b"></div>'
    else:
        sprite = '<div class="ab ab-paint"></div>'
    note = f'<small class="lab-sigcap">{sig_cap}</small>' if cls == "sig" else ""
    return (f'          <figure class="lab-anim ab-{cls}">\n'
            f'            <div class="ab-box"><div class="ab-move">{sprite}</div></div>\n'
            f'            <figcaption><b>{title}</b>{note}<span>{where}</span></figcaption>\n'
            f'          </figure>')


def body():
    n = len(ORDER)
    inputs = []
    for b in ALL:
        k = b.lower()
        inputs.append(f'<input class="lab-r" type="radio" name="bot" id="b-{k}"{" checked" if b == "BYTE" else ""}>')
    for lid, *_ in LACKE:
        inputs.append(f'<input class="lab-r" type="radio" name="lack" id="l-{lid}"{" checked" if lid == "werk" else ""}>')
    for gid, *_ in GLOWS:
        inputs.append(f'<input class="lab-r" type="radio" name="glow" id="g-{gid}"{" checked" if gid == DEFAULT_GLOW else ""}>')
    for k in range(1, TAPS + 1):
        inputs.append(f'<input class="lab-r" type="checkbox" id="t{k}" tabindex="-1">')
    taps = "".join(f'<label for="t{k}"></label>' for k in range(1, TAPS + 1))
    sbots = "\n".join(f'        <label class="lab-sbot" for="b-{key}" title="{name}"><img class="pix" src="../img/lab/{key}.png" alt="{name}" width="40" height="48"></label>'
                       for name, key, _, _ in SECRET)

    bots = "\n".join(f'        <label for="b-{b.lower()}" title="{b}"><img class="pix" src="../img/bots/{b.lower()}.png" alt="{b}" width="40" height="48"></label>'
                     for b in ORDER)
    secret = "\n".join(f'        <span class="lab-secret" title="{name}: geheim, freischaltbar in {game}"><img class="pix" src="../img/lab/umriss_{key}.png" alt="Geheimer Roboter" width="40" height="48"><b>?</b></span>'
                       for name, key, game, _ in SECRET)
    paints = "\n".join(f'          <label for="l-{lid}" title="{name}"></label>' for lid, name, _ in LACKE)
    glows = "\n".join(f'          <label for="g-{gid}" title="{name}"><i></i><span>{name}</span></label>' for gid, name, *_ in GLOWS)
    about = "\n".join(about_html(b) for b in ALL)
    cap_l = "\n".join(f'          <p class="c-l-{lid}"><b>{name}</b> · {where}</p>' for lid, name, where in LACKE)
    cap_g = "\n".join(f'          <p class="c-g-{gid}"><b>{name}</b>{" (" + kind + ")" if kind else ""} · {where}</p>'
                      for gid, name, kind, _, where in GLOWS)
    sig_cap = "".join(f'<span class="c-b-{b.lower()}">{b} {SIGN.get(b, "hüpft vor Freude")}.</span>' for b in ALL)
    sparks = "".join(f'<i style="left:{12 + (k * 37) % 76}%;animation-delay:-{k * 0.37:.2f}s"></i>' for k in range(SPARKS))
    anims = "\n".join(anim_html(c, t, w, sig_cap) for c, t, w in ANIMS)
    secrets_list = "\n".join(f'        <li><b>{name}</b>, {form}, kommt aus {game}.</li>' for name, _, game, form in SECRET)
    return f"""  <div class="wrap babel-game lab-page">
    <a class="back-link" href="../">← B.A.B.E.L.</a>
    <p class="eyebrow">Steckbriefe · Lacke · Animationen</p>

    <div class="lab">
      {chr(10).join("      " + s for s in inputs).strip()}
      <div class="lab-head">
        <h1 class="page-title">Die Roboter<span class="lab-tap">{taps}</span></h1>
        <p class="lead">{n} Roboter wohnen in BABEL, jeder mit einem Zuhause im PC und einer Eigenart, die er in jedes Spiel mitbringt. Tipp einen an.</p>
      </div>
      <div class="lab-body">
        <div class="lab-bots">
{bots}
{secret}
{sbots}
        </div>
{about}

        <h3 class="lab-h">Lack und Glow</h3>
        <p class="lab-note">In jedem Spiel lässt sich der Roboter in der Werkstatt lackieren, dazu kommt ein Glow, ein Schein rings um ihn. Beides lässt sich frei kombinieren, und was man in einem Spiel erspielt, gilt in allen.</p>
        <div class="lab-stage">
          <div class="lab-glow"></div>
          <div class="lab-fx">{sparks}</div>
          <div class="lab-bot"></div>
        </div>
        <div class="lab-cap">
{cap_l}
{cap_g}
        </div>
        <div class="lab-paints">
{paints}
        </div>
        <div class="lab-glows">
{glows}
        </div>

        <h3 class="lab-h">Animationen</h3>
        <p class="lab-note">So bewegt er sich in den Spielen, im gewählten Lack. Von hinten gibt es ihn bisher nur im Werkslack.</p>
        <div class="lab-anims">
{anims}
        </div>
      </div>
    </div>

    <h2>Die Geheimen</h2>
    <p>In jedem Spiel versteckt sich ein Geheim-Roboter. Man bekommt ihn mit einem Trick auf der Startseite oder mit einer besonderen Leistung. Ist er einmal frei, lebt er in allen BABEL-Spielen und bringt seinen eigenen Lack und Glow mit.</p>
    <ul class="babel-list">
{secrets_list}
    </ul>
  </div>
<style>
{css()}
</style>"""
