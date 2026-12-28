# WACHT: Bedienbarkeit und Texte
## Kurzurteil
Bauen, Vorschau und Auswertung sind gut gedacht, und das Spiel kommt ohne Ton aus. Der größte Fehler: Die Zurück-Taste schließt die App. Danach kommen Regeln, die nirgends stehen (Karten, Zinsen, Sicht), vertauschte Zahlen im Englischen und Chips, die weniger tun als ihr Text sagt.
Note: 6/10 (starkes Gerüst, aber zu viele Stellen, an denen Anzeige und Regel nicht zusammenpassen)

## Gut
- **Ziehen mit verdecktem Finger ist gelöst** – das Gebäude schwebt 1,3 Felder über dem Finger, passende Felder bleiben hell, unten steht die Rechnung oder der Grund, warum es nicht geht (`v3_ziehen`, wacht_bildschirm.gd:2662 ff.). Abbrechen wird erklärt.
- **Stumm spielbar** – im Spielcode ist kein Ton. Kern-Treffer zeigen roten Rand und Vibration, dazu Warnpfeile am Kern.
- **Nehmen braucht zwei Schritte** – BIOS/Chip erst markieren, dann NEHMEN; „BRETT“ klappt die Wahl ein.
- **Lücken sieht man vorher** – roter gestrichelter Rand plus Zahl an LOS (`v2_start`).
- **Niederlage nennt Gegner und Spur** (`e3_ende`).
- **Englisch ist vollständig** – in 4 Bot-Läufen und allen BIOS-/Chip-Wahlen kein fehlender Text; nur ein Text ragt fast an den Rand (Nullpunkt in der Info-Liste).

## Funde
### F1 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Android-Zurück beendet die App, statt Pause zu öffnen oder ein Blatt zu schließen.  **Beleg:** `quit_on_go_back` ist true und wird nirgends abgeschaltet (Bits & Bolts tut es in scenes/main.gd:69). Signal kopflos ausgelöst (nicht am Gerät): App endet; mit `false` läuft sie weiter. `zurueck_taste()` (:3120) ist fertig, hilft so aber nicht.  **Folge für Spieler:** Eine Wischgeste wirft ihn hinaus, die laufende Welle ist weg.  **Vorschlag:** `get_tree().quit_on_go_back = false` in `_ready`; auf der Startseite bewusst beenden.  **Aufwand:** S

### F2 | Schwere: hoch | Art: Bedienung | Status: belegt
**Was:** Die Sonderregeln der Karten werden nie gezeigt.  **Beleg:** `eigen` in wacht_daten.gd:226/242/258 wird in `ui/` nirgends benutzt; beim Start steht nur „GRAFIKKARTE“ (`karte3_anfang`). Im Gegner-Blatt steht Tempo 1.0, obwohl Boden dort 20 % langsamer und Flieger 20 % schneller sind.  **Folge für Spieler:** Lüfter-Sog, Dreier-Pakete und doppelte Schrotthaufen bleiben unbekannt.  **Vorschlag:** Beim Start eine kleine Karte mit Name und Regel, später über „K2/K3“ antippbar.  **Aufwand:** S

### F3 | Schwere: hoch | Art: Text | Status: nachgestellt
**Was:** Im Englischen sind Zahlen vertauscht, weil sie nur der Reihe nach eingesetzt werden.  **Beleg:** wacht_sprache.gd `_suche`. Ausgabe: OKTA „+8 scrap per defeated glitch for 2 s“ (richtig +2, 8 s); VORSCHUSS „−5 scrap after each of the 7 waves“ (richtig −7, 5 Wellen); Funkenspringer „Jumps 3 tiles ahead every 2 s“ (richtig 2 Felder, 3 s).  **Folge für Spieler:** Falsche Entscheidungen.  **Vorschlag:** Sätze gleich herum bauen oder #1/#2 erlauben; Test, der Zahlenreihenfolge prüft.  **Aufwand:** S

### F4 | Schwere: hoch | Art: Text | Status: nachgestellt
**Was:** Mehrere Chips tun weniger, als da steht.  **Beleg:**
- Schnelllader: bei 10 von 12 Robotern ohne Wirkung (nur BYTE und NULL laden 2 Wellen).
- Spannungsspitze „jeder 10. Schuss jedes Turms“ und Nachhall „jeder Schuss“: bei Puls, Stampfer und Bogenspule gleicher Schaden wie ohne (60-s-Messung; wacht_welle.gd:617).
- Laut Code auch tot: Zinseszins bei OKTA, Leiterbahn bei CLUMP, Langer Atem und Kondensator bei LOOP, SHIFT, HEXA, NULL.

**Folge für Spieler:** Er nimmt einen Chip und bekommt nichts.  **Vorschlag:** Wirkung auf alle Türme ausweiten; tote Chips je Roboter nicht anbieten.  **Aufwand:** M

### F5 | Schwere: hoch | Art: Bedienung | Status: belegt
**Was:** Wichtige Regeln stehen nirgends: Zinsen (1 je 10 Schrott, höchstens 5), Verkauf 50 %, Halten im Laden, Ausbau, Viertel ab 3/5/7, Sicht gegen Geisterbilder (jedes Netz gibt sie im Umkreis 1).  **Beleg:** Legende (:2812) und Hinweise (:2745) nennen sie nicht. „Zins-Grenze 5 → 10“ setzt sie voraus.  **Folge für Spieler:** In `e3_ende` ist Geisterbild der Haupttreffer, aber niemand sagt, dass ein Netz an der Spur hilft.  **Vorschlag:** Zweite Seite der Anleitung („Schrott“, „Ausbau und Viertel“, „Gegner-Tricks“), am Ende ein Tipp je Gegner.  **Aufwand:** M

### F6 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Im geführten Lauf bringt der Würfel in Welle 3 dieselben Karten und kostet Schrott.  **Beleg:** 4× gewürfelt: Laden gleich, Schrott 20 → 11 (erster Wurf gratis). `wuerfeln()` gibt bei Führung den festen Laden zurück, die Taste ist nur bis Welle 2 versteckt (:3009).  **Folge für Spieler:** Der erste Versuch mit dem Würfel wirkt kaputt.  **Vorschlag:** Fester Laden nur beim ersten Angebot.  **Aufwand:** S

### F7 | Schwere: mittel | Art: Bedienung | Status: belegt
**Was:** Die Hinweise passen nicht zum Bild.  **Beleg:** „Tipp WELLE 1 LOS“ – Taste heißt „LOS“. „Tipp NOTSTROM“ – dort sind nur Kopf und Balken ohne Wort; bei PATCH heißt die Fähigkeit Notflicken, der Hinweis bleibt. „Die Linien zeigen, wer schießt“ – es sind Punkte. Die Sprechblase verdeckt die Vorschau „NÄCHSTE“ (`v2_start`).  **Folge für Spieler:** Der Neuling sucht Tasten, die es nicht gibt.  **Vorschlag:** Texte angleichen, Zieltaste pulsieren lassen, Fähigkeitsname auf die Taste.  **Aufwand:** S

### F8 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Viele Tippziele sind zu klein.  **Beleg:** Pause und „?“ 30×30 dp, Schilder für BIOS/Chips 17 dp hoch, Laden-Griff 15 dp, Vorschau-Zeile 27 dp, Sechseck 46 dp breit. Auf 9:16 schrumpft alles auf 82 % (Zeichenfläche 1316×2340): Sechseck etwa 38 dp, Pause etwa 25 dp. Schrift: Rechenkarte 30 px = 11 dp, Pfeiltexte 26 px = 10 dp, „WACKELT“ 22 px = 8 dp.  **Folge für Spieler:** Dicke Finger und schwache Augen haben Mühe.  **Vorschlag:** Tippflächen unsichtbar auf 48 dp vergrößern, Schrift mindestens 12 dp; auf 9:16 die Breite fest lassen.  **Aufwand:** M

### F9 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Der Rechenkarte fehlt bei starken Türmen das Ergebnis.  **Beleg:** Platz für 8 Zeilen; Bolzer III mit 5 Nachbarn hat 11, weggelassen werden „= Schaden“, „× Takt“, „= Schaden/s“. Bei Akku (`g2_akku`) und Magnet überdecken sich Wort und Zahl.  **Folge für Spieler:** Gerade beim besten Turm fehlt die wichtigste Zahl.  **Vorschlag:** Ergebnis groß in die Kopfzeile, Rest darunter.  **Aufwand:** S

### F10 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** BIOS und Vorschau stimmen nicht überein.  **Beleg:**
- BLINDFLUG: Tipp auf die Vorschau öffnet trotzdem die volle Gegnerliste.
- GEDRÄNGE: Vorschau Welle 8 zeigt 19, es kommen 31.
- NEBENLEITUNG vor Welle 11: Spur C ist zu, die Zusatzgegner laufen über A, „Beute auf Spur C ×3“ greift nicht.

**Folge für Spieler:** Nachteile umgehbar oder versteckt.  **Vorschlag:** Eine gemeinsame Zählfunktion; NEBENLEITUNG erst mit offener Spur C anbieten.  **Aufwand:** S

### F11 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Pause → Menü → Weiter setzt eine schlechte Welle zurück.  **Beleg:** Nach 5 Kern-Schaden mitten in Welle 2: Kern wieder 20, Welle neu.  **Folge für Spieler:** Schummeln möglich; wer nur kurz ins Menü will, verliert die Welle ohne Warnung.  **Vorschlag:** Welle im Speicher behalten oder Hinweis „Welle beginnt neu“.  **Aufwand:** M

### F12 | Schwere: mittel | Art: Bedienung | Status: belegt
**Was:** Werk-Karten sehen immer „gewählt“ aus.  **Beleg:** Schrottsammler mit vollem Bernstein-Rahmen neben der wirklich gewählten Karte (`karte3_anfang`). Im Archiv ist das schon gelöst.  **Folge für Spieler:** Unklar, welche Karte gesetzt wird.  **Vorschlag:** `_nicht_amber` auch in Hand und Laden-Blatt.  **Aufwand:** S

### F13 | Schwere: mittel | Art: Text | Status: nachgestellt
**Was:** Falsche Werte auf Karten.  **Beleg:** Linse und Scheinwerfer zeigen „1%“ (gemeint: +1 Reichweite, −1 Panzer), Magnet und Tresor „+0“, Entlader Takt „0“. Beim Ziehen steht bei allen 14 freischaltbaren Gebäuden „?“, weil `KURZ` sie nicht kennt.  **Folge für Spieler:** Gute Karten wirken nutzlos.  **Vorschlag:** Eigene Kurzwerte; beim Ziehen das Gebäudebild zeigen.  **Aufwand:** S

### F14 | Schwere: klein | Art: Bug | Status: nachgestellt
**Was:** Das Gegner-Blatt läuft in Welle 16, 17 und 19 in die Tastenleiste (13 Arten, letzte Zeile 66 px unter dem Blatt-Ende).  **Beleg:** :2628 ff.  **Folge für Spieler:** Letzte Art nicht lesbar.  **Vorschlag:** Zeilenhöhe nach Anzahl.  **Aufwand:** S

### F15 | Schwere: klein | Art: Text | Status: belegt
**Was:** Beschreibungen sind ungenau.  **Beleg:** Kurzschluss „sprengt die erste Sperre“, macht aber 40 Schaden (Schott II behält 50/90). Notflicken „alle Sperren voll“, zerstörte nur halb. LOOP, GATE und NULL wirken bei Bossen schwächer, ohne es zu sagen. Halbe Sätze im Archiv: „Takt +%“, „Panzer dort −“.  **Folge für Spieler:** Falsche Erwartung.  **Vorschlag:** Texte nachziehen.  **Aufwand:** S

### F16 | Schwere: klein | Art: Text | Status: belegt
**Was:** Begriffe schwanken.  **Beleg:** „Flicken“ meint Kern, Sperren und Notflicken; „Lücke“ ist im Bau ein ungedecktes Feld, am Ende der Schaden je Spur; „Haken:“ (Nachteil) klingt wie der Lufthaken; Aufgeben meldet „KERN AUS“. Chip = Kern und Chip = Bonus. Englisch: Viertel = „quarter“ und „district“, Karte = „map“ und „card“, Stufe = „tier“ und „level“, „every 3th shot“.  **Folge für Spieler:** Verwirrung.  **Vorschlag:** Wortliste festlegen: „Nachteil:“, „Kern“ statt „Chip in der Mitte“.  **Aufwand:** S

### F17 | Schwere: klein | Art: Bedienung | Status: belegt
**Was:** Verkaufen geht mit einem Tipp, direkt neben Ausbau; zurücknehmen nur 3 s lang über eine 27 dp hohe Taste.  **Beleg:** :2516, :3380.  **Folge für Spieler:** Fehltipp kostet ein Gebäude.  **Vorschlag:** Rücknahme bis LOS.  **Aufwand:** S

## So habe ich geprüft
- Bildschirm-, Lauf-, Wellen- und Datencode sowie die Sprachdateien gelesen, rund 25 Bilder angesehen.
- Eigene Skripte in `rev/arbeit/wacht_bedienung/`: Zurück-Taste mit Gegenprobe, Laden, Chips, BIOS, Rechenkarte, Tippziele, Textbreiten (de und en).
- „Ring offen“ steht nur noch im Code und in der Sprachdatei; ohne Ringe erscheint es nicht.
- NICHT geprüft: echtes Handy, echte Finger, Farbenblind-Simulation, Endlos, hohe Stufen im Spiel. Der Bot kam nur bis Welle 16. dp gerechnet mit 1080 px = 411 dp.
