# Lines & Loads: Grafik und Animation
## Kurzurteil
Das Spiel wirkt aus einem Guss: gleiche Figuren, gleiche Rahmen, gleiche Schrift und eine klare Bodenfarbe je Laufwerk. Laufen, Arbeiten und Warenflug sind sauber, im Weg der Roboter gibt es keine Sprünge. Schwach ist die Karte dort, wo mehrere Bits zusammenstehen: Sie verdecken sich, und die Blasen verdecken Ware und Gesichter. Dazu kommen abgeschnittene Texte, ein abgeschnittenes Ziel in den Herausforderungen und eine unscharfe Karte im CD-Laufwerk.
Note: 7/10 (starker, einheitlicher Stil; Abzug für Gedränge auf der Karte und mehrere sichtbare Schnittfehler)

## Gut
- **Ein Raster für alles auf der Karte** – Roboter (40×48), Maschinen, Waren (16×16) und Boden (40×40) werden mit demselben Faktor gezeichnet. In den Abschnitten 1, 3 und 4 ist ein Bildpunkt in der Startansicht genau 2×2 Bildschirmpunkte groß.
- **Vier Orte, vier Farben** – Boden grün, blau, lila und braun (gemessene Mittelwerte zum Beispiel 40/57/54 und 40/54/76). Die Böden bleiben dunkel und matt, Roboter und Waren stechen heraus.
- **Laufen ohne Ruckeln** – In vier Messläufen über je 3600 Bilder (6 und 24 Bits, Tempo 1× und 4×) gab es keinen einzigen Sprung im Weg. Ein Schritt gehört immer zu einem Feld, deshalb rutschen die Beine auch bei 4× nicht (Streifen `06_laufen_und_warenflug.png`).
- **Zustände haben eigene Zeichen** – Fehler (rote Blase, Kopf zittert), Laden (blaues Licht, Funken), leerer Akku (dunkel, „z“, roter Blitz) und kein Programm („?“) sind auch ohne Ton zu unterscheiden, solange der Roboter allein steht.
- **Seiten passen zusammen** – Kopfzeile, Rahmen, Tasten und Amber für „gewählt“ sind auf allen Seiten gleich. Der Fortschritt der Laufwerke ist auf einen Blick klar.
- **1080×1920 hält** – Alle geprüften Seiten passen auch auf den kürzeren Schirm. Nichts läuft unten heraus.

## Funde
### F1 | Schwere: hoch | Art: Grafik | Status: nachgestellt
**Was:** Mehrere Bits stehen auf demselben Feld und verdecken sich fast ganz. Sie rücken nur um höchstens 4 Bildpunkte zur Seite und 3 nach unten, bei 40 Bildpunkten Breite. Es gibt nur sechs verschiedene Plätze.
**Beleg:** `ui/werk/werk_karte.gd:481`; Bild `02_stapel_und_blasen.png`. Stand mitten in F7 aus dem Testdurchlauf (7 Bits, 90 Sekunden): in 84 % der Bilder eine Überdeckung, im Mittel 24 % der Bits betroffen, bis zu 3 übereinander. Härtefall mit 24 Bits und nur zwei verschiedenen Programmen: nach 40 Sekunden 7 Bits auf einem Feld. In F4 mit 5 Bits kommt es kaum vor (3 % der Bilder).
**Folge für Spieler:** Gerade am Engpass sieht man nicht, wie viele Bits warten und welche es sind. Auch die Nummern liegen übereinander.
**Vorschlag:** Wartende Bits als Schlange auf freie Nachbarfelder verteilen (nur in der Zeichnung) oder ab drei Bits eine Gruppe mit Zahl zeigen, zum Beispiel „×5“.
**Aufwand:** M

### F2 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** In Herausforderungen ist das Ziel unten abgeschnitten, wenn es in der letzten Reihe steht. Das Bild ist 52 Bildpunkte hoch, wird aber oben am Feld angelegt statt unten. In der obersten Reihe fehlt außerdem die Antenne des Bits, und seine „?“-Blase ist gar nicht zu sehen.
**Beleg:** `ui/werk/werk_karte.gd:390`; Bild `01_herausforderung_abgeschnitten.png` (#01 und #05, ebenso #03).
**Folge für Spieler:** Das Ziel, das Wichtigste auf der Karte, sieht aus wie ein halber Kasten. Das trifft gleich die erste Herausforderung.
**Vorschlag:** Das Ziel wie die Maschinen unten bündig zeichnen. Bei kleinen Karten oben und unten einen Rand von einem halben Feld lassen.
**Aufwand:** S

### F3 | Schwere: mittel | Art: Grafik | Status: nachgestellt
**Was:** Die Blasen für „wartet“ und „Fehler“ liegen genau über der getragenen Ware und verdecken sie. Steht darunter ein zweites Bit, verdeckt seine Blase das Gesicht des oberen. Die Wartepunkte sitzen ganz unten am Blasenrand und wirken wie ein Fehler im Bild.
**Beleg:** `ui/werk/werk_karte.gd:508`, `:526` und `:539`; Bild `02_stapel_und_blasen.png`.
**Folge für Spieler:** Man sieht, dass ein Bit wartet, aber nicht womit. Genau das braucht man, um den Fehler im Programm zu finden.
**Vorschlag:** Blase kleiner und seitlich neben die Ware setzen. Punkte in die Mitte der Blase rücken oder durch eine kleine Sanduhr ersetzen.
**Aufwand:** S

### F4 | Schwere: mittel | Art: Text | Status: nachgestellt
**Was:** Texte brechen mitten im Satz oder Wort ab. Auf der Seite „Roboter“ enden LOOP, ASKI und MORSE mitten im Satz („Ein Bit“, „FÜGE“, „Wer gerade“). In den Bit-Kacheln steht „C hat noch kei“. Im Engpass-Blatt läuft der Grund bis an die Taste „Zeigen“ und hört dort auf.
**Beleg:** `ui/werk/werk_bildschirm.gd:1922` (nimmt nur die erste Textzeile) und `:1923` (höchstens drei Zeilen), `:2183`, `:2545`; Bild `03_texte_abgeschnitten.png`.
**Folge für Spieler:** Die Erklärung zum Nachlesen ist nicht zu gebrauchen, und der Grund fürs Warten bleibt unklar.
**Vorschlag:** Auf der Roboter-Seite je Lehrer einen eigenen kurzen, ganzen Satz schreiben. In Kacheln kurze Gründe nutzen („leer“, „voll“, „besetzt“). Im Engpass-Blatt die Breite begrenzen und umbrechen.
**Aufwand:** S

### F5 | Schwere: mittel | Art: Grafik | Status: nachgestellt
**Was:** Die Karte des CD-Laufwerks ist in der Startansicht unscharf. Dort ist ein Bildpunkt 1,625 Bildschirmpunkte groß, und das Spiel schaltet auf weiche Filterung um. Die drei anderen Abschnitte starten scharf mit Faktor 2.
**Beleg:** `ui/werk/werk_bildschirm.gd:1485` (Grenze 64, hier kommen 65 heraus) und `:2057`; Bild `04_cd_karte_unscharf.png` (links CD, rechts Frontblende). Gemessen bei 1080×2340 und 1080×2400; bei 1080×1920 startet auch das CD-Laufwerk mit Faktor 2.
**Folge für Spieler:** Beim Umzug in Abschnitt 2 wirkt das Bild plötzlich matschig, während Leisten und Tasten scharf bleiben.
**Vorschlag:** Die Startansicht immer auf 80 oder 120 Punkte je Feld setzen. Weiche Filterung nur für „ganze Karte“ behalten.
**Aufwand:** S

### F6 | Schwere: mittel | Art: Bedienung | Status: belegt
**Was:** Ab 9 Bits zeigen die Kacheln den Zustand nur noch über die Farbe eines schmalen Strichs. Direkt darüber liegt der Akku in denselben Farben. Bei Rot-Grün-Schwäche rücken die Farben eng zusammen.
**Beleg:** `ui/werk/werk_bildschirm.gd:2182`; Bild `d4_werkstatt.png`. Farbabstand (Delta E 1976) zwischen „arbeitet“ und „Fehler“ im simulierten Deutan-Sehen 17, zwischen „arbeitet“ und „wartet lange“ im Protan-Sehen 21. Der kleinste Abstand aller Zustandsfarben ist normal 35. Die Einstellung „Farbhilfe“ wirkt nur im Editor.
**Folge für Spieler:** Bei 24 Bits ist der eine, der hängt, in der Leiste kaum zu finden. Farbenblinde sehen es dort fast gar nicht.
**Vorschlag:** Bei Fehler und langem Warten ein kleines „!“ oder „…“ in die Kachel setzen und den Rahmen färben. Den Akku nur zeigen, wenn er niedrig ist.
**Aufwand:** S

### F7 | Schwere: mittel | Art: Grafik | Status: nachgestellt
**Was:** In Herausforderungen bleibt der größte Teil des Schirms leer. Die Karte ist auf 120 Punkte je Feld begrenzt und klebt oben; darunter folgt bis zu den Kacheln nur Hintergrund. Auch bei „ganze Karte“ in der Werkstatt bleibt ein Streifen frei.
**Beleg:** `ui/werk/werk_bildschirm.gd:1482`; Bild `01_herausforderung_abgeschnitten.png` (Ausschnitt), `c4_ganz.png`. Bei #05 endet die Karte bei rund 570 von 2340 Punkten, die Kacheln beginnen bei rund 1780. Etwa die Hälfte des Schirms ist leer.
**Folge für Spieler:** Die Rätsel wirken unfertig, und die Figuren sind kleiner als nötig.
**Vorschlag:** Bei kleinen Karten bis 160 Punkte je Feld zulassen, soweit die Breite reicht. Die Karte in die Mitte des freien Platzes setzen.
**Aufwand:** S

### F8 | Schwere: klein | Art: Stil | Status: belegt
**Was:** Die schrägen Zierstriche der Rahmen laufen auf kleinen Tasten und in Listen durch die Schrift.
**Beleg:** `addons/babel_look/glas_box.gd:97` (Striche ab 24 Bildpunkten Breite); Bild `05_zierstreifen_und_licht.png` („BAUE AB“, „NIMM“, „Löschen“, „Erste Lieferung“).
**Folge für Spieler:** Die Bausteine im Editor, die man am häufigsten liest, wirken zerkratzt.
**Vorschlag:** Striche auf Tasten unter etwa 300 Punkten Breite weglassen oder ganz in die Ecke schieben.
**Aufwand:** S

### F9 | Schwere: klein | Art: Grafik | Status: nachgestellt
**Was:** Kleine graue Texte ohne eigenen Kasten liegen auf dem Lichtstrahl und den Luftschlitzen des Hintergrunds. In Kästen ist der Kontrast gut.
**Beleg:** Gerechnet nach WCAG: Grau auf Kasten 6,3:1, auf den Luftschlitzen 4,1:1, auf der hellsten Stelle des Strahls 3,0:1 (Soll 4,5:1). Betroffen sind die Erklärungen in den Einstellungen und die obere Zeile bei „Herausforderungen“ und „Roboter“; Bild `05_zierstreifen_und_licht.png`. Dazu sind Texte mit 26 bis 28 Punkten auf 1080 Breite sehr klein (Kachelzustand, Listentexte, Richtwerte).
**Folge für Spieler:** Bei Sonne oder schwachen Augen sind Erklärungen schwer zu lesen.
**Vorschlag:** Erklärung mit in den Kasten der Einstellung nehmen. Die Schlitze auf Unterseiten ausblenden. Keine Schrift unter 32 Punkten.
**Aufwand:** S

### F10 | Schwere: klein | Art: Grafik | Status: nachgestellt
**Was:** Beim Abbauen liegt das neue Stück schon auf dem Kopf, während dasselbe Stück noch durch die Luft fliegt. Kurz sieht man drei Stücke, die Zahl sagt 2.
**Beleg:** `ui/werk/werk_karte.gd:508` und `:548`; dritte Reihe in `06_laufen_und_warenflug.png`, Bilder 4 bis 7.
**Folge für Spieler:** Fällt vor allem nah herangezoomt und bei Tempo 1× auf und wirkt wie ein Zählfehler.
**Vorschlag:** Die Ladung auf dem Kopf erst nach dem Flug erhöhen.
**Aufwand:** S

### F11 | Schwere: klein | Art: Grafik | Status: belegt
**Was:** HEXA, PIXA, SHIFT und DUO haben keine beweglichen Beine und gleiten beim Laufen. Nur Körper und Arme wippen. HEXA und PIXA sind ausgerechnet Bit 1 und Bit 2.
**Beleg:** In der Teile-Maske haben diese vier null Bildpunkte für die Beine (`ui/werk/werk_roboter.gd`, `assets/robots/teile.png`); erste Reihe in `06_laufen_und_warenflug.png`. Bei DUO (Biene) passt das Schweben.
**Folge für Spieler:** Die ersten eigenen Helfer wirken steifer als alle späteren.
**Vorschlag:** Den Kufen und Rollen zwei Bilder geben oder eine kleine Staubspur zeichnen. Einfacher: XOR und NIBBLE als erste Bits nehmen.
**Aufwand:** S

### F12 | Schwere: klein | Art: Stil | Status: belegt
**Was:** Kleinkram. (a) In der Pause hämmert ein arbeitendes Bit weiter, obwohl die Zeit steht. (b) Außerhalb der Karte mischen sich Bildpunktgrößen: In der Anleitung steht BYTE mit Faktor 4, die Schmelze mit 2, die Festplatte mit 1,25. (c) Die Zeichen für Bausteine, Takte, Akku, Bits, Stern und die Pfeile fehlen in der Pixelschrift und kommen aus einer Ersatzschrift. (d) Die Zoom-Tasten liegen auf der Karte und verdecken dort Felder.
**Beleg:** (a) `ui/werk/werk_roboter.gd:105`, nachgestellt: Bei Tempo 0 bewegen sich die Arme weiter. (b) `ui/werk/werk_bildschirm.gd:1891`. (c) Zeichentabelle der Schrift geprüft; wie es auf dem Handy aussieht, ist nur ein Verdacht. (d) `d4_werkstatt.png`.
**Folge für Spieler:** Jede Stelle für sich stört wenig, zusammen kratzen sie am sauberen Eindruck.
**Vorschlag:** (a) Arbeiten an die Spielzeit koppeln. (b) Nur ganze Faktoren nehmen. (c) Eigene kleine Pixelbilder zeichnen. (d) Die Tasten halb durchsichtig machen.
**Aufwand:** M

## So habe ich geprüft
- Alle 22 fertigen Bilder angesehen. Dazu 32 eigene Seitenbilder (je 16 in 1080×2340 und 1080×1920, mit freigespieltem Stand), drei Werkstätten aus den Testdurchläufen (mitten in F4, F7 und B3) und fünf Herausforderungen (#01, #03, #05, #11, #29).
- Zehn Bildstreifen mit je 10 Einzelbildern: Laufen, Arbeiten, Geben und Laden bei 1× und 4×, Fehler und leerer Akku bei 1×. Dazu Jubel und ein Streifen in der Pause. Jubel kommt auf der Karte nicht vor, nur auf der Startseite und im Vorspann. Der Warenflug ist in den Streifen für Arbeiten und Geben zu sehen.
- Gemessen: Sprünge im Weg der Roboter, Überdeckungen, Bildpunktgrößen je Abschnitt, Kontraste, Farbabstände mit simulierter Rot-Grün-Schwäche (Deutan und Protan).
- Einschränkung: Die Messwerte zur Überdeckung hängen vom Programm ab. Der Stand aus B3 hatte viele stehende Bits und zählt deshalb nicht als Beleg. Der Härtefall mit 24 Bits ist gestellt.
- Blickrichtung: Alle Figuren schauen immer nach vorn und werden nur links/rechts gespiegelt. Beim Weg nach oben sieht man also das Gesicht. Das ist als Stil in Ordnung und kein Fund.
- Nicht geprüft: echtes Handy (Bildrate, Helligkeit, Ersatzschrift), Lastbits und Werkzeuge in Bewegung, Lichtstrahl und Lichtzelle auf der Karte, der Vorspann, die Ergebniskarte der Herausforderungen und der Vergleich mit den anderen Spielen.
