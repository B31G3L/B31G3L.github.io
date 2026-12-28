# Bits & Bolts: Grafik und Stil im Spiel
## Kurzurteil
Der Look „Lichtkasten“ ist eigenständig und hält auf fast allen Bildschirmen: dunkles Gehäuse, eine Schrift, eine Sorte Rahmen, gute Roboter. Schwach sind drei Dinge: die neue Übertakten-Zeile ist abgeschnitten, Farben bedeuten je Bildschirm etwas anderes, und die eigene Regel „1 Pixel = 4 Bildpunkte“ gilt bei kleinen Bildern nicht. Karte und Modulfenster passen vom Stil her, die Karte ist aber sehr klein gesetzt.

Note: 7/10 (starker, stimmiger Grundstil; bei Farben, Pixelgrößen und den neuen Teilen fehlt der letzte Durchgang)

Größenangaben „px“ meinen die Spielbreite 1080. Die Bilder sind halb so groß.

## Gut
- **Roboter** – klare Formen, ein Lichtrand, sofort zu unterscheiden, auch in Grau (`11_archiv_bots`, `12_neuer_run`).
- **Raster gut lesbar, auch ohne Farbe** – 1 = volle helle Scheibe mit Ziffer, 0 = Ring mit Ziffer, leer = dunkel. Die 0 hat Kontrast 12,2:1 (`20_raetsel_BYTE`).
- **Texte zum Lesen sind kräftig** – Tipptext gemessen 11,9:1, normale Tastenschrift 12,8:1, Amber 8,8:1 (aus den Farbwerten).
- **Jeder Roboter färbt sein Rätsel** – LEDs, Akku und Hintergrundmotiv ändern sich, der Aufbau bleibt. ERROR bekommt gelbe LEDs, damit Rot nicht wie ein Fehler aussieht (`style.gd`, `LED_OVERRIDE`).
- **Modulfenster** (`16_modulwahl`) – Symbol, Name, Wirkung in ruhigen Karten, passt genau zum Rest. Die Modul-Symbole haben dieselben Tonstufen und Umrisse wie die Regel-Symbole.

## Funde
### F1 | Schwere: hoch | Art: Grafik | Status: belegt
**Was:** Bei Stufe 5 sind die Tasten – und + der Übertakten-Zeile unten abgeschnitten. Die Zeile darunter, die sagt, was der Schritt bringt, ist gar nicht zu sehen.  **Beleg:** `13_neuer_run_uebertakten` und englisch ebenso; sichtbar sind 45 von 66 Bildpunkten Tastenhöhe (68 %). Ausschnitt `b1_uebertakten_abgeschnitten.png`. Ursache: Alles über dem Startknopf liegt in einem Scrollfeld (`main.gd:1961`, `_oc_row` `main.gd:2263`). Das passiert schon auf dem hohen Format 1080×2340.  **Folge für Spieler:** Die Neuheit sieht kaputt aus, und man stellt etwas ein, ohne die Wirkung zu lesen.  **Vorschlag:** Bei Stufe 5 „Zuhause“ und „Keine Zusatzregel“ weglassen oder die Robotergalerie eine Reihe kürzer machen, damit Zeile und Wirkung ganz passen.  **Aufwand:** S

### F2 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Farben haben keine feste Bedeutung.  **Beleg:**
- Rot = Üben (Startseite), Ereignis, Stufe 4, Fehler, Zwischenrechner auf der Karte.
- Amber = Auswahl, Regel, Modul, Stufe 5, Verlauf-Taste.
- Cyan = Archiv-Taste, Hinweis, Stufe 2, Werkbank.
- Ein Modul ist auf der Karte cyan (`run_map.gd`, `_color` „b“), im Fenster und im Archiv amber.
- In der Roboterwahl trägt eine Kachel zwei Farben zugleich: Rahmen = höchste geschaffte Stufe, Leiste = Art. OKTA hat einen roten Rahmen (Stufe 4) und eine blaue Leiste (Hinweis), direkt unter dem roten Filter „Ereignis“. Eine Erklärung des Rahmens steht nicht da. Beim gewählten Roboter verschwindet die Stufenfarbe (`b3_roboterkacheln.png`, `robot_gallery.gd`, `_panel`).

**Folge für Spieler:** Man liest OKTA als Ereignis-Roboter; Farben helfen nicht beim Lernen.  **Vorschlag:** Farbe nur für die Art. Die geschaffte Stufe als kleine Zahl auf die Kachel (die Zahl „+5“ gibt es dort schon). Module überall amber. Auf der Startseite die sechs Nebentasten in einer ruhigen Farbe, nur „Run starten“ grün.  **Aufwand:** M

### F3 | Schwere: mittel | Art: Bug | Status: belegt
**Was:** Die Symbole in den Regel-Pillen über dem Raster sind nur halb so groß wie geplant.  **Beleg:** `rule_box.gd`, `_add`: Der Kommentar verspricht 48 px, aber `icon_max_width` verkleinert nur, und die Textur hat 24 px. Gemessen in `22_endgegner`: „Zeichen“ 12×11, „Überspannung“ 6×10, „Funkstille“ 8×7 Bildpunkte (mal 2 = px). „Funkstille“ ist nur ein dunkler Fleck, der größte Teil des Symbols ist Umrissfarbe. Ausschnitt `b4_symbole_punkte_akku.png`.  **Folge für Spieler:** Das Symbol aus Archiv und Karte ist im Rätsel nicht wiederzuerkennen, gerade beim Endgegner.  **Vorschlag:** Textur vorher ganzzahlig auf 48 px vergrößern. „Funkstille“ heller zeichnen.  **Aufwand:** S

### F4 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Die Wegkarte ist zu klein und zu blass gesetzt, und beide Zeilenarten wirken wie zwei Entwürfe.  **Beleg:** Stationsnamen an Gabelungen 34 px, in ganzen Zeilen 56 px (`run_map.gd`, `_row`). „Rätsel“ ist dort samt Punkten 20 px hoch, auf einem 68 mm breiten Bildschirm rund 1,3 mm. Kontrast der kommenden Stationen: Name 4,7:1, „6x6“ nur 3,9:1. Üblich sind mindestens 4,5. Ausschnitt `b2_karte_pixel_linien.png`. Dazu bricht die Kopfzeile um und lässt am Ende ein „·“ stehen (`14_karte_gabelung`).  **Folge für Spieler:** Die Karte ist zum Planen da, aber genau die kommenden Etagen sind am schlechtesten lesbar.  **Vorschlag:** Gabelungen auf 44 px, Text kommender Stationen heller, die Karte lieber scrollen lassen. Die Gegend aus der Kopfzeile streichen, sie steht schon als Überschrift in der Karte.  **Aufwand:** M

### F5 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Pixelgrößen mischen sich, teils mit krummen Faktoren.  **Beleg:** Regel 1 in `addons/babel_look/README.md`: 4 Bildpunkte, nur ganzzahlig. Tatsächlich:

| Stelle | Bildpunkte je Pixel |
|---|---|
| Karten-Symbol ganze Zeile / Gabelung | 3 / 2 |
| Kleine Roboter auf der Karte (40×48 in 32×38) | 0,79 |
| Modul im Rätsel (24 in 52) | 2,17 |
| Symbol bei „Neu!“ (24 in 64) | 2,67 |
| Roboter Galerie / Archiv | 3 / 2 |

Bei 0,79 fällt etwa jede fünfte Pixelreihe weg: MIRAs Augen werden ungleich breit und Umrisse reißen auf (nachgerechnet, `b6_roboter_40_auf_32.png`).  **Folge für Spieler:** Kleine Bilder wirken unsauber neben den scharfen großen.  **Vorschlag:** Karten-Roboter als eigener kleiner Kopf in ganzer Größe oder 40×48, Module auf 48 px, „Neu!“ auf 72 px.  **Aufwand:** M

### F6 | Schwere: mittel | Art: Bedienung | Status: belegt
**Was:** Das Raster springt, wenn ein Tipp aufgeht.  **Beleg:** Oberkante bei GATE 276 → 228 (`20_raetsel_GATE` / `21_tipp_GATE`), also 96 px, über die Hälfte eines Rasterschritts. Bei BYTE 243 → 228.  **Folge für Spieler:** Das Auge verliert die Stelle, und ein schneller Finger kann die Nachbarzelle treffen (Letzteres Verdacht).  **Vorschlag:** Rasterplatz fest halten und die Blase in den freien Raum darunter legen.  **Aufwand:** M

### F7 | Schwere: mittel | Art: Text | Status: belegt
**Was:** Zwei Seiten heißen „Werkstatt“. Die Taste „Roboter“ öffnet „Werkstatt“ (Lacke), die Taste „Werkstatt“ öffnet auch „Werkstatt“ (Rohstoffe).  **Beleg:** `08_babel_werkstatt`, `09_roboter_lacke`.  **Folge für Spieler:** Man weiß nicht, wo man ist.  **Vorschlag:** Die Lackseite „Roboter“ nennen, wie die Taste.  **Aufwand:** S

### F8 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Bei Farbenblindheit fallen Arten und Stufen zusammen.  **Beleg:** Berechnete Farbabstände (Lab, 100 = groß): Ereignis/Fähigkeit 21 statt über 100 (Grünschwäche), Regel/Fähigkeit 23 (Rotschwäche). Die Leiste unter dem Roboter trägt kein Zeichen, der Stufenrahmen auch nicht (`b3_roboterkacheln.png`). Auf der Karte unterscheidet sich „geschafft“ nur durch Farbe und Helligkeit.  **Folge für Spieler:** Die Art ist nur über die Filtertasten mit Wort zu erkennen, das ist ein Umweg.  **Vorschlag:** Vier Formen statt gleicher Leisten (z. B. Strich, zwei Striche, Zacken, Punkte), auf der Karte ein Haken.  **Aufwand:** S–M

### F9 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** ERRORs voller Akku ist knallrot und sieht nach Gefahr aus.  **Beleg:** `20_raetsel_ERROR`, `b4_symbole_punkte_akku.png`; `run_hud.gd`, `_draw_akku` nimmt `ROBOT_COLORS` statt `led_color`.  **Folge für Spieler:** Voll wirkt wie fast leer.  **Vorschlag:** `Style.led_color(_run.bot)` nehmen.  **Aufwand:** S

### F10 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** Bei den Erinnerungen sind gefundene Punkte kleiner als leere und glatt statt pixelig.  **Beleg:** Voll 12, leer 20 Bildpunkte breit (`b4_symbole_punkte_akku.png`). `●`, `○` und auch `∞` fehlen in VT323 (in der Schriftdatei geprüft), es springt eine Ersatzschrift ein. Auf anderen Handys kann das anders aussehen (Verdacht).  **Vorschlag:** Kleine LEDs wie im Raster zeichnen, `∞` als Pixelbild.  **Aufwand:** S

### F11 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** Kleinschrift liegt auf Lichtschlitzen und Lichtstrahl, gesperrte Tasten sind blass.  **Beleg:** Kopfzeile sonst 6,2:1, über dem Schlitz 3,6:1 (`b5_reiter_und_kopfzeile.png`, „hast“). Erklärtexte im Strahl 4,4–4,5:1 (`04`, `08`). „Wähle deinen Weg“ 3,2:1, obwohl das eine Anweisung ist.  **Vorschlag:** Schlitze weiter rechts beginnen lassen; die Anweisung in normaler Schriftfarbe zeigen.  **Aufwand:** S

### F12 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** Kleine Unfertigkeiten.
- Archiv-Reiter: fünf graue Symbole, dazu ein farbiger Roboter und eine Plakette mit eigenem Rahmen im Rahmen (`b5_reiter_und_kopfzeile.png`).
- Die Rohstoffseite ist eine reine Wortliste ohne Bilder, die unteren 46 % sind leer (`08_babel_werkstatt`).
- Das Abzeichen „+1“ liegt auf der Antenne von GATE (`b3_roboterkacheln.png`).
- Zwei Regeln heißen „Spiegel“ (`11_archiv_rules`).
- Schräge Kartenlinien sind glatt gezogen, alles andere hat Pixeltreppen (`b2_karte_pixel_linien.png`).
- Englisch heißt eine Station „Memory › Memory“ (`bnb_en/14_karte_gabelung`).

**Vorschlag:** Zuerst Rohstoff-Symbole und einheitliche Reiter.  **Aufwand:** S je Punkt

## So habe ich geprüft
- Alle 34 deutschen Bilder einzeln angesehen, dazu vier englische (Übertakten, Karte, Belohnung, Roboterwahl).
- Kontraste mit Python aus den Bildern gemessen (hellste 4 % gegen Median, mit Röhrenbild-Streifen) und aus den Farbwerten gerechnet; Farbenblindheit nach Machado simuliert.
- Pixelfaktoren aus Bildgröße und Code gerechnet, Schriftzeichen in der Schriftdatei nachgeschlagen. Gelesen: die genannten Dateien, `board.gd`, `main.gd` und `babel_look` nur in Teilen.
- **Nicht geprüft:** Bewegung und Übergänge, echtes Handy, das Format 1080×1920, die Themes der Geheim-Roboter, der glatte LED-Stil, Endlos-Modus, Endbildschirme. Godot habe ich nicht gestartet.
- Belege: `rev/arbeit/bnb_grafik/belege/` (sechs Bilder, Namen oben).
