# Passen Bits & Bolts und WACHT zueinander und nach außen?
## Kurzurteil
In den Apps passt es gut: Startseite, Einstellungen, Roboterwahl, Statistik und Werkstatt sind klar aus derselben Reihe, der Baukasten ist gleich. Nach außen passt es nicht: Die Website zeigt bei beiden Spielen einen alten Stand, bei Amps & Arcs sogar ein anderes Spiel. Dazu ist der Name von WACHT ungeklärt, und Website, Store-Text und Vorspänne erzählen verschiedene Fassungen der BABEL-Familie.

Note Bits & Bolts: 8/10 (App und Store stimmig, nur die Website ist alt)
Note WACHT: 6/10 (Menüs passen, aber Name, Farbe, Vorspann und Außenauftritt nicht)

Note: 7/10 (innen fast aus einem Guss, außen veraltet)

Belegbilder: `rev/arbeit/stil_aussen/belege/`: `1_startseite.png`, `2_roboterwahl.png`, `3_name.png`, `4_byte.png`, `5_website_wacht.png`, `6_website_bnb.png`.

## Gut
- **Startseite fast deckungsgleich** – gleiche Knöpfe an gleicher Stelle. Die LED-Leisten von fünf der sieben Knöpfe weichen höchstens 1 Farbwert ab (z. B. Rangliste #bc89f2 / #bc89f1), Höhenlage höchstens 2 Bildpunkte Unterschied. Bild 1.
- **Baukasten nicht auseinandergelaufen** – `babel_look.gd`, `gehaeuse.gd`, `glas_box.gd` sind byte-gleich. `babel_link` ist bis auf Zeilenenden gleich, das `.aar` ebenso. WACHT fehlen nur `babel_vorspann.gd`, `babel_welt.gd` und `look_tests.gd`.
- **Dieselben Roboter** – acht verglichene Bilder (BYTE, OKTA, GATE, HEXA, MIRA, NULL, VOLT, XOR) sind byte-gleich.
- **App-Icons sind Geschwister** – gleicher Chip, gleicher Aufbau, und beide zeigen das heutige Spiel (LED-Raster, Sechsecke).
- **Store-Bilder von B&B** – aktueller Look, 42 Roboter, passend zu 1.5.0.
- **Darf verschieden bleiben** – Titelfarbe je Spiel, Suchscheinwerfer statt Lichtstrahl, lila Platine, Sechseck-Bühne, Symbole statt Wörter als Archiv-Reiter, „Üben“ gegen „Anleitung“ (es sind verschiedene Dinge).

## Funde
### F1 | Schwere: hoch | Art: Grafik | Status: belegt | Spiel: WACHT
**Was:** Die Website-Seite Amps & Arcs beschreibt und zeigt das alte Spiel: zwölf Wellen, vier Steckkarten, 27 Roboter als Türme, Funken, Bahnen von Kupfer bis Graphen. Heute sind es 20 Wellen, 3 Karten, 12 Roboter, Gebäude auf Sechsecken und Schrott.  **Beleg:** `babel/amps-and-arcs/index.html`, `babel/img/aa_01–08.jpg` (Stand 08.12.), Bild 5. „Wacht“ steht nur unter `konzepte/`.  **Folge für Spieler:** Wer die Seite liest, erwartet ein anderes Spiel. Noch passt sie zur Store-Fassung 0.21.1, mit dem Update ist alles falsch.  **Vorschlag:** Neue Seite vorbereiten und am Tag des Updates tauschen. Bis dahin ein Satz: „Wird gerade neu gebaut“. Die Datenschutzseite gleich mitprüfen: Sie nennt Google-Rangliste und Lacke, beides hat WACHT noch nicht.  **Aufwand:** M

### F2 | Schwere: hoch | Art: Text | Status: belegt | Spiel: WACHT
**Was:** Drei Namen für ein Spiel. App-Name, Vorspann, Website und B&B sagen „Amps & Arcs“, die Startseite sagt „Wacht“, Konzept und README „WACHT“.  **Beleg:** `export_presets.cfg:44`, `ui/babel_intro.gd:25`, `wacht_bildschirm.gd:1285`; Englisch bleibt „Wacht“ (`wacht_sprache_en.gd:160`); Bild 3.  **Folge für Spieler:** Man tippt auf „Amps & Arcs“, sieht im Vorspann „Amps & Arcs“ und landet bei „Wacht“. Auf Englisch sagt das Wort nichts. Ohne „A“ geht auch das Wort BABEL nicht auf.  **Vorschlag:** Auf der Startseite groß „Amps & Arcs“, darunter „Tower-Defense mit kleinen Robotern“. „WACHT“ nur als interner Arbeitsname. Auch `"title": "Wacht"` in Zeile 415 anpassen.  **Aufwand:** S

### F3 | Schwere: hoch | Art: Grafik | Status: belegt | Spiel: B&B
**Was:** Die Website-Seite zeigt B&B im Stand von 1.2.3: altes grünes Icon, alter Look, alte Roboterfiguren, „22 Roboter und fünf Geheime“. Store und App: 42 Roboter, neues Icon. Punkte und Boss-Regeln (1.5.0) fehlen.  **Beleg:** `babel/img/bnb_01–08.jpg`, `icons/bits-and-bolts.png`, `babel/index.html` („22 Roboter“); `store/de/listing.md` („42 Roboter“); Bild 6.  **Folge für Spieler:** Von der Website zum Store wechseln Icon und Look, das wirkt wie zwei Spiele. Die Seite verkauft das Spiel unter Wert.  **Vorschlag:** Die acht fertigen Store-Bilder und das neue Icon übernehmen, Zahlen und Figuren neu aus `make_babel.py`.  **Aufwand:** M

### F4 | Schwere: mittel | Art: Text | Status: belegt | Spiel: beide
**Was:** Es gibt drei Fassungen der Familie. Website: fünf Spiele mit „Bots & Buddies“, ohne Bots & Boots und ohne Werkstatt als Spiel. Store-Text und Vorspann von B&B: drei Spiele (B&B, Bots & Boots, Werkstatt). Vorspann von WACHT: die alten fünf, B&B mit altem grünen Logo.  **Beleg:** `babel/index.html`; `listing.md` „Ein alter PC, drei Spiele“; `addons/babel_look/babel_welt.gd:26`; `Amps-and-Arcs/ui/babel_intro.gd:22–32`; Bild `wacht/v_6200.png`.  **Folge für Spieler:** Wer zwei Spiele hat, sieht zwei verschiedene BABEL-Welten. In der von B&B kommt Amps & Arcs nicht vor.  **Vorschlag:** Eine Liste festlegen (Vorschlag: B&B, Bots & Boots, Amps & Arcs, Werkstatt), in `babel_welt.gd` eintragen und diese Datei auch in WACHT benutzen.  **Aufwand:** M

### F5 | Schwere: mittel | Art: Grafik | Status: belegt | Spiel: WACHT
**Was:** BYTE sieht in einem Spiel dreimal anders aus: im Vorspann die alte breite Figur, als Sprecher im ersten Lauf ein Strichkopf, sonst die heutige Figur.  **Beleg:** Bild 4; `assets/babel/byte.png` ist nicht `assets/robots/byte.png`; `wacht_bildschirm.gd:2796–2804`. B&B nimmt im Vorspann die heutige Figur (`babel_intro.gd:89`).  **Folge für Spieler:** Gerade in den ersten Minuten erkennt man die Hauptfigur nicht wieder.  **Vorschlag:** An beiden Stellen `assets/robots/byte.png` nehmen. `_robo_kopf` (Zeile 1524) wird nirgends aufgerufen und kann weg.  **Aufwand:** S

### F6 | Schwere: mittel | Art: Grafik | Status: belegt | Spiel: WACHT
**Was:** Welche Farbe hat das Spiel? Vorspann, Website und BABEL-Karte in B&B: Rot (#FF5252). Startseite und Icon-Beinchen: Grün. Grün steht auf der Website für Bots & Buddies.  **Beleg:** Bild 3; `Bits-and-Bolts/core/babel.gd:10`; `wacht_bildschirm.gd:1285`.  **Folge für Spieler:** Der Vorspann wirkt wie von einem anderen Spiel, rotes Leuchten um einen grünen Chip.  **Vorschlag:** Rot als Titelfarbe und für die Beinchen; Grün bleibt für Start-Knopf und Kern. Alternativ überall Grün, dann auch in B&B und Website.  **Aufwand:** S

### F7 | Schwere: mittel | Art: Bedienung | Status: belegt | Spiel: WACHT
**Was:** WACHT schreibt kleiner als die Reihe. Der Baukasten nennt 44 als „klein“. In WACHT stehen etwa 100 von 144 gezählten Schriftgrößen darunter, bis hinab zu 22. B&B nutzt seine festen Größen 44/56/84/124.  **Beleg:** Zählung mit `arbeit/stil_aussen/mess.py`; `addons/babel_look/README.md`; `Bits-and-Bolts/ui/style.gd:249`. Bild 2: Beschreibungen 36, Spruch 34.  **Folge für Spieler:** Texte sind auf dem Handy mühsamer zu lesen, obwohl in der Roboterwahl unten viel Platz frei ist.  **Vorschlag:** Menüs auf 44/56/84 bringen, im Spiel mindestens 32.  **Aufwand:** M

### F8 | Schwere: mittel | Art: Text | Status: belegt | Spiel: beide
**Was:** Gleiche Sache, andere Wörter: Run/Lauf, „Run abbrechen“/„Lauf aufgeben“, Errungenschaften/Erfolge, „28.12. 00:49“/„2026-12-27“. Auf Englisch heißt es in beiden „Run“.  **Beleg:** `de.json:193, 329, 599`; `wacht_bildschirm.gd:1308, 2861, 1080`; `bnb/05_verlauf.png`, `wacht/verlauf.png`.  **Folge für Spieler:** Kleine Stolperer, besonders auf sonst gleichen Seiten.  **Vorschlag:** „Run“ für beide (steht im Store von B&B), dazu „Errungenschaften“, „abbrechen“ und das Datum wie in B&B.  **Aufwand:** S

### F9 | Schwere: klein | Art: Grafik | Status: belegt | Spiel: WACHT
**Was:** Die Kopfzeile ist nachgebaut, aber nicht gleich: Taste 120 statt 132, Titel 76 statt 84, Rubrik 40 statt 44, Seitenrand 40 statt 56. Am PC sitzt sie rund 40 höher. Die Leiste der Zurück-Taste leuchtet heller (156 gegen 88). In WACHT selbst ist der Rand mal 40, mal 54.  **Beleg:** `wacht_bildschirm.gd:793–804, 1299`; `main.gd:7–8, 1813`; `style.gd:249–255`; Bild 2.  **Folge für Spieler:** Fällt nur beim Wechsel zwischen den Spielen auf.  **Vorschlag:** Werte von B&B übernehmen, Rand überall 56.  **Aufwand:** S

### F10 | Schwere: klein | Art: Grafik | Status: belegt | Spiel: WACHT
**Was:** Im Verlauf ist ein Sieg grün mit Leiste, in B&B Bernstein mit Rahmen. Im Lauf stehen Tasten in Großbuchstaben (LOS, NEHMEN, BRETT), in den Menüs und in B&B normal.  **Beleg:** `wacht/verlauf.png`, `wacht/w7_chip.png`, `bnb/16_modulwahl.png`.  **Folge für Spieler:** Menü und Spiel wirken in WACHT wie zwei Handschriften.  **Vorschlag:** Normale Schreibweise überall, Sieg in Bernstein.  **Aufwand:** S

### F11 | Schwere: klein | Art: Technik | Status: belegt | Spiel: WACHT
**Was:** Die Einstellungen zeigen „Version 0.21.1“, dieselbe Nummer wie das alte Spiel im Store. Auch der Code 47 ist gleich.  **Beleg:** `project.godot:15`, `export_presets.cfg:41`, Tag `archiv/licht`; `wacht/e1_einstellungen.png`.  **Folge für Spieler:** Rückmeldungen lassen sich nicht zuordnen. Ein Upload mit Code 47 würde abgelehnt.  **Vorschlag:** Eigene Nummer, zum Beispiel 1.0.0-test.  **Aufwand:** S

### F12 | Schwere: klein | Art: Idee | Status: belegt | Spiel: WACHT
**Was:** Die Welt sagt „Keine Bedrohung. Kein Feind“, Störungen sind „wie Wetter“. WACHT spricht von „Gegner“, „Kampf“, „Gefährlichster Gegner“. Auf Englisch heißt es passend „Glitches“.  **Beleg:** `babel/index.html`, `wacht_sprache_en.gd:89–116`, `wacht/stat.png`.  **Folge für Spieler:** Weniger gemütlich als nötig.  **Vorschlag:** „Störung“ statt „Gegner“, wo es kurz genug bleibt.  **Aufwand:** S

## Passt der Stil zur Welt?
Ja. Dunkles Gehäuse, Lampenlicht, Leiterbahnen und Pixel-Roboter erzählen in beiden Spielen denselben alten PC. B&B ist ruhiger, weil der Roboter immer mitspielt. In WACHT sind die Roboter auf der Startseite stark, im Lauf bleibt nur ein kleines Bild auf der Fähigkeits-Taste. Etwas mehr Roboter im Lauf würde die Reihe stärken.

## So habe ich geprüft
- Bilder gleich groß gerechnet und nebeneinander verglichen (Start, Einstellungen, Roboterwahl, Archiv, Statistik, Verlauf, Spiel, Auswahlblatt); Farben und Lagen an den Bildern gemessen, Maße im Code gelesen.
- `addons/` beider Repos und die Logos über Prüfsummen verglichen.
- Website und Store-Ordner im lokalen Stand gelesen, Bilder angesehen.
- Pause: B&B hat keinen eigenen Pause-Bildschirm unter den Bildern, daher kein Vergleich. Rangliste und Werkstatt nur über Übersicht und Code.
- NICHT geprüft: Live-Website, echter Play-Store-Eintrag, Handy, englische Außentexte, Vorspann von B&B in Bewegung (nur Code), Store-Video.
- Die Kartenansicht im Store-Bild 4 von B&B ist noch ohne Wege. Das ist richtig, solange die neue Karte nicht veröffentlicht ist; danach neu aufnehmen.
