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

**Stand 28.12.2026:** Alle kritischen und hohen Funde sind behoben, bis auf die Website (A3). Durchgestrichen heißt: im Spiel geändert und getestet. Im Store ist es erst mit dem nächsten Update. Die Noten stammen von vor den Änderungen.""",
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
  "T2": "Symbole und Text der Karte kommen aus einer gemeinsamen Liste mit allen Regeln. Ein Test vergleicht sie mit den gebauten Rätseln."},
 "danach": {"G1": [("n_uebertakten.webp", "Nachher: Übertakten steht fest über dem Startknopf.")], "T1": [("n_loeschen.webp", "Nachher: eigenes Fenster.")], "T2": [("n_karte.webp", "Nachher: Karte mit allen Regeln und dem Lohn für das Rätsel.")]},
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
  (["A3", "K7"], "Website nachziehen", "Neues Icon, neue Bilder, 42 Roboter und ein vollständiger Datenschutztext.")],
 "gut": """- **Die Rätsel sind sauber.** 437 neue Rätsel gebaut: alle nur mit den Tipps lösbar, kein falscher Tipp.
- **Der Spielstand hält.** 431 Neustarts mitten im Spiel, kein verlorener Stand. Runs aus 1.5.0 laufen unverändert weiter.
- **Tipps erklären das Warum.** Die Einführung führt Schritt für Schritt, und das Spiel geht ganz ohne Ton.
- **Eigener Look.** Dunkles Gehäuse, eine Schrift, klare Roboter. 0 und 1 erkennt man auch ohne Farbe.
- **Viel Abwechslung.** 98 verschiedene Wegfolgen in 400 Karten, 42 Roboter, ein guter Sammelbogen.
- **Übersetzung vollständig.** 1561 Texte auf Deutsch und Englisch, keiner fehlt.""",
 "entscheiden": """- **Wartung und Punkte** (B3): als Station mitzählen oder den Abzug auf der Karte nennen? Empfehlung: mitzählen.
- ~~**Kurzschluss teurer** (S3)~~: erledigt, ab Stufe 2 kostet der zweite im selben Rätsel 1 mehr.
- **Übertakten neu ordnen** (S5): spürbare Schritte nach vorn? Empfehlung: ja, solange es noch nicht im Store ist.
- **Welche Spiele gehören zur Familie** (A4)? Website, Store und Vorspann nennen verschiedene.""",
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
}
