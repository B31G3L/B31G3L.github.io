"""Daten aus Amps & Arcs (Tower Defense seit 08.12.2026), direkt aus dem Spielordner daneben gelesen.

Quelle sind core/turm.gd (Roboter als Türme, Fähigkeiten, Bauteile, Rauschen) und core/kit.gd (Freischaltung,
Stufen, Bahnen). So bleibt die Seite beim nächsten Erzeugen auf dem Stand des Spiels. Benutzt von babel_details.py
(Seite des Spiels) und babel_roboter.py (Roboter-Labor).
"""
import os
import re
import subprocess

AA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Amps-and-Arcs")


## Der Ordner enthält seit Dezember 2026 das neue Spiel. Die Seite beschreibt noch das Tower Defense davor, darum aus dem Verlauf.
AA_REV = "549584a"


def _read(rel):
    return subprocess.run(["git", "-C", AA, "show", f"{AA_REV}:{rel}"], capture_output=True, check=True).stdout.decode("utf-8")


def _block(src, name):
    """Den Text einer Konstanten von 'const NAME' bis zur nächsten Konstanten (oder Funktion)."""
    start = src.index("const " + name)
    m = re.compile(r"^(const |static func |func |## )", re.M).search(src, src.index("\n", start) + 1)
    return src[start:m.start() if m else len(src)]


def _list(src, name):
    return re.findall(r'"([^"]+)"', re.search(r"const " + name + r" := \[(.*?)\]", src, re.S).group(1))


def load():
    turm, kit, prog = _read("core/turm.gd"), _read("core/kit.gd"), _read("core/progress.gd")
    bots = {}
    for m in re.finditer(r'"([A-Z]+)": \{"kind": "(\w+)".*?"air": (true|false).*?"role": "([^"]*)",\s*'
                         r'"ability": "([^"]*)".*?"lead_text": "([^"]*)"\}', _block(turm, "BOTS"), re.S):
        bots[m.group(1)] = dict(kind=m.group(2), air=m.group(3) == "true", role=m.group(4), ability=m.group(5), lead=m.group(6))
    ability = dict(re.findall(r'"([^"]+)": "([^"]+)"', _block(turm, "ABILITY_TEXT")))
    parts = [dict(id=k, name=n, text=t) for k, n, t in
             re.findall(r'"(\w+)": \{"name": "([^"]*)", "text": "([^"]*)"', _block(turm, "PARTS"))]
    enemies = {}
    for m in re.finditer(r'"(\w+)": \{"name": "([^"]*)"(.*?)"sprite": "(\w+)"[^}]*?"text": "([^"]*)"\}', _block(turm, "ENEMIES")):
        enemies[m.group(1)] = dict(name=m.group(2), sprite=m.group(4), text=m.group(5),
                                   fly='"fly": true' in m.group(3), boss='"boss": true' in m.group(3))
    unlocks = dict(re.findall(r'"([A-Z]+)": \{"stat": .*?"text": "([^"]*)"\}', _block(kit, "UNLOCKS")))
    stufen = re.findall(r'\{"text": "([^"]*)"\}', _block(kit, "STUFEN"))
    bahnen = re.findall(r'\{"name": "([^"]*)"', _block(kit, "BAHNEN"))
    endlos = re.search(r'const BAHN_ENDLOS := \{"name": "([^"]*)"', kit).group(1)
    karten = re.findall(r'"name": "([^"]*)", "board"', _block(kit, "KARTEN"))
    return dict(bots=bots, ability=ability, parts=parts, enemies=enemies, unlocks=unlocks, stufen=stufen,
                bahnen=bahnen, bahn_endlos=endlos, karten=karten,
                order=_list(kit, "ROBOT_ORDER"), free=_list(kit, "FREE"), guests=_list(kit, "GUESTS"),
                achievements=len(re.findall(r'\{"id": "', _block(prog, "ACHIEVEMENTS"))))


def role_text(data, bot):
    """Ein Satz für das Roboter-Labor: Turm-Art, Fähigkeit und Vorteil als Anführer."""
    b = data["bots"][bot]
    return f'{b["role"]}. Fähigkeit „{b["ability"]}“: {data["ability"].get(b["ability"], "")}. Als Anführer: {b["lead"]}'
