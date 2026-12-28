"""Zusammenstellung zu den Prüfberichten: Titel je Fund, Doppelte, Reihenfolge, Bilder."""
DATUM = "28.12.2026"
SCHLUSS = """Zehn Prüfer haben unabhängig voneinander gearbeitet, vier je Spiel und zwei für beide. Es waren KI-Agenten, keine Menschen. Sie haben Code, Texte und aktuelle Bilder gelesen und das Spiel mit eigenen Skripten ohne Fenster laufen lassen. Geändert wurde nichts.

Die mit ✔ markierten Funde wurden beim Zusammenstellen noch einmal geprüft: am Code, am Bild oder durch einen eigenen Lauf. Alle anderen stehen hier so, wie der Prüfer sie belegt hat.

**Wichtig:** Niemand hat das Spiel auf einem echten Handy geprüft. Angaben zu Tempo und Akku am Handy sind Schätzungen, Siegquoten kommen von Bots oder aus Rechenmodellen."""

SPIELE = {
"bnb": {
 "name": "Bits & Bolts", "slug": "review-bits-and-bolts", "anderes": "wacht", "marke": "B&B", "check": "Bits & Bolts",
 "stand": "Stand nach 1.5.0, mit Wegen, Modulen und Übertakten",
 "urteil": """Bits & Bolts ist ein gutes, stabiles Spiel mit eigenem Gesicht. Das Rätsel, die Tipps und die Roboter tragen es. Die Prüfung fand zwei ältere Fehler, die auch in der Store-Version 1.5.0 stecken: Manche Endgegner-Rätsel frieren das Spiel ein, und ein gelöstes Rätsel kann doppelt zählen.

**Stand 28.12.2026:** Alle Funde sind behoben. Durchgestrichen heißt: im Spiel geändert und getestet. Im Store ist es erst mit dem nächsten Update. Die Noten stammen von vor den Änderungen.""",
 "bereiche": [
  {"kz": "B", "datei": "bnb_bugs", "name": "Fehlersuche", "note": 7, "kurz": "431 Neustarts mitten im Spiel ohne verlorenen Stand. Ein Rätsel kann doppelt zählen."},
  {"kz": "S", "datei": "bnb_design", "name": "Spieldesign und Balance", "note": 6, "kurz": "Starker Kern. Wege fast ohne Preis, Raten lohnt sich zu sehr, ein Bauplan friert ein."},
  {"kz": "G", "datei": "bnb_grafik", "name": "Grafik und Stil", "note": 7, "kurz": "Eigenständiger Look. Farben bedeuten je Bildschirm etwas anderes."},
  {"kz": "T", "datei": "bnb_bedienung", "name": "Bedienung und Texte", "note": 7, "kurz": "Gute Einführung. Löschen geht zu leicht, die Karte verschweigt Regeln."},
  {"kz": "A", "datei": "stil_aussen", "name": "Stil nach außen", "note": 8, "kurz": "App und Store stimmig, die Website zeigt einen alten Stand.",
   "kurzurteil": "In den Apps passen Bits & Bolts und WACHT gut zusammen: Startseite, Einstellungen, Roboterwahl, Statistik und Werkstatt kommen klar aus derselben Reihe. Nach außen passt es noch nicht: Die Website zeigt Bits & Bolts auf einem alten Stand, und Website, Store-Text und Vorspann erzählen verschiedene Fassungen der BABEL-Familie."},
  {"kz": "K", "datei": "technik", "name": "Technik und Veröffentlichung", "note": 8, "kurz": "Fast bereit. Ladezeit auf hohen Stufen und Datenschutztext sind offen.",
   "kurzurteil": "Bits & Bolts ist technisch fast bereit für das Update: Alte Spielstände passen, Rechte und 16-KB-Seiten stimmen. Offen sind lange Ladezeiten auf den höchsten Stufen, die Startzeit und der Datenschutztext.",
   "gut": """- **Update von 1.5.0 klappt.** 10 laufende Runs aus 1.5.0 ergeben heute genau dasselbe nächste Rätsel.
- **Sicheres Speichern.** Erst eine Nebendatei schreiben, prüfen, die alte als Sicherung behalten.
- **Sparsame Rechte.** Nur Vibration und die eigene BABEL-Verbindung, kein Internet.
- **16-KB-Seiten, targetSdk 36, Zurück-Taste und Kamera-Aussparung** sind erledigt."""}],
 "titel": {
  "B1": "Ein gelöstes Rätsel kann doppelt zählen, auch für die Rangliste", "B2": "Standbild beim Betreten, wenn das Rätsel noch nicht fertig gebaut ist",
  "B3": "Die Wartung kostet Punkte, ohne dass es dort steht", "B4": "Ein bezahlter Tipp geht beim Antippen eines Moduls verloren",
  "B5": "Der Sortierer kann Ladung kosten", "B6": "Die Spürnase zeigt auf gestörte Zellen", "B7": "Übertakten 4 bringt nicht immer ein Ereignis mehr",
  "B8": "Ein beschädigter Run bleibt hängen, statt sauber zu enden", "B9": "Text zur Überspannung stimmt mit Kühler nicht", "B10": "Kondensator lässt beim Tausch eine Ladung zurück",
  "S1": "Endgegner mit MIRA friert das Spiel ein", "S2": "Die besondere Station ist fast immer besser", "S3": "Raten ist billiger als Denken",
  "S4": "Die Stufen wachsen ungleich", "S5": "Die Hälfte der Übertakten-Schritte merkt man kaum", "S6": "Module sind sehr ungleich stark",
  "S7": "Fünf Roboter hängen in einer langen Freischalt-Kette", "S8": "Veraltete Stufentexte, Übertakten fehlt als nächstes Ziel", "S9": "Endlos misst bei sehr guten Spielern vor allem Ausdauer",
  "G1": "Die Übertakten-Zeile ist abgeschnitten", "G2": "Farben haben keine feste Bedeutung", "G3": "Symbole in den Regel-Pillen sind nur halb so groß wie geplant",
  "G4": "Die Wegkarte ist zu klein und zu blass", "G5": "Pixelgrößen mischen sich", "G6": "Das Raster springt, wenn ein Tipp aufgeht", "G7": "Zwei Seiten heißen „Werkstatt“",
  "G8": "Bei Farbenblindheit fallen Arten und Stufen zusammen", "G9": "Der volle Akku von ERROR sieht nach Gefahr aus", "G10": "Punkte bei den Erinnerungen passen nicht zum Pixelstil",
  "G11": "Kleinschrift liegt auf Lichtschlitzen", "G12": "Kleine Unfertigkeiten",
  "T1": "Ein Doppeltipp löscht den ganzen Fortschritt", "T2": "Die Karte verschweigt Regeln", "T3": "Übertakten liegt unter dem Bildrand", "T4": "„Roboter“ und „Werkstatt“ öffnen beide eine „Werkstatt“",
  "T5": "Die Stufenbeschreibungen sind veraltet", "T6": "Die Zurück-Taste tut in vielen Fenstern nichts", "T7": "Vom Üben führt der Pfeil an die falsche Stelle", "T8": "Mehrere Tippflächen sind zu klein",
  "T9": "Texte zu Erinnerungen kennen die Station Speicher nicht", "T10": "Dinge heißen uneinheitlich", "T11": "Der Endlos-Text widerspricht sich", "T12": "Antippen einer leeren Zelle sagt nichts", "T13": "Reste und Kleinkram in den Texten",
  "A3": "Die Website zeigt altes Icon, alten Look und 22 statt 42 Roboter", "A4": "Drei Fassungen der BABEL-Familie", "A8": "Gleiche Dinge heißen in beiden Spielen anders",
  "K4": "Rätsel auf den höchsten Stufen bauen lange", "K5": "Die Bildrate wird in Ruhe nicht gesenkt", "K7": "Die Datenschutzseite nennt nicht alles", "K9": "Die Hauptdatei lädt lange", "K10": "Die Tests dauern lange"},
 "doppelt": {"T3": "G1", "G7": "T4", "S8": "T5", "K4": "B2"},
 "geprueft": ["S1", "B1", "T1", "T2", "G1", "A3"],
 "nachtrag": {
  "S1": "**Nachgemessen:** Beide genannten Fälle hängen auch in der Store-Version 1.5.0 gleich lang (55 und 154 Sekunden am PC). Eine zweite Stichprobe mit je 12 betroffenen Runs auf Stufe 3 und 5: 23 von 24 brauchten über 5 Sekunden, 15 von 24 waren nach 45 Sekunden noch nicht fertig. Die Läufe liefen gleichzeitig, einzeln wären sie etwas schneller.",
  "G1": "**Dazu:** Die Zeile wurde am 27.12. schon einmal verkürzt. Sobald der Roboter eine Bestmarke hat, kommt aber eine Zeile dazu und schiebt sie wieder unter den Rand.",
  "K10": "**Dazu:** Der Prüfer konnte zwei Testläufe unter Last nicht beenden. In Teilen und parallel ausgeführt waren am 27.12. alle grün: 2750 Kern-, 24930 Oberflächen- und 43 Effekt-Tests."},
 "erledigt": {
  "S1": "MIRA steht nie mehr in einem Spiegel-Sektor. Beim Nachmessen hingen auch SHIFT und FLICK, sie sind ebenfalls ausgenommen. Zusätzlich gibt die Suche auf, sobald es kein passendes Raster gibt, so laufen auch angefangene Runs weiter. Vorher bis zu 156 Sekunden, jetzt höchstens rund 5 am PC.",
  "B1": "Jede Station und jeder Sektor zählt nur noch einmal. Tests spielen den Fall nach.",
  "S2": "Das Rätsel an einer Gabelung bringt ohne Kurzschluss 1 Ladung, bei vollem Akku 1 Tipp. Ab Stufe 3 hat die Störung zwei Ereignisse und bringt Modul und Tipp, und die Werkbank ist so knifflig wie andere Rätsel. Höchstens vier von sechs besonderen Stationen liegen auf einem Weg. Im Modell (Profil „Geübt“, wenige Runs): Stufe 3 gerader Weg 54 → 65 %, besonderer Weg 91 → 78 %. Stufe 5: 14 → 17 % und 55 → 31 %. Zusammen mit S3 gerechnet.",
  "S3": "Ab Stufe 2 kostet der zweite und jeder weitere Kurzschluss im selben Rätsel 1 Ladung mehr. Der erste sagt das an. Endlos bleibt gleich, damit die Rangliste vergleichbar ist. Wer nur rät und besondere Wege nimmt, gewinnt im Modell auf Stufe 2 noch 59 statt 86 %, auf Stufe 3 noch 31 statt 66 % (zusammen mit S2).",
  "G1": "Die Zeile steht jetzt fest über „Run starten“ und ist mit Erklärung ganz zu sehen, auch auf kurzen Bildschirmen. Die Robotergalerie ist dafür etwas kürzer.",
  "T1": "„Fortschritt löschen“ und „Run abbrechen“ öffnen ein eigenes Fenster. „Behalten“ steht vorn, die rote Taste ist kurz gesperrt, und die Zurück-Taste behält alles.",
  "T2": "Symbole und Text der Karte kommen aus einer gemeinsamen Liste mit allen Regeln. Ein Test vergleicht sie mit den gebauten Rätseln.",
  'B2': 'Das Rätsel entsteht jetzt nebenher. Das Bild läuft weiter, dein Roboter bewegt sich, und die Zurück-Taste bricht das Warten ab. Wer ein Rätsel verlässt und wiederkommt, wartet nicht noch einmal. Der Bau selbst dauert auf hohen Stufen so lange wie vorher.',
  'B3': 'Eine Wartung zählt für Punkte und Fortschritt wie ein gelöstes Rätsel.',
  'B4': 'Der offene Tipp kommt nach der Modul-Erklärung wieder. Ein bezahlter Tipp kostet nicht noch einmal, solange sich das Raster nicht ändert, auch nach dem Verlassen.',
  'S4': 'Stufe 1 verliert die Erleichterung ab Etage 4. Stufe 4 hat im ersten Sektor und auf Etage 8 wieder ein 6×6-Raster. Siegquote im Modell (Profil „Geübt“, kluger Weg, 5 bis 24 Runs je Stufe) von Stufe 1 bis 5: 94, 89, 78, 54 und 29 %. Echte Spieler wurden nicht gemessen.',
  'S5': 'Neue Reihenfolge: 1 nur zwei Modul-Plätze, 2 ein Tipp weniger, 3 Start mit 4 Ladungen, 4 weniger Ladung bei Zwischenrechner und Wartung, 5 8×8 ab Etage 5, 6 ein Ereignis mehr je Sektor, 7 ein Ereignis in jedem Rätsel ab Etage 3, 8 keine Ladung nach einem Sektor, 9 mehr vorausdenken, 10 Rückkopplung. Im Modell sinkt die Siegquote („Könner“) von 93 % ohne Übertakten auf 52 % bei Schritt 10, der größte Sprung ist jetzt 15 Punkte (Schritt 8). Je Schritt nur 4 bis 5 Karten, also grobe Werte.',
  'S6': 'Stärker: Antenne sieht zwei Zellen weiter, Echo gibt zwei Notizen, Sortierer füllt die ganze Zeile, Doppeltipp gilt zweimal. Schwächer: Der Kühler schützt nur beim ersten Kurzschluss je Rätsel. Module gegen ein Ereignis sagen, wie oft es auf der Karte noch kommt, und fehlen im Angebot, wenn es nicht mehr kommt.',
  'G2': 'Die Kacheln haben einen neutralen Rahmen, die Stufe steht als Zahl in der Ecke. Auf der Karte gilt: Rot für Störung und Ereignis, Amber für Modul und Regel, Grün für Wartung, Violett für Speicher, Rechner neutral. Die sechs Tasten der Startseite bleiben mit Absicht verschieden bunt.',
  'G3': 'Die Symbole sind jetzt 48 Pixel groß. „Funkstille“ hat ein neues, helles Zeichen.',
  'G4': 'Größere Schrift, hellere kommende Stationen und höhere Felder. Lange Karten lassen sich schieben. Die Gegend steht nur noch einmal da.',
  'G5': 'Roboter und Symbole der genannten Stellen werden nur noch ganzzahlig vergrößert.',
  'G6': 'Unter dem Raster bleibt Platz für den Tipp. Bei 1080×2340 bewegt es sich in sechs geprüften Fällen nicht mehr. Bei 1080×1920 schrumpft es noch, weil der Platz nicht reicht.',
  'G8': 'Jede Art hat eine eigene Form: ein Strich, zwei Striche, Zacken, Punkte. Die Filtertasten zeigen sie auch. Geschaffte Stationen haben einen Haken.',
  'T4': 'Die Seite hinter „Roboter“ heißt jetzt „Roboter“.',
  'T5': 'Die Beschreibungen sind neu, die Zahlen kommen direkt aus den Regeln. Nach dem ersten Sieg auf Stufe 5 nennt das Spiel Übertakten als nächstes Ziel.',
  'T6': 'Die Zurück-Taste schließt jetzt „Neu!“, die ASCII-Tabelle und die Modulwahl, wenn es dort einen Weg zurück gibt. Fenster, die eine Entscheidung brauchen, bleiben stehen.',
  'T7': 'Der Pfeil führt zurück zum Üben.',
  'T8': 'Pillen, Module und die genannten Tasten sind 110 bis 126 Punkte hoch. Nur auf kurzen Bildschirmen werden Pillen und Module flacher, solange ein Tipp offen ist. Beim ersten 8×8 erklärt der Roboter das Vergrößern mit zwei Fingern.',
  'T9': 'Alle Texte nennen Hauptrechner und Speicher. Im Englischen heißt die Station jetzt „Memory bank“.',
  'A4': 'Bits & Bolts und WACHT zeigen im Vorspann dieselben vier Spiele: Bits & Bolts, Bots & Boots, Amps & Arcs und BABEL Werkstatt. Bots & Boots und die Werkstatt zeigen jetzt denselben Vorspann. Der Store-Text ist angepasst, aber noch nicht hochgeladen.',
  'A8': 'WACHT sagt jetzt auch „Run“, „Errungenschaften“ und „Run abbrechen“ und schreibt das Datum gleich.',
  'K5': 'In Ruhe 30 statt 60 Bilder je Sekunde, nach jeder Berührung sofort wieder 60. Der Verbrauch am Handy ist nicht gemessen.',
  'K7': 'Die Datenschutzseite nennt jetzt auch freigespielte Roboter und Rohstoffe für die Werkstatt.',
  'K9': 'Beim Start steht sofort BYTE da, das Spiel lädt nebenher. Am PC dauert das Laden weiter rund 2 Sekunden, die längste Pause im Bild war 55 ms. Am Handy noch nicht gemessen.',
  'A3': 'Die Seite von Bits & Bolts zeigt 42 Roboter mit Art und Freischaltung, das neue Icon, die acht Store-Bilder, Punkte und Boss-Regeln. Die Texte kommen direkt aus der Fassung 1.5.0.',
  'B5': 'Ziffern, die ein Modul setzt, helfen dir, zählen aber nicht mehr als dein Zug.',
  'B6': 'Lupe und LUNA zeigen nie mehr auf eine Zelle im Störsignal.',
  'B7': 'Übertakten bringt jetzt immer ein wirksames Ereignis mehr. Nebel wird neben „Einzigartig“ nicht mehr ausgewählt.',
  'B8': 'Ein beschädigter Run wird beim Laden erkannt und beendet, die Startseite sagt es einmal. Alles andere bleibt.',
  'B9': 'Mit dem Kühler steht bei Überspannung, was wirklich gilt: Der erste Kurzschluss kostet 1 Ladung, jeder weitere 2.',
  'B10': 'Wer den Kondensator ausbaut, gibt auch die Ladung vom Einbau zurück. Die letzte Ladung bleibt immer.',
  'S9': 'Nach Etage 100 wird Endlos jetzt alle 10 statt 20 Etagen härter. Angefangene Runs behalten die alten Schritte. Bestwerte über 100 Etagen aus älteren Versionen sind damit nicht mehr ganz vergleichbar.',
  'S7': 'Die lange Kette ist kürzer: CHROMA nach 8 statt 15 Rätseln, PIXA, SWAP und CLUMP nach 5 statt 10.',
  'G9': 'Der Akku nutzt die LED-Farbe des Roboters. Bei ERROR ist er jetzt bernsteinfarben statt rot.',
  'G10': 'Erinnerungen sind kleine Pixel-LEDs, und das Zeichen für Endlos ist ein Pixelbild.',
  'G11': 'Die Lichtschlitze beginnen weiter rechts, es sind fünf statt sechs. „Wähle deinen Weg“ hat normale Schriftfarbe.',
  'G12': 'Alle Reiter im Archiv nutzen dieselbe Art Zeichen, die Rohstoffe haben Bilder, „+n“ sitzt neben dem Roboter statt auf der Antenne, die Boss-Regel heißt „Punktspiegel“, und schräge Wege sind Pixeltreppen.',
  'T10': 'Die genannten Wörter sind geordnet: „Rauschen weg“, „Punktspiegel“, „Unter Strom“ statt „Übertaktet“ und „Ereignisse“ statt „Flüche“. Englisch nutzt überall relay, mainframe, hint und blackout. Offen: die Errungenschaft auch in der Play Console umbenennen.',
  'T11': 'Der Text sagt jetzt: ab Etage 91 so schwer wie Stufe 5, nach Etage 100 noch härter.',
  'T12': 'Wer zweimal nur tippt, bekommt den Hinweis: nach oben wischen = 1, nach unten = 0.',
  'T13': 'HEXAs englischer Text passt in die Zeile, BYTE sagt nichts mehr doppelt, und 23 unbenutzte Texte sind weg.',
  'K10': 'Die Tests laufen mit einem Befehl in Teilen nebeneinander, die langen Tipp-Tests getrennt. Die WACHT-Tests geben keine Fehlerzeilen mehr aus. In den Einstellungen der WACHT-Testversion gibt es „spielen wie im Store“.'},
 "danach": {"G10": [("n_archiv.webp", "Nachher: LEDs für Erinnerungen, einheitliche Reiter.")], "G12": [("n_stoffe.webp", "Nachher: Rohstoffe mit Bildern."), ("n_karte3.webp", "Nachher: Wege als Pixeltreppen, Text in normaler Farbe.")], "B9": [("n_kuehler.webp", "Nachher: der Text mit Kühler.")], "G2": [("n_roboter.webp", "Nachher: neutrale Rahmen, Stufe als Zahl, Art als Form.")], "G4": [("n_karte2.webp", "Nachher: größere Schrift, Haken, höhere Felder.")], "G6": [("n_tipp.webp", "Nachher: Der Tipp hat unter dem Raster Platz.")], "K9": [("n_start.webp", "Nachher: das neue Startbild.")], "G1": [("n_uebertakten.webp", "Nachher: Übertakten steht fest über dem Startknopf.")], "T1": [("n_loeschen.webp", "Nachher: eigenes Fenster.")], "T2": [("n_karte.webp", "Nachher: Karte mit allen Regeln und dem Lohn für das Rätsel.")]},
 "zuerst_text": "In dieser Reihenfolge. Die ersten beiden Punkte betreffen auch Spieler der Store-Version. Durchgestrichen = erledigt.",
 "zuerst": [
  (["S1"], "Einfrieren beim Endgegner beheben", "MIRA darf nicht in einen Spiegel-Sektor. Dazu eine Grenze beim Rätselbau."),
  (["B1"], "Doppeltes Zählen sperren", "Eine geschaffte Station darf nur einmal zählen. Sonst stimmen Rangliste, Punkte und Freischaltungen nicht."),
  (["T1"], "Löschen richtig absichern", "„Fortschritt löschen“ und „Run abbrechen“ brauchen ein eigenes Fenster statt zweimal Tippen auf dieselbe Stelle."),
  (["T2"], "Alle Regeln auf der Karte zeigen", "Bei 37 % der Rätsel-Stationen fehlt eine Regel. Ohne diese Angabe kann man den Weg nicht sinnvoll wählen."),
  (["G1"], "Übertakten ganz sichtbar machen", "Das neue Ziel für Profis ist abgeschnitten oder gar nicht zu sehen."),
  (["S2", "S3"], "Wege und Raten ausbalancieren", "Das normale Rätsel braucht einen eigenen Lohn. Der zweite Kurzschluss im selben Rätsel sollte mehr kosten."),
  (["B2"], "Beim Rätselbau nicht stehen bleiben", "Große Rätsel brauchen weiter einige Sekunden. In dieser Zeit soll das Bild nicht einfrieren."),
  (["T5", "T4", "T9"], "Texte angleichen", "Stufenbeschreibungen, die zwei „Werkstatt“-Seiten und die Erinnerungen am Speicher."),
  (["A3"], "Website nachziehen", "Neues Icon, neue Bilder und 42 Roboter. Der Datenschutztext (K7) ist schon ergänzt.")],
 "gut": """- **Die Rätsel sind sauber.** 437 neue Rätsel gebaut: alle nur mit den Tipps lösbar, kein falscher Tipp.
- **Der Spielstand hält.** 431 Neustarts mitten im Spiel, kein verlorener Stand. Runs aus 1.5.0 laufen unverändert weiter.
- **Tipps erklären das Warum.** Die Einführung führt Schritt für Schritt, und das Spiel geht ganz ohne Ton.
- **Eigener Look.** Dunkles Gehäuse, eine Schrift, klare Roboter. 0 und 1 erkennt man auch ohne Farbe.
- **Viel Abwechslung.** 98 verschiedene Wegfolgen in 400 Karten, 42 Roboter, ein guter Sammelbogen.
- **Übersetzung vollständig.** 1561 Texte auf Deutsch und Englisch, keiner fehlt.""",
 "entscheiden": """- ~~**Endlos nach Etage 100 schneller härter** (S9)~~: erledigt, alle 10 statt 20 Etagen.
- ~~**Wartung und Punkte** (B3)~~: erledigt, sie zählt mit.
- ~~**Kurzschluss teurer** (S3)~~: erledigt, ab Stufe 2 kostet der zweite im selben Rätsel 1 mehr.
- ~~**Übertakten neu ordnen** (S5)~~: erledigt, spürbare Schritte stehen vorn.
- ~~**Welche Spiele gehören zur Familie** (A4)~~: Bits & Bolts, Bots & Boots, Amps & Arcs und BABEL Werkstatt. Echoes & Encores pausiert.""",
 "belege": {"G1": [("b1_uebertakten_abgeschnitten.webp", "Die Tasten − und + sind unten abgeschnitten, die Erklärung fehlt.")], "G4": [("b2_karte_pixel_linien.webp", "Karte vergrößert: kleine, blasse Schrift bei den kommenden Stationen.")],
  "G2": [("b3_roboterkacheln.webp", "Rahmen und Leiste nutzen dieselben Farben für zwei verschiedene Dinge.")], "G3": [("b4_symbole_punkte_akku.webp", "Oben die zu kleinen Symbole, darunter Erinnerungs-Punkte und ERRORs Akku.")],
  "G11": [("b5_reiter_und_kopfzeile.webp", "„hast“ liegt auf den Lichtschlitzen.")], "G5": [("b6_roboter_40_auf_32.webp", "MIRA in voller Größe (links) und verkleinert auf 0,79 (rechts, nachgerechnet).")],
  "A3": [("6_website_bnb.webp", "Links die Website, rechts das Spiel heute.")]},
 "galerie": [("02_startseite.webp", "Startseite"), ("12_neuer_run.webp", "Roboter wählen"), ("14_karte_gabelung.webp", "Karte mit Wegen"), ("16_modulwahl.webp", "Modul wählen"), ("20_raetsel_GATE.webp", "Rätsel mit GATE"),
  ("21_tipp_BYTE.webp", "Tipp mit Begründung"), ("22_endgegner.webp", "Hauptrechner"), ("09_roboter_lacke.webp", "Lacke mit Bronze und Silber"), ("11_archiv_modules.webp", "Archiv: Module"), ("06_statistik.webp", "Statistik")],
 "pruefung": SCHLUSS},
"wacht": {
 "name": "Amps & Arcs: WACHT", "slug": "review-wacht", "anderes": "bnb", "marke": "WACHT", "check": "WACHT",
 "stand": "Testversion, noch nicht im Store",
 "urteil": """WACHT hat das bessere Brett und das Zeug zu einem starken Spiel: eigene Handschrift, klare Karten, ein stabiler Regelkern. Es ist aber noch nicht reif für den Store.

Ein Fehler muss sofort weg: Nach jedem Neustart der App gelten alle Erfolge als nicht geschafft. Danach zählen drei Dinge am meisten: das Tempo in der Bauphase, der Endboss, den man nie besiegen muss, und Texte, die etwas anderes sagen als die Regeln tun.""",
 "bereiche": [
  {"kz": "B", "datei": "wacht_bugs", "name": "Fehlersuche", "note": 6, "kurz": "Kein Absturz in fast 900 Wellen. Erfolge gehen beim Neustart verloren."},
  {"kz": "S", "datei": "wacht_design", "name": "Spieldesign und Balance", "note": 6, "kurz": "Nicht zu schwer. Endboss läuft durch, die zweite Hälfte ist zu ruhig."},
  {"kz": "G", "datei": "wacht_grafik", "name": "Grafik und Stil", "note": 7, "kurz": "Starkes Brett. Gold und Rot haben zu viele Bedeutungen."},
  {"kz": "T", "datei": "wacht_bedienung", "name": "Bedienung und Texte", "note": 6, "kurz": "Gute Bau-Vorschau. Wichtige Regeln stehen nirgends, einige Texte sind falsch."},
  {"kz": "A", "datei": "stil_aussen", "name": "Stil nach außen", "note": 6, "kurz": "Menüs passen zu Bits & Bolts. Name, Farbe und Website nicht.",
   "kurzurteil": "In den Menüs passt WACHT gut zu Bits & Bolts, der Baukasten ist derselbe. Ungeklärt sind Name und Farbe: Der Vorspann sagt rot „Amps & Arcs“, die Startseite grün „Wacht“. Die Website zeigt noch das alte Spiel."},
  {"kz": "K", "datei": "technik", "name": "Technik und Veröffentlichung", "note": 5, "kurz": "Bauphase rechnet zu viel, der Weg vom alten Spiel zum neuen fehlt.",
   "kurzurteil": "WACHT ist noch nicht reif. Die Bauphase rechnet in jedem Bild viel zu viel. Beim Update stünden alte Spieler ohne ihren Fortschritt da, und neue Spieler kämen in Bits & Bolts über dieses Spiel nicht mehr an REX.",
   "gut": """- **Die Wellen rechnen schnell.** Welle 80 mit 26 Türmen: im Mittel 1,3 ms je Schritt am PC.
- **Unterbrechungen schaden nicht.** Nach einer Pause der App springt die Welle nicht vor.
- **Sicheres Speichern.** Erst eine Nebendatei schreiben, prüfen, die alte als Sicherung behalten.
- **Sparsame Rechte.** Im alten Store-Paket 0.21.1 nur Vibration und die BABEL-Verbindung. Ein Paket von WACHT wurde nicht geprüft."""}],
 "titel": {
  "B1": "Nach jedem Neustart sind alle Erfolge weg", "B2": "Die Zurück-Taste beendet die App", "B3": "Tipps am Wellenende treffen falsche Tasten", "B4": "Die Kern-Anzeige steht während der Welle still",
  "B5": "NEU kostet im ersten Lauf Schrott und bringt nichts", "B6": "Die Freischaltung der Wartung geht wieder verloren", "B7": "Die Ziel-Taste wirkt in der laufenden Welle nicht", "B8": "Chips und Kondensator wirken nicht wie beschrieben",
  "B9": "BIOS BAULAND ist ein reiner Nachteil", "B10": "Gerostete Netze verstärken weiter", "B11": "Die Anleitung hält die Welle nicht an", "B12": "RÜCKGÄNGIG stellt nicht alles her", "B13": "PANZERGLAS verfällt still",
  "B14": "Nach App-Ende auf dem Sieg-Blatt ist Endlos weg", "B15": "Falsches Ende-Blatt nach Aufgeben", "B16": "Kleine Lücken beim Speichern", "B17": "Gesammelte Kleinigkeiten in den Regeln",
  "S1": "Der Endboss läuft durch, und man gewinnt trotzdem", "S2": "Der Start-Bauplan entscheidet fast allein", "S3": "Leerlauf in Welle 11–19", "S4": "Die Lern-Karte ist für Anfänger die schwerste",
  "S5": "Die Wand für Einsteiger ist Welle 5–8", "S6": "Der Bolzer ist Pflicht, Netze und Sperren sind Beiwerk", "S7": "OKTA ist zu stark", "S8": "Jeder Lauf hat dieselben Wellen und Bosse", "S9": "Chips und BIOS sind ungleich stark",
  "G1": "Werk-Karten sehen immer ausgewählt aus", "G2": "Dieselbe Sache hat verschiedene Bilder", "G3": "Rot heißt zu vieles", "G4": "Texte liegen übereinander", "G5": "Der Lufteinlass stößt mit anderem zusammen",
  "G6": "Viele Spieltexte sind sehr klein", "G7": "Bei Farbenblindheit fallen Familien zusammen", "G8": "Gegner sind klein und werden verdeckt", "G9": "Pixelgrößen mischen sich", "G10": "Kleinere Farbbrüche",
  "G11": "Der Kartenname liegt auf der Spur", "G12": "Blätter sind schlecht gefüllt",
  "T1": "Zurück-Taste schließt die App", "T2": "Die Sonderregeln der Karten stehen nirgends", "T3": "Im Englischen sind Zahlen vertauscht", "T4": "Mehrere Chips tun weniger, als da steht", "T5": "Zinsen, Sicht, Ausbau und Viertel werden nie erklärt",
  "T6": "Der Würfel bringt im geführten Lauf dieselben Karten", "T7": "Hinweise passen nicht zum Bild", "T8": "Viele Tippflächen sind zu klein", "T9": "Der Rechenkarte fehlt bei starken Türmen das Ergebnis", "T10": "BIOS und Vorschau stimmen nicht überein",
  "T11": "Pause → Menü → Weiter setzt eine schlechte Welle zurück", "T12": "Werk-Karten sehen gewählt aus", "T13": "Falsche Werte auf Karten", "T14": "Das Gegner-Blatt läuft in die Tasten", "T15": "Ungenaue Beschreibungen", "T16": "Begriffe schwanken", "T17": "Verkaufen geht zu leicht",
  "A1": "Die Website zeigt noch das alte Spiel", "A2": "Ein Spiel, mehrere Namen", "A4": "Drei Fassungen der BABEL-Familie", "A5": "BYTE sieht dreimal anders aus", "A6": "Rot im Vorspann, grün auf der Startseite",
  "A7": "WACHT schreibt kleiner als die Reihe", "A8": "Gleiche Dinge heißen in beiden Spielen anders", "A9": "Die Kopfzeile ist nachgebaut, aber nicht gleich", "A10": "Verlauf und Tasten wirken wie eine andere Handschrift",
  "A11": "Die Version ist noch die des alten Spiels", "A12": "Welt ohne Feinde, Texte mit Gegnern",
  "K1": "Die Bauphase wird immer langsamer", "K2": "Roboter und Lacke werden nicht mehr an Bits & Bolts gemeldet", "K3": "Der alte Spielstand wird beim Update nicht gelesen", "K5": "Die Bildrate wird in Ruhe nicht gesenkt",
  "K6": "Am Wellenende wird 19-mal gespeichert", "K7": "Die Datenschutzseite beschreibt das alte Spiel", "K8": "Version und Google-Teil stammen vom alten Spiel", "K10": "1637 Fehlerzeilen verdecken echte Testfehler"},
 "doppelt": {"T1": "B2", "B8": "T4", "T6": "B5", "T12": "G1", "A11": "K8", "A7": "G6"},
 "geprueft": ["B1", "B2", "B4", "T2", "T3", "K1", "K3", "G1", "G4"],
 "nachtrag": {"B1": "**Nachgestellt:** Vor dem Neustart steht `[2, 14]` im Speicher, danach `[2.0, 14.0]`. Die Abfrage nach Erfolg 2 ergibt dann „nein“.",
  "K1": "**Nachgeprüft** ist der Aufruf im Code: Die Abdeckung wird beim Zeichnen des Bretts und noch einmal für die Tasten gerechnet. Die Zeiten hat der Prüfer gemessen, am Handy ist nichts gemessen."},
 "erledigt": {
  'B1': 'Errungenschaften überleben den Neustart, doppelte Einträge verschwinden beim Laden.',
  'B2': 'Zurück schließt Blätter, öffnet im Spiel die Pause und beendet die App nur noch auf der Startseite.',
  'B3': 'Nach jedem Wechsel nimmt das Spiel 0,35 Sekunden keine Tipps an. Einen Chip ablehnen braucht zwei Tipps.',
  'B4': 'Der Kern verliert in der Welle sofort sichtbar Leben. Ist er leer, endet die Welle gleich.',
  'B8': 'Siehe T4.',
  'T1': 'Siehe B2.',
  'S1': 'Das Rauschen kommt über Spur A. Erreicht es den Kern, ist der Run verloren, nur der Zweite Kern hilft noch einmal. Das steht auch im Gegner-Blatt und in der Anleitung.',
  'S2': 'PATCH, VOLT, GATE, CLUMP, XOR und MIRA starten mit 40 statt 30 Schrott.',
  'S5': 'Auf Stufe 0 gibt es 20 Schrott, wenn Spur B aufgeht. In einer Stichprobe gewann der Anfänger-Bot danach 12 statt 7 von 47 Runs (zusammen mit S1 und S2).',
  'G1': 'Ausgewählt heißt jetzt überall: heller, dicker Rahmen. Gold steht nur noch für Werke.',
  'G2': 'Laden, Infofeld, Archiv, Anleitung und Ziehen zeigen dieselben Maschinen wie das Brett. Im ersten Run spricht der richtige BYTE.',
  'T2': 'Beim Start steht die Regel der Karte unter ihrem Namen, ein Tipp auf „K2“ oben links zeigt sie wieder. Das Gegner-Blatt nennt das echte Tempo.',
  'T3': 'Die drei vertauschten Sätze stimmen, ein Test prüft sie.',
  'T4': 'Spannungsspitze und Nachhall wirken bei allen Türmen, Langer Atem und Kondensator auch bei LOOP, HEXA und NULL. Was einem Roboter nichts bringt, wird ihm nicht mehr angeboten.',
  'T5': 'Die Anleitung hat eine zweite Seite zu Schrott, Ausbau, Vierteln und Gegnern. Nach einer Niederlage steht ein Tipp gegen den gefährlichsten Gegner dabei.',
  'T12': 'Siehe G1.',
  'K1': 'Das Spiel merkt sich die Abdeckung und rechnet nur neu, wenn sich auf dem Brett etwas ändert. Mit 26 Gebäuden am PC: 0,02 statt 3,3 Millisekunden je Bild für diesen Teil. Am Handy noch nicht gemessen.',
  'K6': 'Am Wellenende werden die Zähler einmal gespeichert statt 19-mal.',
  'S3': 'Neu ist Ausbau IV: 70 Schrott, 60 % mehr Schaden, nur Türme, höchstens drei zugleich. Ab Stufe 1 wird Flicken jedes Mal 10 teurer, und die Gegner in Welle 11 bis 19 haben 30 % mehr Leben. Beim guten Bot auf Stufe 1 traf danach in 9 von 134 dieser Wellen etwas den Kern, vorher in 1 von 135. Stufe 0 ist nur durch Ausbau IV und die Karten verändert.',
  'S4': 'Spur C auf der Soundkarte ist 8 statt 4 Felder lang, die Grafikkarte hat 14 Löcher. Der Anfänger-Bot gewinnt auf Stufe 0 jetzt 13 von 47 Runs auf Karte 1, 29 von 45 auf Karte 2 und 17 von 67 auf Karte 3. Die Grafikkarte ist damit wirklich die schwerste, die Soundkarte aber für Anfänger noch fast so schwer. BAULAND kommt nur noch, wenn das Brett Löcher hat.',
  'B5': 'Der feste Laden gilt nur als erstes Angebot, der Würfel bringt neue Karten.',
  'T6': 'Siehe B5.',
  'B6': 'Jede geflickte Sperre zählt sofort, auch wenn der Run abgebrochen wird.',
  'B7': 'Das neue Ziel gilt sofort, auch in der laufenden Welle.',
  'B9': 'Die Grafikkarte hat jetzt Löcher, und BAULAND wird nur angeboten, wenn es welche gibt.',
  'B10': 'Gerostete Netze und Bremsspulen helfen ihren Nachbarn bis zum Wellenende nicht mehr.',
  'B11': 'Die Anleitung hält die Welle an.',
  'B12': 'RÜCKGÄNGIG stellt Laden und Zähler mit her und verschwindet nach der nächsten Aktion.',
  'B13': 'Nur GLASKANONE senkt den Kern. PANZERGLAS bleibt erhalten, die Pufferzelle senkt nie.',
  'B14': 'Nach einem Neustart ist das Sieg-Blatt mit „Endlos weiter“ wieder da.',
  'S6': 'Puls macht 4/7/11 statt 3/5/8 Schaden, der Kühler gibt 30/45/65 statt 25/35/50 %. Den Bolzer zu schwächen kostete im Test nur Siege, er bleibt also der stärkste Turm (37 % des Schadens). Der Puls stieg nur von 6 auf 7 %.',
  'S7': 'Acht Arme bringt höchstens 12 Schrott je Welle. Der gute Bot gewann damit auf Stufe 3 noch 9 statt 13 von 21 Runs, ähnlich oft wie mit anderen Robotern. Beim Anfänger-Bot blieb es bei 8 von 19.',
  'G3': 'Die Reichweite ist jetzt hell. Rote Flächen auf der Spur heißen nur noch: hier trifft kein Turm.',
  'G4': 'Zahlen stehen am Spaltenende, lange Wörter werden gekürzt, und der Titel bleibt im Blatt.',
  'G5': 'Der Lufteinlass sitzt auf der Grafikkarte auf einem Loch und auf der Netzwerkkarte neben dem Start von Spur B. Er bleibt immer frei.',
  'G6': 'Die Texte im Spiel haben mindestens Größe 30. Nur die eingeklappten BIOS- und Chip-Karten sind kleiner, ein Tipp zeigt sie groß.',
  'G7': 'Sperren sind deutlich heller als Türme und auch bei nachgestellter Rotblindheit zu unterscheiden.',
  'G8': 'Panzerzahl und Zeichen stehen über dem Lebensbalken, die Figur bleibt frei. Der Rostfleck hat einen hellen Rand.',
  'T7': 'Die Hinweise nennen die echten Tasten, die Fähigkeit steht mit Namen auf ihrer Taste, und die Sprechblase verdeckt die Vorschau nicht mehr.',
  'T8': 'Kleine Tasten reagieren auch knapp daneben, mindestens 48 dp groß. Sechsecke und breite Bildschirme (9:16) sind unverändert.',
  'T9': 'Das Ergebnis steht groß in der Kopfzeile und fällt nie mehr weg.',
  'T10': 'Vorschau, Gegner-Blatt und Welle rechnen gleich. BLINDFLUG sperrt das Blatt, NEBENLEITUNG kommt erst mit offener Spur C.',
  'T11': 'Die Welle wartet im Menü und geht danach weiter. Nur wenn die App ganz beendet wird, beginnt sie neu.',
  'T13': 'Linse, Scheinwerfer, Magnet, Tresor und Entlader zeigen sinnvolle Werte.',
  'A5': 'Vorspann und Hinweise zeigen den heutigen BYTE.',
  'K5': 'In Menüs und ruhiger Bauphase 30 Bilder je Sekunde, nach einer Berührung und in der Welle 60. Am Handy noch nicht gemessen.',
  'A4': 'Bits & Bolts und WACHT zeigen im Vorspann dieselben vier Spiele: Bits & Bolts, Bots & Boots, Amps & Arcs und BABEL Werkstatt. Bots & Boots und die Werkstatt zeigen jetzt denselben Vorspann. Der Store-Text ist angepasst, aber noch nicht hochgeladen.',
  'A8': 'WACHT sagt jetzt auch „Run“, „Errungenschaften“ und „Run abbrechen“ und schreibt das Datum gleich.',
  'A1': 'Die Seite zu Amps & Arcs ist neu geschrieben, mit Bildern, Robotern, Gegnern und Stufen direkt aus dem neuen Spiel.',
  'A2': 'Das Spiel heißt überall „Amps & Arcs“. „WACHT“ steht nur noch im Code.',
  'K2': 'Lacke und Glows gelten wieder in beide Richtungen, wählbar unter „Roboter“. REX ist der 13. Roboter und kommt mit einem Sieg auf Stufe 5. Mit zwei echten Apps am Handy ist das noch nicht getestet.',
  'K3': 'Der alte Spielstand zieht beim ersten Start um: Sprache, Lacke, Glows, Meisterlacke und passende Errungenschaften. Ein Blatt erklärt, was neu ist. Die alte Datei bleibt liegen.',
  'S8': 'Welle 6–9, 11–14 und 15–19 haben je ein Thema: PANZER, LUFT oder SCHWARM. Die Reihenfolge wechselt von Run zu Run und steht vorher über dem Brett. Neu ist ein zweiter Endboss, der Hitzestau: Er bremst Türme im Umkreis 2. Im Test gewann der gute Bot gegen beide Bosse gleich oft (je 60 von 87 Runs). Der geführte erste Run bleibt, wie er ist.',
  'G9': 'Gegner, Eliten und Bosse haben auf dem Brett gleich große Bildpunkte, auch ihre Kreise und Schilder sind aus Pixeln. Eliten sind glatter vergrößerte Bilder ihrer Grundform, noch keine eigenen Zeichnungen.',
  'A6': 'Der Titel ist rot wie im Vorspann und auf der Website.',
  'K7': 'Die Datenschutzseite hat einen Abschnitt zum neuen Spiel ab Version 0.30. Der Text zur heutigen Store-Fassung bleibt, bis die neue erscheint.',
  'K10': 'Die Tests zeichnen jetzt im richtigen Moment, die 1637 Fehlerzeilen sind weg. In den Einstellungen der Testversion gibt es „spielen wie im Store“, dann gilt die echte Freischaltung.',
  'B15': 'Nach dem Abbrechen steht „RUN ABGEBROCHEN“, ohne alte Stoffe. „NEUER REKORD!“ kommt nur, wenn die Bestmarke vor dem Run übertroffen ist.',
  'B16': 'Halten, Zielwahl, BIOS-Neuwurf und der Start der Welle speichern jetzt. Am Wellenende wird erst der Run geschrieben. Die Reihenfolge der Gebäude bleibt beim Laden gleich.',
  'B17': 'Alle Punkte behoben, auch Episch-Garantie, Sicht-Hilfe und die Tauschregeln für Karte 2 und 3. Im Test blieb die Schwierigkeit fast gleich: guter Bot auf Karte 2 65 statt 64 von 78 Siegen, auf Karte 3 39 statt 43 von 71.',
  'S9': 'Neu gemessen, mit gleichen Runs mit und ohne Chip. PANZERGLAS ist nicht mehr zu stark. Der Zweite Kern brachte 35 Punkte, andere epische Chips etwa 12. Er gibt jetzt 5 Leben dazu und weiterer Schaden zählt: 13 Punkte.',
  'G10': 'Sperren sind überall stahlgrau, die Fähigkeit überall cyan, das Klebefeld ist honigfarben. Der Text zur Schwierigkeit ist neutral. Die Zahlen 0 bis 5 behalten ihre Farben, weil Bits & Bolts dieselben hat.',
  'G11': 'Kartenname, neue Spur und Thema stehen im Streifen über dem Brett, ohne Lichtschein darin.',
  'G12': 'Das Störungs-Blatt ist so hoch wie seine Liste, BIOS- und Chip-Karten füllen ihr Blatt mit größerer Schrift. Bilder sind eingerückt, Schilder rechtsbündig, Reiter überall gleich.',
  'T14': 'Die Liste passt immer ins Blatt, auch mit 15 Arten und auf 16:9.',
  'T15': 'Kurzschluss, Notflicken, LOOP, GATE, NULL und REX sagen jetzt genau, was sie tun, auch bei Bossen. Die halben Sätze im Archiv haben ihre Zahlen.',
  'T16': '„Nachteil:“ statt „Haken:“, „Kern“ statt „Chip in der Mitte“, „Reparieren“ für Sperren. Englisch einheitlich: district, map, tier.',
  'T17': 'Ein Verkauf lässt sich bis zur nächsten Aktion oder bis zum Start der Welle zurücknehmen, mit einer größeren Taste.',
  'A9': 'Taste, Titel, Rubrik und Rand haben die Maße von Bits & Bolts, in allen Menüs.',
  'A10': 'Siege im Verlauf sind bernsteinfarben mit Rahmen. Alle Tasten stehen in normaler Schreibweise.',
  'A11': 'Version 0.30.0 mit Code 48.',
  'A12': 'Das Spiel sagt überall „Störung“ statt „Gegner“.'},
 "zuerst_text": "In dieser Reihenfolge. Die ersten vier Punkte sind klein und lassen sich zusammen beheben.",
 "zuerst": [
  (["B1"], "Erfolge überleben den Neustart nicht", "Zahlen kommen aus der Datei als Kommazahlen zurück und werden nicht mehr erkannt. Eine kleine Umwandlung beim Laden reicht."),
  (["B2"], "Zurück-Taste öffnet Pause statt die App zu schließen", "Eine Zeile fehlt, in Bits & Bolts ist sie schon da."),
  (["K1", "K6"], "Bauphase schnell machen", "Die Abdeckung merken statt in jedem Bild neu zu rechnen. Am Wellenende nur einmal speichern."),
  (["B3", "B4"], "Wellenende und Kern-Anzeige", "Nach dem Wechsel kurz keine Tipps annehmen. Der Kern muss während der Welle sichtbar Leben verlieren."),
  (["S1"], "Dem Endboss Bedeutung geben", "Über Spur A schicken, und wenn er durchkommt, ist der Lauf verloren. Im Versuch blieb die Siegquote auf Stufe 0 fast gleich."),
  (["S2", "S5"], "Fairer Start", "Sechs Roboter bekommen 10 Schrott mehr. Auf Stufe 0 gibt es einen Zuschuss, wenn Spur B aufgeht."),
  (["T2", "T3", "T4", "T5"], "Regeln zeigen, Texte richtigstellen", "Kartenregeln beim Start, eine zweite Seite Anleitung, vertauschte Zahlen im Englischen, wirkungslose Chips."),
  (["G1", "G2", "G3"], "Farben und Bilder vereinheitlichen", "Gold nur für „Werk“, ein heller Rahmen für „gewählt“, überall dieselben Maschinenbilder."),
  (["K3", "K2", "A2", "A1", "K8"], "Vor dem Store: der Weg vom alten zum neuen Spiel", "Alten Spielstand übernehmen, REX und Lacke, ein Name, neue Website, neue Versionsnummer.")],
 "gut": """- **Stabil.** 108 Läufe mit Zufallstasten, alle Roboter, Karten und Stufen: kein Absturz, keine endlose Welle.
- **Das Brett ist der Star.** Platine, Kupferbahnen und kleine Maschinen haben eine eigene Handschrift. Die drei Karten verwechselt man nicht.
- **Bauen fühlt sich durchdacht an.** Das Gebäude schwebt über dem Finger, unpassende Felder werden dunkel, unten steht die Rechnung.
- **Die Stufen steigen gleichmäßig.** Ein vernünftiger Bot gewinnt von Stufe 0 bis 5 zu 87, 87, 81, 73, 62 und 39 %.
- **Die Länge passt.** Geschätzt rund 20 Minuten je Lauf, mit etwa acht Entscheidungen je Welle.
- **Ohne Ton spielbar**, und Englisch ist in allen geprüften Bildschirmen vollständig.""",
 "entscheiden": """- **Name** (A2): groß „Amps & Arcs“ auf der Startseite, „WACHT“ nur intern? Empfehlung: ja, dann passt es zu App, Store und dem Wort BABEL.
- **Farbe** (A6): Rot wie im Vorspann oder Grün wie auf der Startseite? Empfehlung: Rot, weil Grün auf der Website für Bots & Buddies steht.
- **Endboss** (S1): verloren, wenn er durchkommt? Empfehlung: ja, zusammen mit Spur A.
- **Alter Spielstand** (K3): was sollen Spieler von 0.21.1 behalten? Empfehlung: Sprache, Lacke und passende Erfolge, mit einem Hinweisblatt.
- **Google-Rangliste** (K8): gleich zum Start oder später? Empfehlung: später, wenn die Balance steht.""",
 "belege": {"G4": [("1_text_ueberlappt.webp", "Akku, Schrottsammler und Endblatt mit übereinander liegenden Texten.")], "G1": [("2_amber_werk_oder_gewaehlt.webp", "Goldener Rahmen: einmal gewählt, einmal nur ein Werk.")],
  "G5": [("3_luft_und_kartenname.webp", "„LUFT“ klebt auf dem Kühler, der Kartenname liegt auf dem Brett.")], "G8": [("4_gegner_pixelgroessen.webp", "Gegner mit Schildern und verschieden großen Pixeln.")],
  "G7": [("5_farbenblind_normal_deutan_protan.webp", "Normal, Grünschwäche, Rotschwäche (nachgerechnet).")], "G2": [("6_zwei_bildsprachen.webp", "Kürzel, Maschine und Pfeil für Türme, zwei Fassungen von BYTE.")],
  "A1": [("5_website_wacht.webp", "Links die Website mit dem alten Spiel, rechts das Spiel heute.")], "A2": [("3_name.webp", "Vorspann „Amps & Arcs“ in Rot, Startseite „Wacht“ in Grün.")], "A5": [("4_byte.webp", "BYTE im Vorspann und als Sprecher im ersten Lauf.")]},
 "galerie": [("start.webp", "Startseite"), ("wahl.webp", "Roboter wählen"), ("w3_laden.webp", "Bauphase mit Laden"), ("v3_ziehen.webp", "Ziehen mit Vorschau"), ("w5_welle.webp", "Welle auf Karte 1"), ("karte2_welle.webp", "Karte 2: Netzwerkkarte"),
  ("karte3_bau.webp", "Karte 3: Grafikkarte"), ("w6_bios.webp", "BIOS-Meldung"), ("e3_ende.webp", "Niederlage"), ("stat.webp", "Statistik")],
 "pruefung": SCHLUSS},
"ll": {
 "name": "Lines & Loads", "slug": "review-lines-and-loads", "anderes": "bnb", "marke": "L&L", "check": "Lines & Loads",
 "stand": "Testversion mit neuem Aussehen, noch nicht im Store",
 "urteil": """Lines & Loads sieht gut aus und hat einen starken Kern: Alle 32 Ziele sind lösbar, die Regeln sind stimmig, die Roboter leben. **Spielbar im Sinne von „jemandem in die Hand geben“ ist es noch nicht.**

Drei Fehler treffen fast jeden Spieler in der ersten Stunde: Der erste eigene Roboter lässt sich nicht bauen, weil der Knopf fehlt. BYTE steckt nach einem falschen Tipp für immer fest. Und nach jedem Neustart der App bleiben Roboter stehen. Die ersten beiden sind schnell behoben. Danach kommen der Programm-Editor und die Frage, wie das Spiel das Programmieren mehr belohnt.

**Nachtrag 28.12.2026:** Die drei kritischen Fehler sind behoben und getestet. Durchgestrichen heißt: im Spiel geändert. Die Noten stammen von vor den Änderungen.""",
 "bereiche": [
  {"kz": "B", "datei": "ll_bugs", "name": "Fehlersuche", "note": 5, "kurz": "Kein Absturz bei 16.000 Zufallstipps. Feststecken und Laden sind kaputt."},
  {"kz": "E", "datei": "ll_neuling", "name": "Einstieg: die erste Stunde", "note": 4, "kurz": "Starke erste 20 Sekunden, dann fehlt der Knopf für den ersten Roboter."},
  {"kz": "S", "datei": "ll_design", "name": "Spieldesign und Balance", "note": 6, "kurz": "Alles lösbar. Programmieren lohnt sich zu wenig."},
  {"kz": "G", "datei": "ll_grafik", "name": "Grafik und Animation", "note": 7, "kurz": "Aus einem Guss, flüssige Wege. Gedränge auf der Karte ist unlesbar."},
  {"kz": "T", "datei": "ll_bedienung", "name": "Bedienung und Texte", "note": 5, "kurz": "Alles mit einem Finger möglich. Der Editor verliert Arbeit, Tasten sind zu klein."},
  {"kz": "A", "datei": "ll_aussen", "name": "Stil nach außen", "note": 6, "kurz": "Im Spiel klar aus der Familie. Store, Icon und Website zeigen das alte Spiel."},
  {"kz": "K", "datei": "ll_technik", "name": "Technik und Veröffentlichung", "note": 6, "kurz": "Schneller, gut getesteter Kern. Spielstand ohne Sicherung, Paket nicht bereit."}],
 "titel": {
  "B1": "BYTE hebt Staub auf und wird ihn nie wieder los", "B2": "Nach dem Laden bleiben Roboter mit vollen Händen stehen", "B3": "SCHRITT bis zur Lösung führt in einen Bildschirm ohne Knöpfe",
  "B4": "Ein Roboter mit leerem Akku ist verloren", "B5": "Ein erfülltes Ziel schließt den Editor und wirft Änderungen weg", "B6": "Abgelegtes Werkzeug und neue Gebäude klemmen Roboter ein",
  "B7": "Ein unlesbarer Spielstand wird still überschrieben", "B8": "Ein fertiger Bauplatz lässt sich noch abreißen und verdoppelt Material", "B9": "GEHE ZU ohne Ort: kein Hinweis, nur Skriptfehler",
  "B10": "Abbrechen nach einem Test holt das alte Programm nicht zurück", "B11": "Warten auf ein abgerissenes Gebäude endet nie", "B12": "Herausforderungen: Entwürfe gehen verloren, die Wertung ist austricksbar",
  "B13": "Eigene Bausteine und fremde Disketten können bremsen", "B14": "Kleinkram bei Neuanfang, Besuchen und Montage",
  "E1": "Der erste Roboter lässt sich nicht bauen, der Knopf fehlt", "E2": "BYTE kann nichts ablegen", "E3": "In der Übung verschwindet der Start-Knopf, die richtige Lösung zählt nicht", "E4": "Aus einer Schleife kommt man im Editor nicht heraus",
  "E5": "Nach einem Fehler hängt auch das verbesserte Programm", "E6": "Die ersten vier Ziele gehen ganz ohne Roboter", "E7": "BYTE gibt falschen Rat, sobald man vom Weg abkommt", "E8": "Warum BYTE wartet, sieht man nicht",
  "E9": "Beim Programmieren in der Übung ist die Aufgabe weg", "E10": "Zu viel Neues auf einmal, wichtige Wörter bleiben unerklärt", "E11": "Kleine Stolperer in Texten und Bild",
  "S1": "Tragen von Hand ist am Anfang so schnell wie Programmieren", "S2": "Leere Roboter kommen nie wieder in Gang", "S3": "Nach dem ersten Drittel braucht kein Ziel einen neuen Baustein", "S4": "Viele Sorten, winzige Mengen: Automatisieren lohnt sich nicht",
  "S5": "Programme kopieren geht erst ab dem achten Ziel", "S6": "„Selbst gebaut“ geht fast ganz von Hand", "S7": "Das Meisterstück zur Energie geht ohne Strom", "S8": "Zwei Herausforderungen haben unerreichbare Bestwerte",
  "S9": "Vier Ziele laufen sehr lang, mehr Roboter helfen kaum", "S10": "Neues kommt in Stößen, danach lange nichts", "S11": "Generator und Ladeplatz sind nie nötig", "S12": "Nach dem letzten Ziel gibt es nichts zu tun", "S13": "Geschenkte Wertung und ungenutzte Freischaltungen",
  "G1": "Wartende Roboter stehen fast deckungsgleich übereinander", "G2": "In Herausforderungen ist das Ziel abgeschnitten", "G3": "Blasen verdecken Ware und Gesichter", "G4": "Texte brechen mitten im Satz ab",
  "G5": "Die Karte des CD-Laufwerks ist unscharf", "G6": "Ab neun Robotern zeigt nur noch ein Farbstrich den Zustand", "G7": "Herausforderungen lassen den halben Schirm leer", "G8": "Zierstriche laufen durch die Schrift",
  "G9": "Kleine graue Texte liegen auf dem Lichtstrahl", "G10": "Beim Abbauen sieht man kurz ein Stück zu viel", "G11": "Vier Roboter gleiten ohne Beinbewegung", "G12": "Kleinkram: Pause, Bildpunktgrößen, Zeichen, Zoom-Tasten",
  "T1": "Ein fertiges Ziel wirft den Entwurf im Editor weg", "T2": "Hinter einer Schleife kann man nicht weiterschreiben", "T3": "Fast alle Editor-Tasten sind zu klein", "T4": "Zurück und Abbrechen verwerfen Änderungen ohne Frage",
  "T5": "„Beispiel“ ersetzt ein laufendes Programm ohne Warnung", "T6": "Eine Auswahl lässt sich nicht schließen", "T7": "Ein Programm auf andere Roboter zu übertragen ist mühsam", "T8": "Bei manchen Bedingungen fehlt die Taste „Sonst“",
  "T9": "Erklärungen gibt es nur einmal", "T10": "Die Kamera springt zur falschen Zeit", "T11": "Texte sind zu klein oder laufen ineinander", "T12": "Gleiche Dinge heißen verschieden", "T13": "Drei Hilfetexte stimmen nicht", "T14": "Weitere Tasten sind schwach gesichert",
  "A1": "Das Store-Paket verspricht ein anderes Spiel", "A2": "Die Website beschreibt das alte Spiel", "A3": "Das L von B.A.B.E.L. ist doppelt vergeben", "A4": "Das Icon zeigt Förderbänder, die es nicht mehr gibt",
  "A5": "Der Datenschutztext passt nicht mehr", "A6": "Das Pause-Zeichen tut etwas anderes als in Amps & Arcs", "A7": "Die Titelfarbe ist nicht die Farbe des Spiels", "A8": "Geheime Roboter laufen offen herum",
  "A9": "Die README beginnt mit dem alten Spiel", "A10": "Der Vorspann passt nicht zum Lageplan der Welt", "A11": "Ältere Fassung des Gehäuse-Hintergrunds", "A12": "Einstellungen in anderer Reihenfolge und mit anderen Worten",
  "A13": "Kleine Widersprüche zur Welt", "A14": "Dieselbe Versionsnummer wie das alte Spiel",
  "K1": "Keine Sicherung des Spielstands", "K2": "Das Android-Paket verlangt unnötige Rechte", "K3": "Store und Datenschutz beschreiben ein anderes Spiel", "K4": "In Ruhe wird mit voller Bildrate gezeichnet",
  "K5": "Entwürfe in Herausforderungen gehen verloren", "K6": "Der offene Editor wird im Hintergrund nicht gespeichert", "K7": "Version und Code stammen vom alten Spiel", "K8": "Das alte Spiel steckt noch ganz im Paket",
  "K9": "Das automatische Speichern hält das Bild kurz an", "K10": "Der Bildschirm steckt in einer einzigen großen Datei", "K11": "Den Tests fehlen Handy-Fälle und kaputte Daten", "K12": "„Neu anfangen“ löscht nicht alles"},
 "schwere": {"B2": "kritisch"},
 "doppelt": {"E2": "B1", "E4": "T2", "T1": "B5", "K6": "B5", "B10": "T4", "S2": "B4", "K1": "B7", "K5": "B12", "S5": "T7", "K3": "A1", "A14": "K7"},
 "geprueft": ["B1", "B2", "B4", "B5", "B7", "E1", "T2"],
 "nachtrag": {
  "B1": "**Nachgestellt:** BYTE mit 4 Staub, danach ein Tipp auf jedes der 41 Dinge auf der Karte. Er behielt den Staub jedes Mal.",
  "B2": "**Nachgestellt:** Ein Roboter mit einem einfachen Programm, an 20 Stellen gespeichert und geladen. 12-mal stand er danach mit einem Fehler still, ohne Neustart nie. Weil das praktisch jeden Spieler trifft, steht es hier als kritisch, der Prüfer hatte „hoch“ vergeben.",
  "B4": "**Nachgestellt:** Mit leerem Akku und einem neuen Lade-Programm bewegte sich der Roboter in 2000 Takten kein Feld.",
  "B5": "**Nachgestellt:** Entwurf im Editor, Ziel erfüllt, danach ist der Editor zu und das Programm des Roboters leer.",
  "B7": "**Nachgeprüft:** Eine halbe Datei gilt beim Laden als „kein Spielstand“. Dass sie danach überschrieben wird, folgt aus dem Code.",
  "E1": "**Nachgestellt:** Zweites Ziel, 3 Blech und 4 Draht in der Montage: Es gibt weder „Bit bauen“ noch „Rezept“. Ruft man den Bau direkt im Code auf, klappt er. Die Tests taten genau das und merkten deshalb nichts.",
  "T2": "**Nachgeprüft** am Code: Ist die Schleife oder eine Zeile darin gewählt, landet jede neue Zeile in der Schleife. Einen Weg zum Abwählen gibt es nicht. Zwei Prüfer haben es unabhängig nachgestellt."},
 "erledigt": {
  "E1": "Die Montage steht auf „Bit“, sobald der Bauplan frei ist. Damit ist „Bit bauen“ da, auch in alten Spielständen. Ein neuer Test spielt bis zum ersten Roboter und drückt dabei den echten Knopf.",
  "B1": "BYTE hat die Taste „Ablegen“. Rohstoffe legt es zurück, alles andere liegt als Haufen daneben und lässt sich wieder aufheben. Der Haufen versperrt nie einen Weg.",
  "B2": "Programmstelle, laufende Arbeit und besetzte Plätze werden mitgespeichert. Im Test lief eine geladene Fabrik an 120 Speicherpunkten genauso weiter wie ohne Neustart. In alten Spielständen machen einfache Programme mit vollen Händen beim Ablegen weiter.",
  "E7": "BYTE sagt jetzt, wenn niemand seine Ware braucht, und nennt den Ausweg."},
 "zuerst_text": "In dieser Reihenfolge. Die ersten drei Punkte entscheiden, ob man das Spiel überhaupt spielen kann. Erst danach lohnt sich ein Spieltest.",
 "zuerst": [
  (["E1"], "Knopf „Bit bauen“ zeigen", "Die Montage gleich auf „Bit“ stellen, sobald der Bauplan frei ist. Dazu ein Test, der den Knopf wirklich antippt."),
  (["B1", "E5", "E7"], "Hände leeren können", "Ein Knopf „Ablegen“ für BYTE und für Roboter. Die Ware liegt danach als Haufen daneben, und BYTE sagt, was er gerade trägt."),
  (["B2", "B7"], "Spielstand richtig speichern", "Programmstelle und laufende Arbeit mitspeichern, eine Sicherung behalten und unlesbare Dateien nie überschreiben."),
  (["B4", "B3", "B6"], "Sackgassen schließen", "BYTE trägt leere Roboter zum Ladeplatz, SCHRITT endet richtig, niemand wird eingeklemmt."),
  (["B5", "T4", "B12", "T5"], "Keine Arbeit mehr verlieren", "Der Besuch wartet, bis der Editor zu ist. Entwürfe bleiben gespeichert, vor dem Verwerfen und Ersetzen wird gefragt."),
  (["T2", "T3", "T7", "T8"], "Den Editor fingertauglich machen", "Weiterschreiben nach Schleifen, Zeilen verschieben und kopieren, größere Tasten, Programme früher auf andere Roboter übertragen."),
  (["E3", "E6", "S1"], "Bis zum ersten eigenen Programm führen", "Der erste Roboter wird ein eigener Schritt mit Pfeil. Übungen werten jede richtige Lösung. Das zweite Ziel wird so groß, dass der Roboter schneller ist als die Hand."),
  (["G1", "G3", "G2", "G4", "G5"], "Die Karte lesbar machen", "Wartende als Schlange, Blasen neben die Ware, das Ziel ganz zeigen, keine halben Sätze, scharfe Karte im CD-Laufwerk."),
  (["S3", "S4", "S12"], "Die zweite Hälfte lohnender machen", "Je Lehrer ein Ziel, das seinen Baustein wirklich braucht. Weniger Sorten, größere Mengen, mehr Dauerziele und etwas zu tun nach dem Ende."),
  (["K2", "K4", "K7", "A1", "A2", "A4", "A5"], "Vor dem Store", "Unnötige Rechte entfernen, Bildrate begrenzen, neue Version, neues Icon, neue Store-Texte, Website und Datenschutz.")],
 "gut": """- **Aus einem Guss.** Roboter, Maschinen, Waren und Boden haben dasselbe Pixelraster, jedes Laufwerk hat seine eigene Farbe.
- **Flüssige Animation.** Vier Messläufe mit je 3600 Bildern ohne einen einzigen Sprung im Laufweg, auch bei vierfachem Tempo.
- **Klar aus der Familie.** Startseite, Tasten, Schrift, Kopfzeile und Roboter passen zu Bits & Bolts und Amps & Arcs.
- **Schneller erster Erfolg.** Mit fünf Tippern und rund 18 Sekunden ist das erste Ziel geschafft.
- **Alles lösbar.** Die Testläufe schaffen alle 32 Ziele, 11 Herausforderungen und 8 Übungen.
- **Stabil und schnell.** Rund 16.000 Zufallstipps ohne Absturz, 50 000 Takte ohne wachsenden Speicher.
- **Ruhig.** Keine Uhr, kein Verlieren, Rohstoffe gehen nie aus.
- **Ohne Ton spielbar.** Fehler, Warten und leerer Akku haben eigene Zeichen.""",
 "entscheiden": """- **Das L in B.A.B.E.L.** (A3): Auf der Website gehört es Lines & Loads, im Vorspann der anderen Spiele der BABEL Werkstatt. Empfehlung: L für Lines & Loads, die Werkstatt ist das Zuhause in der Mitte ohne eigenen Buchstaben.
- **Tragen von Hand** (S1): Soll BYTE schwächer werden oder das zweite Ziel größer? Empfehlung: das Ziel größer machen, dann bleibt BYTE angenehm schnell.
- **Zweite Hälfte** (S3, S4): Ziele umbauen, damit neue Bausteine gebraucht werden? Empfehlung: ja, aber erst nach den Fehlern und einem Spieltest.
- **Strom** (S11): Nebensache oder echte Aufgabe? Empfehlung: Nebensache lassen und nur ein Ziel ausdrücklich zur Strom-Prüfung machen.
- **Geheime Roboter** (A8): DUO, LILY, REX und LUNA laufen hier offen mit. Empfehlung: austauschen und DUO als Belohnung für das Ende aufheben.
- **Namen der Roboter** (A13): „Bit 1“ oder „HEXA“? Empfehlung: Name und Nummer zusammen.""",
 "belege": {"G1": [("02_stapel_und_blasen.webp", "Mehrere Roboter auf einem Feld, die Blasen verdecken Ware und Gesichter.")], "G2": [("01_herausforderung_abgeschnitten.webp", "Unten links ist das blaue Ziel halb abgeschnitten.")],
  "G4": [("03_texte_abgeschnitten.webp", "LOOP und ASKI enden mitten im Satz, in den Kacheln fehlt das Wortende.")], "G5": [("04_cd_karte_unscharf.webp", "Links das unscharfe CD-Laufwerk, rechts die scharfe Frontblende.")],
  "G8": [("05_zierstreifen_und_licht.webp", "Zierstriche laufen durch die Tasten, graue Schrift liegt auf dem Licht.")], "G10": [("06_laufen_und_warenflug.webp", "Bildfolge: Laufen und Abbauen.")],
  "A1": [("v4_store_gegen_spiel.webp", "Links Store-Bilder und README mit dem alten Spiel, rechts das Spiel heute.")], "A4": [("v1_start_und_icons.webp", "Startseiten und Icons im Vergleich.")],
  "A6": [("v2_spielbildschirm.webp", "Spielbildschirme der drei Spiele.")], "A10": [("v5_vorspann_orte.webp", "Vorspann und die Seite „Laufwerke“.")], "A11": [("v3_seiten.webp", "Unterseiten neben denen von Bits & Bolts.")]},
 "galerie": [("a1_start.webp", "Startseite"), ("b1_anfang.webp", "Das erste Ziel"), ("c1_bits.webp", "Mehrere Roboter bei der Arbeit"), ("c5_editor.webp", "Programm-Editor"), ("c6_besuch.webp", "Ein Lehrer kommt zu Besuch"),
  ("d2_werkstatt.webp", "CD-Laufwerk"), ("d3_werkstatt.webp", "Diskettenlaufwerk"), ("d4_werkstatt.webp", "Frontblende mit 24 Robotern"), ("a2_anleitung.webp", "Anleitung"), ("a2_abschnitte.webp", "Laufwerke"), ("a2_roboter.webp", "Roboter"),
  ("c7_liste.webp", "Herausforderungen"), ("a3_einstellungen.webp", "Einstellungen"), ("a4_pause.webp", "Pause")],
 "pruefung": """Sieben Prüfer haben unabhängig voneinander gearbeitet, jeder mit eigenem Blickwinkel: Fehlersuche, Einstieg, Spieldesign, Grafik, Bedienung, Stil nach außen und Technik. Es waren KI-Agenten, keine Menschen. Sie haben Code, Texte und aktuelle Bilder gelesen und das Spiel mit eigenen Skripten laufen lassen. Geändert wurde nichts.

Die mit ✔ markierten Funde wurden beim Zusammenstellen noch einmal geprüft: am Code oder durch einen eigenen Lauf. Alle anderen stehen hier so, wie der Prüfer sie belegt hat.

**Wichtig:** Niemand hat das Spiel auf einem echten Handy geprüft, und kein Mensch hat es für diese Seite gespielt. Angaben zum Handy sind Schätzungen. Alle Minuten sind reine Laufzeit, keine Spielzeit."""},
}
