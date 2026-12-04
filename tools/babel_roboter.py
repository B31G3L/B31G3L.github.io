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
         ("negative", "LED-Lack hell", "Errungenschaft in " + BB + ": ein Sieg mit nur noch einer Ladung.")]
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
         ("bluete", "Blütenhauch", "Blüten", "#ff9ec8", "Kommt mit LILY aus " + BUB + ".")]
DEFAULT_GLOW = "bnb"
SPARKS = 10


def build_images():
    """Roboterbilder aus Bits & Bolts übernehmen und die Atlanten für Lacke und Glows schreiben."""
    sys.path.insert(0, os.path.join(BNB, "tools"))
    import lack_art
    bots = [b.lower() for b in ORDER]
    for b in bots:
        shutil.copy(os.path.join(BNB, "assets", "robots", b + ".png"), os.path.join(IMG, "bots", b + ".png"))
    lab = os.path.join(IMG, "lab")
    lack_art.site(lab, bots)
    for _, key, _, _ in SECRET:
        lack_art.silhouette(key, os.path.join(lab, f"umriss_{key}.png"))


def css():
    n = len(ORDER)
    rules = []
    for i, b in enumerate(ORDER):
        k = b.lower()
        rules.append(f"#b-{k}:checked~.lab-body{{--x:{i / (n - 1) * 100:.4f}%}}")
    sel = [f"#b-{b.lower()}:checked~.lab-body label[for=b-{b.lower()}]" for b in ORDER]
    show = [f"#b-{b.lower()}:checked~.lab-body .c-b-{b.lower()}" for b in ORDER]
    for lid, *_ in LACKE:
        rules.append(f"#l-{lid}:checked~.lab-body .lab-bot{{background-image:url(../img/lab/lack_{lid}.png)}}")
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
        rules.append(f"#g-{gid}:checked~.lab-body .lab-glow{{background-image:url(../img/lab/glow_{gid}.png);animation:{anim}}}")
        if kind in ("Funken", "Blüten"):
            rules.append(f"#g-{gid}:checked~.lab-body .lab-fx{{display:block;--pc:{col}}}")
    rules.append(",".join(sel) + "{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent)}")
    rules.append(",".join(show) + "{display:block}")
    rules.append("#g-bluete:checked~.lab-body .lab-fx i{width:3%;height:2.5%;border-radius:50% 0;background:#ffd6e8;"
                 "animation-name:lab-schweben}")
    rules.append(f".lab-body{{--n:{n}}}.lab-paints label{{background-size:calc({n} * 100%) 100%}}")
    return "\n".join(rules)


def body():
    n = len(ORDER)
    inputs = []
    for b in ORDER:
        k = b.lower()
        inputs.append(f'<input class="lab-r" type="radio" name="bot" id="b-{k}"{" checked" if b == "BYTE" else ""}>')
    for lid, *_ in LACKE:
        inputs.append(f'<input class="lab-r" type="radio" name="lack" id="l-{lid}"{" checked" if lid == "werk" else ""}>')
    for gid, *_ in GLOWS:
        inputs.append(f'<input class="lab-r" type="radio" name="glow" id="g-{gid}"{" checked" if gid == DEFAULT_GLOW else ""}>')

    bots = "\n".join(f'        <label for="b-{b.lower()}" title="{b}"><img class="pix" src="../img/bots/{b.lower()}.png" alt="{b}" width="40" height="48"></label>'
                     for b in ORDER)
    secret = "\n".join(f'        <span class="lab-secret" title="{name}: geheim, freischaltbar in {game}"><img class="pix" src="../img/lab/umriss_{key}.png" alt="Geheimer Roboter" width="40" height="48"><b>?</b></span>'
                       for name, key, game, _ in SECRET)
    paints = "\n".join(f'        <label for="l-{lid}" title="{name}"></label>' for lid, name, _ in LACKE)
    glows = "\n".join(f'        <label for="g-{gid}" title="{name}"><i></i><span>{name}</span></label>' for gid, name, *_ in GLOWS)
    cap_b = "\n".join(f'          <p class="c-b-{b.lower()}"><b>{b}</b> · {FORM[b]}. Zuhause: {HOME[b]}.</p>' for b in ORDER)
    cap_l = "\n".join(f'          <p class="c-l-{lid}"><b>{name}</b> · {where}</p>' for lid, name, where in LACKE)
    cap_g = "\n".join(f'          <p class="c-g-{gid}"><b>{name}</b>{" (" + kind + ")" if kind else ""} · {where}</p>'
                      for gid, name, kind, _, where in GLOWS)
    sparks = "".join(f'<i style="left:{12 + (k * 37) % 76}%;animation-delay:-{k * 0.37:.2f}s"></i>' for k in range(SPARKS))
    secrets_list = "\n".join(f'        <li><b>{name}</b>, {form}, kommt aus {game}.</li>' for name, _, game, form in SECRET)
    return f"""  <div class="wrap babel-game lab-page">
    <a class="back-link" href="../">← B.A.B.E.L.</a>
    <p class="eyebrow">Werkstatt · Lacke und Glows</p>
    <h1 class="page-title">Die Roboter</h1>
    <p class="lead">{n} Roboter wohnen in BABEL. In jedem der fünf Spiele lassen sie sich in der Werkstatt lackieren, und dazu kommt ein Glow, ein Schein rings um den Roboter. Lack und Glow lassen sich frei kombinieren. Was man in einem Spiel erspielt, gilt in allen.</p>
    <p class="lab-note">Hier kannst du jeden Roboter mit jedem Lack und Glow ausprobieren. Die neuen Lacke und Glows sind ein Entwurf und kommen erst noch in die Spiele.</p>

    <div class="lab">
      {chr(10).join("      " + s for s in inputs).strip()}
      <div class="lab-body">
        <div class="lab-stage">
          <div class="lab-glow"></div>
          <div class="lab-fx">{sparks}</div>
          <div class="lab-bot"></div>
        </div>
        <div class="lab-cap">
{cap_b}
{cap_l}
{cap_g}
        </div>
        <h2 class="lab-h">Roboter</h2>
        <div class="lab-bots">
{bots}
{secret}
        </div>
        <h2 class="lab-h">Lack</h2>
        <div class="lab-paints">
{paints}
        </div>
        <h2 class="lab-h">Glow</h2>
        <div class="lab-glows">
{glows}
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
