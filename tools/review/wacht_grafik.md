# WACHT: Grafik und Stil im Spiel
## Kurzurteil
Das Brett ist der stärkste Teil: Platine, Kupferbahnen, Klötze und kleine Maschinen haben eine eigene Handschrift, und die drei Karten sind sofort zu unterscheiden. Unfertig wirkt es dort, wo noch Reste des alten Looks stehen (Kürzel „BOL“, Pfeil-Symbole, Strichgesicht) und wo Texte übereinander liegen. Die Farben sind schön, haben aber mehrere Bedeutungen; Gold und Rot stören beim Spielen am meisten.
Note: 7/10 (starkes Brett, aber Farbregeln und Beschriftung sind noch nicht sauber)

## Gut
- **Karten 1–3** – Lila, Blau, Grau mit Kupferkante, dazu eigene Buchsen (Klinke, RJ45, VGA) und eigene Lichtpunkte. Keine Verwechslung möglich (`w5_welle`, `karte2_welle`, `karte3_welle`).
- **Lila gegen Magenta** – funktioniert. Der Krabbler läuft auf fast schwarzem Lack (Kontrast 5,7:1), nicht auf den lila Feldern. Auf einem Feld wären es nur 2,0:1.
- **Kern** – einziges grünes Feld mit Schein, in der Mitte, wird bei wenig Leben rot (`x1`).
- **Leer, Schrott, Gebäude, Weg** – leere Felder sind glatt, Schrott hat eine gedämpfte Kiste, Gebäude eine helle Kante und eine leuchtende Maschine. Auch in Welle 13 klar (`x0`–`x2`).
- **Familien auf dem Brett** – der ganze Klotz trägt die Farbe, dazu hat jede Maschine eine eigene Form.
- **Platzieren** – unpassende Felder werden dunkel statt neuer bunter Ränder (`f3_banner`, `w3_laden`). Ruhig und klar.
- **Menü, Statistik, Einstellungen** – gleiche Abstände, nichts abgeschnitten, auch in 9:16 und Englisch.

## Funde
### F1 | Schwere: hoch | Art: Grafik | Status: belegt
**Was:** Gold heißt „ausgewählt“ und zugleich „Werk“. Jede bezahlbare Werk-Karte sieht dauerhaft ausgewählt aus. In `w3_laden` haben Stachelmatte (wirklich gewählt) und Sicherung (nicht gewählt) denselben dicken Rahmen. Auch das Infofeld von Werken und das Chip-Blatt bekommen ihn. **Beleg:** `wacht_bildschirm.gd:933-938` (reines Amber = dicker Rahmen), Hand-Karten in `_zeichne_hand`; im Archiv ist es mit `_nicht_amber` (Z. 1191) schon gelöst. Bild `2_amber_werk_oder_gewaehlt.png`. **Folge für Spieler:** Man sieht zwei gewählte Karten; nur das leichte Anheben (16 px) hilft. **Vorschlag:** `_nicht_amber` auch in Hand, Infofeld und Chip-Blatt. Besser: „gewählt“ überall heller Rahmen (TEXT), wie bei der Roboterwahl. **Aufwand:** S

### F2 | Schwere: hoch | Art: Grafik | Status: belegt
**Was:** Zwei Bildsprachen für dieselbe Sache. Der Bolzer ist auf Brett und Karte eine Maschine, in Archiv, Infofeld und Legende ein roter Pfeil, beim Ziehen nur das Kürzel „BOL“. Die Legende zeigt eine dicke Kupferbahn und einen durchgehenden roten Rand; im Spiel sind es drei dünne Bahnen und ein gestrichelter Rand. BYTE ist im geführten Lauf ein Strichgesicht statt des Pixel-Roboters. **Beleg:** Z. 2698, 2572, 1204, 2826-2841, 2795-2803; Bild `6_zwei_bildsprachen.png`. **Folge für Spieler:** Gerade im ersten Lauf passt das Erklärte nicht zum Gesehenen. **Vorschlag:** überall `_maschine_pixel` und das echte BYTE-Bild; in der Legende Ausschnitte wie auf dem Brett. **Aufwand:** M

### F3 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Rot heißt eigener Turm, Reichweite, Lücke ohne Turm, Gegner, zu teuer und Abriss. Beim Ziehen eines Turms ist die rote Fläche gut (Reichweite), direkt danach ist die rote Fläche auf der Spur schlecht (Lücke). Beide nutzen `FAM.wacht` mit fast gleicher Deckkraft (0,12–0,14 und 0,13). **Beleg:** Z. 1829, 1837, 1992; `v3_ziehen` gegen `v4_gesetzt`. **Folge für Spieler:** Die wichtigste Warnung ist nicht eindeutig. **Vorschlag:** Reichweite hell/weiß zeigen, Rot auf dem Brett außer Türmen nur für Gefahr. **Aufwand:** S

### F4 | Schwere: mittel | Art: Bug | Status: belegt
**Was:** Texte liegen übereinander.
- Akku: „max 5)“ und der Wert „+0“ stehen aufeinander. Das Wort hat rund 362 px, Platz sind 340. „Bremsspule daneben: gegen Gebremste“ ist noch länger (Verdacht, kein Bild).
- Sammler: „+1 Schrott“ verdeckt „+6 je Welle“.
- Endblatt: Der Titel ragt 28 px über die Blattkante (Titel ab y 1122, Blatt ab 1150).

**Beleg:** Z. 2583-2597, 745, 1899/1914; `g2_akku`, `v5_pfeile`, `e1_sieg`; Bild `1_text_ueberlappt.png`. **Folge für Spieler:** Werte unlesbar, wirkt unfertig. **Vorschlag:** Wert rechtsbündig ans Spaltenende, lange Wörter kürzen; Ertrag bei Auswahl nur im Infofeld; Ende mit `y + 10` statt `y - 30`. **Aufwand:** S

### F5 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Der Lufteinlass kollidiert mit anderem. Auf Karte 3 liegt er auf einem Baufeld: Steht dort ein Gebäude, verschwindet das Gitter, und „LUFT“ klebt auf dem Kühler. Auf Karte 2 steht das „B“ der Spur mitten im Luftgitter. **Beleg:** `karte3_bau`, `karte2_bau`; Z. 1819; Bild `3_luft_und_kartenname.png`. **Folge für Spieler:** Woher Flieger kommen, ist auf Karte 3 nicht mehr zu sehen. **Vorschlag:** Gitter an den Plattenrand außerhalb der Felder setzen. **Aufwand:** S

### F6 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Viele Spieltexte sind sehr klein: WACKELT, STOPP und Panzerzahl 22 px (8,4 dp), Wirkungspfeile, Schaden und Kartennamen bei fünf Karten 26 px (9,9 dp), Gegnertexte 28 px (10,7 dp). Der Baukasten nennt 44 px als kleinste Größe; WACHT benutzt 24 feste Größen von 22 bis 130. **Beleg:** Auszählung aller `_text`-Aufrufe; `babel_look/README.md`. Graue Schrift hat meist 5–6:1, der Spruch auf dem Lichtkegel nur 4,3:1, der Buchstabe einer geschlossenen Spur 1,4:1. **Folge für Spieler:** Auf dem Handy anstrengend, Schadenszahlen kaum lesbar. **Vorschlag:** nichts unter 30 px (11,4 dp), auf fünf bis sechs Größen beschränken. **Aufwand:** M

### F7 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Farbenblindheit (Simulation): Türme und Sperren fallen bei Rotblindheit fast zusammen (Farbabstand der Klötze 7 statt 30), Netz und Schrottfeld bei Grünblindheit (4 statt 33). Das Warnrot der Lücke wird zu dunklem Oliv. **Beleg:** Messung in `w5_welle`; Bild `5_farbenblind_normal_deutan_protan.png`. **Folge für Spieler:** Es bleibt spielbar, weil die Maschinen verschieden aussehen, aber die Familie ist nicht mehr auf einen Blick da. **Vorschlag:** Klötze stärker in der Helligkeit trennen oder je Familie ein kleines Eckzeichen. **Aufwand:** M

### F8 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Gegner sind klein und werden von ihren Schildern verdeckt. Normale Gegner sind höchstens 48 px (18 dp) breit; darauf liegen das Eigenschafts-Zeichen (28 px), die Panzerzahl (24 px) und ein Lebensbalken. Der Rostfleck hat fast die Farbe der Kupferbahn (Abstand 14, Kontrast 1,2:1; Krabbler: 79). **Beleg:** Z. 2204-2242, 2368; `karte2_welle`; Bild `4_gegner_pixelgroessen.png`. **Folge für Spieler:** In Gruppen erkennt man eher Schilder als Gegner. **Vorschlag:** Panzerzahl nur bei Auswahl oder als Umriss, Zeichen über den Lebensbalken, Rostfleck dunkler mit hellem Rand. **Aufwand:** M

### F9 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Pixelgrößen mischen sich. Regel: 1 Pixel = 4 px. Maschinen und Krabbler halten sie ein, Staubflocken haben 2, Eliten 6, Bosse 8, Symbole 2 bis 5. Dazu kommen glatte Kreise, dünne Linien und ein Haken aus einer glatten Ersatzschrift. **Beleg:** Z. 2219, 860, 2235, 1202; `f2_liste`; Bild `4_gegner_pixelgroessen.png`. **Folge für Spieler:** Eliten und Schilder wirken aufgeklebt. **Vorschlag:** Eliten als eigenes, größeres 4er-Bild; Symbole nur mit 2 oder 4; Schilder und Haken als Pixelbild. **Aufwand:** M

### F10 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** Kleinere Farbbrüche. „Sperren“ ist bei den Robotern grün, sonst stahlgrau (Z. 1387 gegen 20). Die Fähigkeit ist in der Auswahl violett, in der Welle cyan (Z. 876). Ausbaustufe II ist grün, Schwierigkeit 2 cyan. Das Klebefeld nutzt schon auf Stufe I das Grün von Stufe II. **Beleg:** `s1_wahl`, `w5_welle`, `wacht_maschinen.gd:15-25`. **Folge für Spieler:** Farben lassen sich schlechter lernen. **Vorschlag:** eine Farbtabelle festlegen; Schwierigkeit neutral färben. **Aufwand:** S

### F11 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** Kartenname und „SPUR C OFFEN“ liegen 2,5–3 s mitten auf der Spur und verdecken bis zu drei Felder; Lichtscheine brennen durch die Schrift (`karte3_bau`: „GRAFIKKARTE“). Dass der Name in den Bildern noch in Welle 9 steht, kommt vom Bildwerkzeug. **Beleg:** Z. 447, 535, 653; Bild `3_luft_und_kartenname.png`. **Vorschlag:** in den freien Streifen über dem Brett (y 260–345) setzen. **Folge für Spieler:** kurz verdeckte Sicht. **Aufwand:** S

### F12 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** Blätter sind schlecht gefüllt: BIOS 39 % leer, Gegnerliste 47 %, während deren Text klein ist. Gegnerbilder kleben am Rand (x 22, Blatt beginnt bei 20). „KARTE“, „EPISCH“ stehen weder rechtsbündig noch am Rand. Aktive Reiter sehen auf drei Seiten verschieden aus. **Beleg:** `w6_bios`, `karte2_gegnerinfo`, `a_gebaeude`, `stat`, `wahl`; Z. 709, 2654, 1703. **Folge für Spieler:** wirkt nicht ganz fertig. **Vorschlag:** Blatthöhe nach Inhalt oder größere Schrift; Bilder 30 px einrücken; ein Reiter-Stil. **Aufwand:** M

## So habe ich geprüft
- Alle Bilder in `rev/wacht` einzeln angesehen; die sechs Zeichen-Skripte und den Baukasten gelesen, `wacht_bildschirm.gd` in den betroffenen Teilen.
- Kontraste, Farbabstände (CIE76) und Farbenblindheit (Machado) mit PIL gemessen: `rev/arbeit/wacht_grafik/mess.py`. Messungen am Bild enthalten Röhreneffekt und Rundung; dp gilt für 1080 px = 411 dp.
- Bildbelege: `rev/arbeit/wacht_grafik/belege/`.
- NICHT geprüft: echtes Handy, Bewegung und Flackern, „glatter“ Look, Gebäude ab Stufe III, volle Welle auf Karte 2/3, Bosse außer einem, Kampf in 9:16, Spieltexte auf Englisch. Godot nicht gestartet.
