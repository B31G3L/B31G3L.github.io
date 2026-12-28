# Bits & Bolts: Bedienbarkeit und Texte
## Kurzurteil
Das Rätsel selbst bedient sich gut, die Einführung und die Tipps erklären verständlich. Schwächer sind die neuen Teile rund um Karte und Übertakten: Die Karte verschweigt Regeln, das Übertakten liegt unter dem Bildrand, mehrere Texte stammen noch von vor dem Umbau. Zweimal Tippen auf dieselbe Taste löscht den ganzen Fortschritt.
Note: 7/10 (starker Kern, aber etliche kleine Stolperstellen und veraltete Aussagen)

## Gut
- **Übersetzung vollständig** – 1561 Schlüssel in de und en, keiner fehlt, keiner doppelt oder leer, alle Platzhalter gleich (Prüfskript `keys.py`).
- **Einführung** – BYTE erklärt Schritt für Schritt und nimmt nur den erklärten Zug an (`play_screen.gd`, `_guide_ok`). Vor dem ersten Run erklärt ein Fenster Etagen, Kurzschluss, Akku und Tipps (`run_explain`). Neue Regeln werden vor dem Rätsel vorgestellt.
- **Tipps begründen** – nicht nur die Ziffer, sondern warum (Bild 21_tipp_GATE). Ein offener Tipp kostet beim zweiten Antippen nichts.
- **Ohne Ton spielbar** – Kurzschluss, Auftrag, Ansteckung und Stromausfall haben Text und sichtbare Effekte, 0 und 1 stehen als Ziffer in der LED.
- **Große Haupttasten** – 132 Einheiten = 50 dp, kleinste übliche Schrift 44 = 17 dp. Belohnungen zeigen den Stand danach („dann 6“).
- **Lange Fenster** rollen, ihre Tasten bleiben auch bei 9:16 im Bild (`_overlay_fit`).

## Funde
### F1 | Schwere: hoch | Art: Bedienung | Status: nachgestellt
**Was:** „Fortschritt löschen“ und „Run abbrechen“ fragen nur, indem die Taste ihren Text wechselt. Ein Doppeltipp auf dieselbe Stelle genügt. Die Frage geht auch nicht von selbst weg. **Beleg:** `main.gd:1456–1461`, `show_run`. Skript: zwei Tipps direkt nacheinander, danach 0 Roboter frei und keine Stufe mehr. „Wirklich abbrechen?“ steht nach 2,5 s noch da, die Taste liegt nur 24 Einheiten (9 dp) unter „Betreten“. **Folge für Spieler:** Mit dicken Fingern ist der Run weg, im schlimmsten Fall der ganze Spielstand, ohne Rückweg. **Vorschlag:** Eigenes Fenster, bei dem „Behalten“ und „Löschen“ an anderer Stelle liegen als die erste Taste. Für den Abbruch mindestens Rücksprung nach 3 s und mehr Abstand. **Aufwand:** S

### F2 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Die Karte zeigt bei Stationen nicht alle Regeln. Summe, Paare, Diagonale, Schleife, Quadrat, Stufen, Ränder und Flackern fehlen als Symbol und im Text. **Beleg:** `main.gd`, `_node_info` und `_node_text` fragen nur unique, marks, regions, sensors und hints ab. Messung über 450 Runs (Stufe 1, 3, 5, alle Roboter frei): 37 % der Rätsel-Stationen haben eine verschwiegene Regel, an Gabelungen 1840 von 4806. **Folge für Spieler:** Die Wegwahl beruht auf unvollständigen Angaben, ein „leeres“ Rätsel hat dann doch Zusatzregeln. **Vorschlag:** Beide Funktionen aus einer gemeinsamen Liste speisen, die alle Regeln des Plans enthält, dazu ein Test. **Aufwand:** S

### F3 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Die Übertakten-Zeile liegt unter dem Rand des rollenden Bereichs. **Beleg:** Bild 13_neuer_run_uebertakten (–/+ angeschnitten, Erklärung unsichtbar). Messung mit Bestmarke: BYTE rund 60 % sichtbar, OKTA und GATE 0 %, bei 1080×2340 und 1080×1920. **Folge für Spieler:** Wer Stufe 5 gewonnen hat, findet das neue Ziel mit den meisten Robotern nicht oder weiß nicht, was der Schritt tut. **Vorschlag:** Bei Stufe 5 „Zuhause“ und Bestmarke weglassen oder die Roboterliste kürzen, alternativ die Zeile fest über „Run starten“ setzen. **Aufwand:** S

### F4 | Schwere: mittel | Art: Text | Status: belegt
**Was:** „Roboter“ auf der Startseite öffnet eine Seite namens „Werkstatt“, „Werkstatt“ öffnet eine andere Seite, die auch „Werkstatt“ heißt. **Beleg:** Bilder 02, 08, 09; `_workshop_list` nutzt `btn_workshop`. **Folge für Spieler:** Man glaubt, falsch getippt zu haben. **Vorschlag:** Lackierseite „Roboter“ oder „Lackierplatz“ nennen, die andere „BABEL-Werkstatt“. **Aufwand:** S

### F5 | Schwere: mittel | Art: Text | Status: nachgestellt
**Was:** Die Stufenbeschreibungen sind veraltet. **Beleg:** `level_fx_3/4` in de.json:315–316 gegen `run_logic.gd` (`BIG_FLOOR_V2`, `level_think_v2`): Stufe 4 sagt „8x8 ab Etage 8“, es ist Etage 7. Stufe 3 verschweigt den 8x8-Zwischenrechner auf Etage 7. „Schwerere Rätsel ab Etage 4“ bzw. „5“: Der Zuschlag beim Vorausdenken ist auf Stufe 2, 3 und 4 gleich. Stufe 1 verschweigt die Endgegner-Regeln Spiegel und Rückkopplung. **Folge für Spieler:** Falsche Erwartung, 8x8 kommt überraschend. **Vorschlag:** Texte in beiden Sprachen angleichen, Etagenzahlen als Platzhalter aus dem Code füllen. **Aufwand:** S

### F6 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Die Zurück-Taste tut in fast allen Fenstern nichts. **Beleg:** `go_back()` (`main.gd:200`) schließt nur Detailfenster. Getestet: „Neu!“, ASCII-Tabelle und Modulwahl bleiben offen, obwohl die Modulwahl selbst „‹ Zurück“ haben kann. **Folge für Spieler:** Das Spiel wirkt eingefroren. **Vorschlag:** `_overlay_box` bekommt eine Zurück-Aktion: Tabelle und „Neu!“ schließen, Modulwahl zurück, nur Ergebnisse bleiben. **Aufwand:** S

### F7 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Üben → „Einführung mit OKTA“ → Pfeil oben führt zu „Neuer Run · Roboter wählen“ statt zurück zum Üben. Die Geräte-Taste führt richtig. **Beleg:** `_rebuild_play`: im Modus „trial“ immer `show_run_start`, `_trial_back` wird nicht beachtet. **Folge für Spieler:** Man landet an einer fremden Stelle. **Vorschlag:** `_trial_back` benutzen, wenn gesetzt. **Aufwand:** S

### F8 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Mehrere Tippziele liegen unter 48 dp (= 126 Einheiten). **Beleg (gemessen):** Module im Rätsel 76×76 = 29 dp mit 4 dp Abstand, Regel-Pillen 76 hoch = 29 dp, „Stufe 2 ›“ 57 = 22 dp, „Mehr ›“ und „Einführung mit …“ 85 = 32 dp, 6x6/8x8 96 = 37 dp, Stationen und Filter 108 = 41 dp. 8x8-Zellen 98–104 = 37–40 dp mit Hinweisen am Rand. An Gabelungen ist die Schrift 34 = 13 dp. **Folge für Spieler:** Fehltipps, vor allem bei Modulen; Karte schwer lesbar bei Sehschwäche. **Vorschlag:** Module und Pillen auf 110–126, die Textzeilen bekommen mehr Höhe, Karte Schrift 40. Der Zwei-Finger-Zoom hilft im Raster, wird aber in keinem Text erwähnt. **Aufwand:** M

### F9 | Schwere: mittel | Art: Text | Status: belegt
**Was:** Erinnerungen gibt es jetzt auch an der Station „Speicher“, die Texte kennen nur den Hauptrechner. **Beleg:** `mem_new` erscheint auch nach dem Speicher (`_run_solved`), dazu `archive_mem_hidden`, `goal_memories`, `ach_memory_1_d`. Englisch steht auf der Karte „Memory › Memory“ und darüber die Gegend „Memory“ (Bild bnb_en/14). **Folge für Spieler:** Falscher Weg zum Sammelziel, die englische Karte ist unverständlich. **Vorschlag:** „Neue Erinnerung“ ohne Ort; Station auf Englisch „Memory bank“, Gegend „RAM“, Lohn „Story“. **Aufwand:** S

### F10 | Schwere: klein | Art: Text | Status: belegt
**Was:** Dinge heißen uneinheitlich oder doppelt. **Beleg:**
- „Störung behoben“ steht für die Station (`run_win_c`) und für geräumtes Rauschen (`curse_noise_clear`).
- „Spiegel“ heißen die Regel von MIRA und die andere Regel des Endgegners.
- „Übertaktet“ ist der Erfolg für Stufe 3 und hat nichts mit Übertakten zu tun.
- Endlos-Tabelle „Flüche“ statt „Ereignisse“.
- Englisch: Relay/side computer, Mainframe/main computer, hint/tip (`besuch_PROBE_1`, `besuch_DUO_1`), Blackout/power cut, britische und amerikanische Schreibung gemischt (neighbour, centre neben color, gray).

**Folge für Spieler:** Begriffe lernen dauert länger. **Vorschlag:** Kurze Wortliste, danach angleichen. **Aufwand:** S

### F11 | Schwere: klein | Art: Text | Status: belegt
**Was:** Endlos widerspricht sich: „ab Etage 91 so schwer wie es geht“, darunter „Nach Etage 100 wird es alle 20 Etagen härter“. **Beleg:** `endless_rules`, `endless_table_end`. **Folge für Spieler:** Unklar, was gilt. **Vorschlag:** „ab Etage 91 so schwer wie Stufe 5, nach 100 noch härter“. **Aufwand:** S

### F12 | Schwere: klein | Art: Bedienung | Status: belegt
**Was:** Antippen einer leeren Zelle im Run tut nichts und sagt nichts. **Beleg:** `_on_run_cell`: ohne Notiz-Taste nur `return`. Die Bedienzeile sieht im ersten Run nur, wer die Einführung übersprungen hat. **Folge für Spieler:** Wer nach einer Pause wiederkommt, findet das Wischen nicht wieder. **Vorschlag:** Nach dem zweiten leeren Tipp kurz „Nach oben wischen = 1, nach unten = 0“ zeigen. **Aufwand:** S

### F13 | Schwere: klein | Art: Text | Status: nachgestellt
**Was:** Reste und Kleinkram. **Beleg:** Kurztext von HEXA auf Englisch wird abgeschnitten (826 von 794 Einheiten). BYTE sagt zweimal dasselbe („GRUNDREGELN · nur die Grundregeln“, „Keine Zusatzregel, nur die Grundregeln“, Bild 12). Mindestens 20 Texte werden nicht mehr benutzt (z. B. `home_stats`, `run_path_title`, `design_*`). **Folge für Spieler:** kaum spürbar. **Vorschlag:** kürzen und aufräumen. **Aufwand:** S

## So habe ich geprüft
- Fast alle Texte in de und en gelesen; bei Sprüchen (`sass_*`), Teilen-Texten, UNI- und Geheimtexten nur Schlüssel und Platzhalter geprüft.
- Eigene Skripte in `rev/arbeit/bnb_bedienung/`: `keys.py` (Schlüssel, Platzhalter, unbenutzt), `karte.gd` (Regeln und Größen je Stufe), `mess.gd` und `mess2.gd` (Tastengrößen, Zurück-Taste, Löschen, Übertakten bei 1080×2340 und 1080×1920).
- Modul-, Übertakten- und Roboterbeschreibungen mit dem Code verglichen, soweit der Wert in `modules.gd` oder `run_logic.gd` steht; dort kein deutlicher Fehler.
- Bilder bnb und bnb_en: Übersicht, zwölf deutsche und acht englische groß.
- **Nicht geprüft:** echtes Handy und echte Finger, Zwei-Finger-Zoom, Vorlesefunktion, Google-Anmeldung, Farbkontrast in Zahlen, Lesbarkeit bei Sonne. Die drei Personen sind gedacht.
