"""Daten aus dem neuen Amps & Arcs (seit 0.30): tools/aa_daten.json, die Bilder liegen in babel/img (aa_01–08.jpg, aa_noise/).
Beides schreibt Amps-and-Arcs/tools/website_daten.gd. Benutzt von babel_details.py und babel_roboter.py."""
import json
import os

FEHLT = "Ist hier noch nicht dabei."


def load():
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "aa_daten.json"), encoding="utf-8") as f:
        return json.load(f)


def role_text(data, bot):
    """Ein Satz für das Roboter-Labor: Vorteil und Fähigkeit."""
    b = data["roboter"].get(bot)
    if not b:
        return FEHLT
    return f'{b["text"]}. Fähigkeit „{b["faehigkeit"]}“: {b["f_text"]}.'
