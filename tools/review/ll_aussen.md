# Lines & Loads: Stil nach außen
## Kurzurteil
Im Spiel selbst ist die Familie gut zu erkennen: Startseite, Tasten, Schrift, Kopfzeile und Roboter passen zu Bits & Bolts und Amps & Arcs. Außerhalb des Spiels zeigt dagegen fast alles noch das alte Fabrikspiel mit Uhr und Förderbändern: Icon, Store-Paket, Website-Seite, Datenschutztext und der Anfang der README. Dazu ist eine Weltfrage offen: Im Vorspann der Geschwister gehört das L von B.A.B.E.L. inzwischen der BABEL Werkstatt. Vor einer Veröffentlichung muss das alles nachgezogen werden, das meiste ist Fleißarbeit.
Note: 6/10 (innen etwa 8, außen etwa 3)

## Gut
- **Startseite** – Titelkasten, Zahnrad oben rechts, großer grüner Knopf und kleine Tasten darunter sitzen wie bei den Geschwistern. Auch die Leistenfarben stimmen: Anleitung rot, Roboter warmweiß wie in Amps & Arcs (`v1_start_und_icons.png`).
- **Gemeinsame Bausteine** – `babel_look.gd`, `glas_box.gd`, `stilblatt.gd` und die Schrift sind bytegleich mit Bits & Bolts. `core/musik.gd` und der Röhrenbild-Shader unterscheiden sich nur in den Zeilenenden, die beiden Musikstücke sind gleich.
- **Roboter** – alle Roboterbilder sind bytegleich mit denen in Bits & Bolts. Lichtkante, einzeln bewegte Teile und Blinzeln machen sie sofort zu denselben Figuren.
- **Unterseiten** – Zurück-Taste, kleine Rubrik über großem Titel, „Einstellungen“ mit „Spiel anpassen“ und Versionszeile sind wie in den Geschwistern gebaut (`v3_seiten.png`).
- **Eigener Ort** – das kühle Türkis der Laufwerksschächte unterscheidet das Spiel vom Bernstein und Rot der anderen, ohne aus dem Lichtkasten-Look zu fallen. Die vier Orte im Spiel gibt es alle auch in den Weltdaten der Website.
- **Ton der Texte** – die trockenen Sprüche („Die Festplatte klackt. Ein gutes Klacken.“) klingen nach derselben Welt.

## Funde
### F1 | Schwere: hoch | Art: Stil | Status: belegt
**Was:** Das ganze Store-Paket beschreibt und zeigt das alte Spiel. Es verspricht Runs, Schichten, eine Uhr, Förderbänder, Mk-II-Karten, Stufen 0 bis 5 und Lackierungen. Nichts davon gibt es heute.
**Beleg:** `store/de/listing.md` („Lines & Loads: Fabrik-Runs“, „bevor die Uhr abläuft“), `store/store.json`, je acht Bilder in `store/de/screenshots` und `store/en/screenshots`, letzte Änderung am 04.12.2026. Vergleich: `v4_store_gegen_spiel.png`. Auch `config/description` in `project.godot` sagt „gegen die Uhr“.
**Folge für Spieler:** Würde das Paket so hochgeladen, bekämen sie ein anderes Spiel als angekündigt. Das heutige Spiel hat ausdrücklich keine Uhr und kein Verlieren.
**Vorschlag:** Store-Texte, `store.json`, Bilder und Feature-Grafik neu machen, die Kernaussage dabei: „Kleine Roboter, dein Programm“. Bis dahin oben in `store/README.md` „veraltet, nicht hochladen“ vermerken. Den englischen Eintrag erst füllen, wenn das Spiel Englisch kann.
**Aufwand:** M

### F2 | Schwere: hoch | Art: Text | Status: belegt
**Was:** Die Website-Seite zu Lines & Loads beschreibt ebenfalls das alte Spiel und hat als einziges Bild das alte Logo.
**Beleg:** `babel/lines-and-loads/index.html`, erzeugt aus `tools/make_babel.py:65-75`: „Flachbandkabel tragen ihn weiter“, „mit Förderbändern verbinden“, „später Diskettenlaufwerk und Frontblende“. Heute gibt es keine Bänder, und alle vier Laufwerke sind spielbar. Der Status heißt noch „Prototyp“. Auf der Konzept-Übersicht steht „eine Fabrik auf der Platine aufbauen“.
**Folge für Spieler:** Besucher erfahren nicht, worum es geht: Roboter programmieren.
**Vorschlag:** Eintrag in `make_babel.py` neu schreiben und wie bei Amps & Arcs 6 bis 8 Bilder vom heutigen Stand einbauen.
**Aufwand:** S

### F3 | Schwere: hoch | Art: Stil | Status: belegt
**Was:** Das L von B.A.B.E.L. ist doppelt vergeben. Auf der Website steht es für Lines & Loads. Im Vorspann von Bits & Bolts und Amps & Arcs gehört es der BABEL Werkstatt, und Lines & Loads kommt dort nicht vor.
**Beleg:** `addons/babel_look/babel_welt.gd` in den Geschwistern (`"babel-werkstatt": {"letter": 4 …}`, Kommentar „die Kacheln der vier Spiele“) gegen `make_babel.py:65` (`letter="L"`). In Lines & Loads fehlt die Datei. `ui/werk/werk_intro.gd:8` sagt selbst, dass das Spiel dort noch keine Kachel hat.
**Folge für Spieler:** Die Reihe erklärt ihren Namen je nach Stelle anders. Wer die anderen Spiele kennt, sieht Lines & Loads dort nie.
**Vorschlag:** Erst entscheiden: Gehört das L Lines & Loads, und wird die Werkstatt eine Kachel ohne Buchstaben (das Zuhause in der Mitte)? Danach `babel_welt.gd` in allen Spielen und die Website angleichen.
**Aufwand:** M

### F4 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Das App-Icon zeigt ein Paket auf einer Kreuzung aus Förderbändern. Bänder gibt es im Spiel nicht mehr. Auch der Zeichenstil ist der alte: grünes Gitter und starker Schein statt des ruhigen dunklen Grunds der neuen Icons.
**Beleg:** `assets/icon/icon_192.png` vom 04.12.2026, unterer Teil von `v1_start_und_icons.png`. Bits & Bolts und Amps & Arcs zeigen im Chip ihr heutiges Spielfeld.
**Folge für Spieler:** Das Icon weckt falsche Erwartungen und fällt neben den Geschwistern aus der Reihe.
**Vorschlag:** Neues Motiv im gleichen Chip-Rahmen, etwa drei farbige Programmzeilen (Lines) mit einem Bit oder einer Ladung (Loads). Mit den gemeinsamen Icon-Werkzeugen bauen, danach Logo auf der Website und in `assets/babel` tauschen.
**Aufwand:** M

### F5 | Schwere: mittel | Art: Text | Status: belegt
**Was:** Die Datenschutzseite passt nicht mehr zum Spiel. Sie zählt Runs, Stufen, Lackierungen, Erfolge und die Einstellungen Sprache und Töne auf. Was heute gespeichert wird, fehlt: Werkstatt, eigene Programme, Herausforderungen und Messwerte.
**Beleg:** `store/privacy.md` und die Seite `lines-and-loads/` (beide Stand 04.12.2026) gegen `core/werk/kampagne.gd` und `ui/werk/werk_bildschirm.gd:1677-1708`. Die Kernaussagen stimmen weiter: Die Android-Vorgaben schalten Internet und Gerätesicherung aus und Vibration ein.
**Folge für Spieler:** Kein Risiko für ihre Daten, aber der Text beschreibt ein anderes Spiel. Für den Store muss er stimmen.
**Vorschlag:** Abschnitt „Lokal gespeicherte Daten“ neu schreiben, Datum setzen. Den Satz zur BABEL-Verbindung nur behalten, wenn sie bleibt: Der alte Autoload `Game` meldet weiter den alten Stand.
**Aufwand:** S

### F6 | Schwere: mittel | Art: Bedienung | Status: belegt
**Was:** Das Pause-Zeichen tut etwas anderes als im Geschwister. In Amps & Arcs öffnet ❚❚ das Blatt „Pause“. In Lines & Loads hält ❚❚ nur die Zeit an, und das Blatt mit der Überschrift „Pause“ kommt über die Taste „Menü“.
**Beleg:** `ui/werk/werk_bildschirm.gd:1994-2013` und `:1658-1672`, Bild `v2_spielbildschirm.png`. In Amps & Arcs setzt die Aktion „pause“ das Pausenblatt.
**Folge für Spieler:** „Pause“ steht an zwei Stellen für zwei Dinge. Wer aus Amps & Arcs kommt, sucht Einstellungen und Startseite hinter ❚❚.
**Vorschlag:** Anhalten während des Planens ist hier sinnvoll und soll bleiben. Das Blatt in „Menü“ umbenennen und die Zeittaste „Anhalten“ nennen.
**Aufwand:** S

### F7 | Schwere: mittel | Art: Stil | Status: belegt
**Was:** Die Titelfarbe im Spiel ist nicht die Farbe des Spiels in der Reihe. Startseite und Vorspann nehmen das Türkisgrün `6FE3C8`, Website, Icon, Store und die Lackfarbe in allen Spielen das Cyan `4DE8FF`.
**Beleg:** `werk_bildschirm.gd:1743` und `werk_intro.gd:12` gegen `make_babel.py:65`, `store/store.json` und `core/liveries.gd:56`. In Amps & Arcs wurde genau das gerade behoben (Kommentar „Farbe des Spiels wie im Vorspann, auf der Website …“).
**Folge für Spieler:** Das Spiel hat keine feste Kennfarbe. Neben dem Bernstein von Bits & Bolts und dem Rot von Amps & Arcs wirkt der Titel blasser.
**Vorschlag:** Titel in `4DE8FF`, das Türkis als Licht des Ortes behalten.
**Aufwand:** S

### F8 | Schwere: mittel | Art: Stil | Status: belegt
**Was:** Vier der fünf Geheim-Roboter laufen offen als gewöhnliche Bits herum: DUO, LILY, REX und LUNA. DUO ist sogar der Geheim-Roboter dieses Spiels und kommt schon als neuntes Bit. Freischalten kann man ihn hier nicht.
**Beleg:** `ui/werk/werk_roboter.gd:24-25` (Liste `FIGUREN`), nur UNI ist ausgenommen. Nach `Bits-and-Bolts/docs/BABEL.md:108` gibt es DUO für einen Sieg auf Stufe 5, und Stufen gibt es hier nicht mehr. Bits & Bolts und die Website zeigen diese Roboter nur als Umriss und nennen Lines & Loads als Fundort für DUO.
**Folge für Spieler:** Die Überraschung der anderen Spiele ist verraten. Und der Hinweis „Gast aus Lines & Loads“ führt ins Leere.
**Vorschlag:** Die vier in `FIGUREN` durch NULL, GLITCH, VIRUS und ERROR ersetzen. DUO als Belohnung einplanen, zum Beispiel für das Ende der Kampagne, und über die BABEL-Verbindung melden.
**Aufwand:** M

### F9 | Schwere: mittel | Art: Text | Status: belegt
**Was:** Die README beginnt mit rund 110 Zeilen über das alte Spiel samt vier alten Bildern. Das heutige Spiel kommt erst danach, und unter seinem Abschnitt geht es mit älteren Fassungen weiter.
**Beleg:** `README.md:1-109`, Abschnitt „Werk (aktuelles Spiel)“ ab Zeile 110, danach „Platine (Branch fabrik, Etappe 1)“. Bild `v4_store_gegen_spiel.png`, dritte Spalte.
**Folge für Spieler:** Keine direkte. Wer das Projekt auf GitHub öffnet, hält es für ein Förderband-Spiel.
**Vorschlag:** Abschnitt „Werk“ nach oben, alles Ältere nach `docs/alt/` verschieben oder löschen (es steht in Git).
**Aufwand:** S

### F10 | Schwere: mittel | Art: Stil | Status: belegt
**Was:** Der Vorspann ist hübsch, aber ein Einzelgänger. Der Flug durch die BABEL-Welt fehlt, und die Laufwerke liegen anders als im Lageplan der Welt.
**Beleg:** `v5_vorspann_orte.png`: von oben Frontblende, Diskette, CD, Festplatte. Der Lageplan der Website (`babel_world_data.py`, `SHAPES`) hat CD, Werkstatt, Diskette, Festplatte, und die Frontblende ist die ganze Vorderseite, kein Schacht. Die Werkstatt fehlt im Vorspann ganz. Außerdem steht BYTE zuerst auf dem Wort „Festplatte“, und der Lichtschein endet als offene Linien am Bildrand. Das Konzept sieht die gemeinsame Welt vor (`LINES_LOADS_KONZEPT.md:164`).
**Folge für Spieler:** Der Zusammenhang „ein PC, viele Orte“ geht hier verloren.
**Vorschlag:** Schächte in die Reihenfolge des Lageplans bringen, mit der beleuchteten Werkstatt dazwischen und der Frontblende als Rahmen außen herum. Den Welt-Flug nach der Entscheidung aus F3 ergänzen.
**Aufwand:** M

### F11 | Schwere: mittel | Art: Grafik | Status: belegt
**Was:** Lines & Loads benutzt eine ältere Fassung des Gehäuse-Hintergrunds. Das Ende langer Kopfzeilen liegt auf den hellen Lüftungsschlitzen. In Bits & Bolts ist das seit dem 28.12.2026 behoben.
**Beleg:** `addons/babel_look/gehaeuse.gd:69-71` (sechs Schlitze ab 62 % der Breite) gegen Bits & Bolts (fünf ab 71 %, mit Begründung im Kommentar). Sichtbar bei „Sie schauen vorbei und erklären etwas“ und „Meisterpunkte 0 · weniger ist besser“ in `v3_seiten.png`. Amps & Arcs hat dieselbe alte Fassung.
**Folge für Spieler:** Die graue Rubrik ist an dieser Stelle schlechter zu lesen.
**Vorschlag:** `gehaeuse.gd` aus Bits & Bolts übernehmen, dabei auch `babel_welt.gd` und `look_tests.gd`. Die Rubrik der Roboter-Seite kürzen („Wer vorbeischaut“).
**Aufwand:** S

### F12 | Schwere: klein | Art: Bedienung | Status: belegt
**Was:** Die Einstellungen sind ähnlich, aber in Reihenfolge und Worten leicht anders. Bits & Bolts: Töne, Musik, Vibration, Röhrenbild, „Vorspann beim Start“, weiter unten „Fortschritt löschen“. Lines & Loads: Musik, „Vorspann“, Vibration, Röhrenbild, Farbhilfe, Messwerte, „Neu anfangen“.
**Beleg:** `werk_bildschirm.gd:1674-1708` gegen `Bits-and-Bolts/scenes/main.gd:1369` ff. und `i18n/de.json`. Bits & Bolts fragt vor dem Löschen in einem eigenen Blatt nach („Alles löschen“ / „Behalten“), hier genügt ein zweiter Tipp auf dieselbe Taste. Der Schalter „Stoffe für die BABEL-Werkstatt sammeln“ der beiden Geschwister fehlt, denn dieses Spiel liefert noch nichts an die Werkstatt.
**Folge für Spieler:** Kleine Umgewöhnung. Beim Löschen ist ein versehentlicher Doppeltipp möglich.
**Vorschlag:** Reihenfolge Musik, Vibration, Röhrenbild, Vorspann, Farbhilfe. „Fortschritt löschen“ mit derselben Rückfrage wie in Bits & Bolts. „Messwerte (Test)“ nur in Testversionen zeigen.
**Aufwand:** S

### F13 | Schwere: klein | Art: Stil | Status: belegt
**Was:** Kleine Widersprüche zur Welt, gebündelt: (a) Auf der Seite „Roboter“ steht BYTE anfangs als „???“ und Schatten, obwohl er auf der Startseite winkt und in allen Spielen von Anfang an da ist. (b) Bekannte Roboter wie HEXA oder PIXA werden aus Blech gebaut und heißen „Bit 1“. In der Welt sind sie mit dem Strom aufgewacht und haben Namen und Heimat. (c) Laut Website kehren ASKI und MIRA heim, wenn die Festplatte läuft. Im Spiel kommt ASKI erst an der Frontblende, und MIRA ist ein namenloses Bit. (d) „Falls wieder jemand Kaffee verschüttet“ spielt auf Menschen an, die es in der Welt nicht geben soll.
**Beleg:** `werk_bildschirm.gd:1906-1925`, Bild `v3_seiten.png`; `werk_roboter.gd:24`; `babel_world_data.py:107-111` und `:182-192`; `core/werk/kampagne.gd:243`.
**Folge für Spieler:** Fans der Reihe stolpern darüber, neue Spieler kaum.
**Vorschlag:** BYTE sofort zeigen. Bits beim Bauen mit Namen vorstellen („HEXA ist wach“) statt „Bit 1“. ASKI und MIRA nach dem letzten Ziel der Festplatte kurz auftreten lassen oder den Satz auf der Website anpassen.
**Aufwand:** M

### F14 | Schwere: klein | Art: Technik | Status: belegt
**Was:** Das neue Spiel trägt dieselbe Version wie das alte: 0.1.1 (Code 15).
**Beleg:** `project.godot` und `export_presets.cfg:40-41`, gesetzt am 11.12.2026 für das alte Spiel. In `release/` liegt dazu `lines-and-loads-0.1.1.aab`.
**Folge für Spieler:** In den Einstellungen steht eine Nummer, die zu zwei verschiedenen Spielen gehört. Rückmeldungen von Testern lassen sich nicht sicher zuordnen.
**Vorschlag:** Vor dem nächsten Build einen klaren Sprung machen, zum Beispiel 0.20.0, und den Code erhöhen.
**Aufwand:** S

## So habe ich geprüft
Fertige Bilder vom heutigen Stand neben Bilder der Geschwister gelegt, die gemeinsamen Dateien per Prüfsumme und diff verglichen, Einstellungen, Pause und Startseite im Quelltext aller drei Spiele gelesen. Den Vorspann habe ich selbst gerendert (zwei Zeitpunkte). Gelesen wurden Store-Paket, README, Datenschutztext, Website-Seiten, Konzeptseite (Anfang) und die Weltdaten der Website.

Vergleichsbilder: `v1_start_und_icons.png`, `v2_spielbildschirm.png`, `v3_seiten.png`, `v4_store_gegen_spiel.png`, `v5_vorspann_orte.png`.

Nicht geprüft: nichts auf dem Handy, die Geschwister nicht selbst gestartet, ihre Vorspänne nur im Quelltext angesehen. Von den Einstellungen der Geschwister gab es kein aktuelles Bild, dieser Vergleich stammt aus dem Quelltext. Ob in der Play Console schon Store-Texte zu diesem Spiel stehen, ist offen, ebenso der Klang der Musik.
