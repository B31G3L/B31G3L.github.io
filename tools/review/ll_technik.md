# Lines & Loads: Technik und Veröffentlichung
## Kurzurteil
Die Logik ist schnell, stabil und gut getestet. Auch nach 50 000 Takten mit 24 Bits wachsen Speicher und Spielstand nicht weiter. Schwach sind der Schutz vor einem unlesbaren Spielstand, das ständige Neuzeichnen in Ruhe und die Reste der alten Fassung. Für die Veröffentlichung passen Berechtigungen, Store-Texte und Versionsnummer noch nicht.
Note: 6/10 (Kern stark, Absicherung des Spielstands und Android-Paket noch nicht fertig)

## Gut
- **Schnelle Simulation** – Ein Takt braucht am PC im Median 0,16 ms (5 Bits), 0,24 ms (12) und 0,37 ms (24), im schlechtesten Fall 1,4 ms. Bei Tempo 4 laufen 8 Takte je Sekunde, das fällt kaum ins Gewicht.
- **Kein Wachstum** – 50 000 Takte mit 24 Bits: Speicher nach 10 000 Takten 70,95 MB und danach gleich, Zahl der Objekte unverändert 1750, Spielstand rund 448 KB. Verlauf, Spuren und Signale sind begrenzt.
- **Tests** – Alle zehn Werk-Testläufe sind grün, zusammen 2221 Einzelprüfungen plus vier Durchläufe. Auch die alten Tests laufen (1396).
- **Speichern über Nebendatei** – Der Stand wird erst in eine zweite Datei geschrieben und dann umbenannt (`core/werk/kampagne.gd:827`). Ein Abbruch mitten im Schreiben trifft so nicht den alten Stand. Gespeichert wird alle 20 Sekunden, nach Zielen, beim Wechsel in den Hintergrund und beim Beenden.
- **Boden wird gemerkt** – Der Boden der Karte wird nur neu gemalt, wenn sich der Ausschnitt ändert (`ui/werk/werk_bildschirm.gd:2059`).
- **Android-Grundlagen** – Im vorhandenen Paket 0.1.1: Ziel-SDK 36, mindestens Android 7, 64 Bit, beide Bibliotheken mit 16-KB-Ausrichtung, keine Internetberechtigung. Zurück-Taste, Hochformat und Kamera-Aussparung sind im Code behandelt, das Icon hat alle Ebenen.

## Funde
### F1 | Schwere: hoch | Art: Technik | Status: nachgestellt
**Was:** Ein Spielstand, den das Spiel nicht lesen kann, wird ohne Hinweis durch ein neues Spiel ersetzt.
**Beleg:** `core/werk/kampagne.gd:837` gibt dann nichts zurück, `ui/werk/werk_bildschirm.gd:195` beginnt neu. Nachgestellt mit abgeschnittener Datei: Start bei Ziel 0, keine Meldung, nach 21 Sekunden war die Datei überschrieben (126 KB → 38 KB). Auch eine höhere Versionsnummer oder ein fehlender Eintrag gelten als „kein Stand“. Eine Sicherung gibt es nicht. Dazu am Code belegt: Beim Schreiben wird nicht geprüft, ob alles ankam (z. B. Speicher voll), umbenannt wird trotzdem.
**Folge für Spieler:** Das passiert selten, kostet dann aber die ganze Kampagne. Retten lässt sich nichts mehr.
**Vorschlag:** Den letzten guten Stand als Sicherung behalten und bei einem Lesefehler laden. Unlesbare Dateien beiseitelegen statt überschreiben und eine Meldung zeigen. Vor dem Umbenennen den Schreibfehler prüfen.
**Aufwand:** S

### F2 | Schwere: hoch | Art: Technik | Status: belegt
**Was:** Das Android-Paket verlangt drei Berechtigungen, die niemand braucht und die der Datenschutztext nicht nennt.
**Beleg:** Im Manifest des Pakets 0.1.1 stehen Speicher lesen, Speicher schreiben und Telefonstatus lesen. Das Bauprotokoll nennt den Grund: Dem Modul der BABEL-Verbindung (`addons/babel_link/bin/babel_link.aar`) fehlt die SDK-Angabe, deshalb ergänzt Android die alten Rechte. `store/privacy.md` nennt neben der BABEL-Verbindung nur „Vibration“.
**Folge für Spieler:** Die App wirkt neugieriger, als sie ist. Datenschutztext und Paket widersprechen sich.
**Vorschlag:** Das Modul durch die Fassung mit SDK-Angabe aus den anderen BABEL-Spielen ersetzen. Nach dem nächsten Bau das Manifest prüfen.
**Aufwand:** S

### F3 | Schwere: hoch | Art: Text | Status: belegt
**Was:** Store-Eintrag, Bilder und Datenschutzseite beschreiben ein anderes Spiel.
**Beleg:** `store/de/listing.md` verspricht Runs mit Uhr, Bänder, 8 Roboter mit Schub, 17 Erfolge und eine Werkstatt mit Lackierungen. Auch `store/store.json`, die Screenshots und die Beschreibung in `project.godot` sind auf diesem Stand. Die Datenschutzseite nennt Schichten, Runs und eine Sprachwahl.
**Folge für Spieler:** Wer danach installiert, bekommt ein ganz anderes Spiel.
**Vorschlag:** Texte, Screenshots, Feature-Grafik und die Liste der gespeicherten Daten für „Werk“ neu schreiben.
**Aufwand:** M

### F4 | Schwere: mittel | Art: Technik | Status: nachgestellt
**Was:** Das Spiel zeichnet immer alles mit voller Bildrate neu, auch in Pause, im Menü und auf der Startseite.
**Beleg:** `ui/werk/werk_bildschirm.gd:433` fordert in jedem Bild alle drei Ebenen an. Eine Bremse gibt es nicht (kein Bildlimit, Sparmodus aus). Skriptzeit je Bild am PC, Median: 2,0 ms (5 Bits), 2,5 ms (12), 3,7 ms (24), mit offenem Editor 2,6 / 2,9 / 4,9 ms. In Pause ist es genauso viel wie im Lauf. Das Pausenmenü kostet im Fenster sogar etwas mehr, weil die Karte darunter weiter gemalt wird.
**Folge für Spieler:** Das Handy wird unnötig warm und der Akku leert sich schneller. Geschätzt, nicht gemessen: Mit 24 Bits kann ein mittleres Handy unter 60 Bilder je Sekunde fallen, wenn es drei- bis fünfmal langsamer rechnet als dieser PC.
**Vorschlag:** Bildrate begrenzen: 60 im Spiel, 30 in Pause, Menü und auf den Seiten. Bit-Leiste, Infoblatt und Editor nur bei Änderung neu malen, die Karte unter dem Menü einfrieren.
**Aufwand:** M

### F5 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Ein unfertiges Programm in einer Herausforderung ist weg, sobald man sie verlässt.
**Beleg:** Programm im Editor übernommen, Herausforderung verlassen, wieder geöffnet: Alle Startfelder sind leer. Gemerkt wird erst nach einer Lösung (`ui/werk/werk_bildschirm.gd:3323`), beim Öffnen zählt nur dieser Stand (`:325`).
**Folge für Spieler:** Kurz in die Werkstatt schauen oder die App schließen kostet die ganze Knobelei.
**Vorschlag:** Beim Übernehmen im Editor und beim Verlassen den Entwurf je Aufgabe speichern, getrennt von der Bestmarke.
**Aufwand:** S

### F6 | Schwere: mittel | Art: Technik | Status: nachgestellt
**Was:** Was im offenen Editor steht, wird beim Wechsel in den Hintergrund nicht gespeichert.
**Beleg:** Editor mit einer Zeile mehr geöffnet, Hintergrund-Meldung ausgelöst, Stand neu geladen: 8 statt 9 Zeilen. `_sichern` speichert nur das laufende Programm (`ui/werk/werk_bildschirm.gd:379`).
**Folge für Spieler:** Beendet Android die App bei einem Anruf oder beim Wechsel zu einer anderen App, sind lange Änderungen verloren.
**Vorschlag:** Den Editor-Entwurf mit Bit-Name in den Stand schreiben und beim nächsten Start anbieten.
**Aufwand:** S

### F7 | Schwere: mittel | Art: Technik | Status: belegt
**Was:** Version und Code sind noch die eines alten Pakets mit der früheren Fassung.
**Beleg:** `export_presets.cfg` steht auf 0.1.1 mit Code 15. Ein Paket mit genau diesen Nummern wurde am 11.12.2026 gebaut und enthält das alte Spiel. Wurde es schon hochgeladen, lehnt Google Play ein zweites mit Code 15 ab.
**Folge für Spieler:** Zwei ganz verschiedene Fassungen wären bei Fehlermeldungen nicht zu unterscheiden.
**Vorschlag:** Vor dem nächsten Bau eine neue Version (etwa 0.2.0) und mindestens Code 16 in beiden Vorlagen und in `project.godot` setzen.
**Aufwand:** S

### F8 | Schwere: mittel | Art: Technik | Status: belegt
**Was:** Die alte Fassung ist noch ganz im Spiel und startet teilweise mit.
**Beleg:** Rund 9600 Zeilen Altcode stehen neben rund 8600 Zeilen Werk. Die Vorlagen exportieren alle Ressourcen, im Paket 0.1.1 liegen `scenes/main.gd`, `ui/grid_view.gd` und `ui/play_screen.gd`. `autoload/game.gd` lädt beim Start Run, Fabrik, Platine und Lackierungen. `autoload/sfx.gd` berechnet 21 Töne, die Werk nirgends abspielt: am PC 67 bis 79 ms bei jedem Start. Auch `run.wav` (1,3 MB im Paket) wird nicht gespielt.
**Folge für Spieler:** Etwas längerer Start und etwas größere App. Das meiste der rund 30 MB ist aber Godot selbst, das Aufräumen spart nur etwa 2 MB.
**Vorschlag:** Altcode in einen Archiv-Zweig oder -Ordner verschieben und vom Export ausschließen. Aus `Game` nur BABEL-Verbindung und Musikschalter behalten, Töne erst bei Bedarf berechnen.
**Aufwand:** M

### F9 | Schwere: mittel | Art: Technik | Status: nachgestellt
**Was:** Das automatische Speichern hält das Bild kurz an und schreibt viel mehr als nötig.
**Beleg:** Am PC im Median 20 ms (5 Bits), 24 ms (12) und 32 ms (24), höchstens 38 ms, alle 20 Sekunden im Hauptablauf (`ui/werk/werk_bildschirm.gd:400`). Die Datei ist 236 bis 448 KB groß, die Hälfte davon sind ruhende Abschnitte. Gepackt wären es in einer Probe nur 11 KB.
**Folge für Spieler:** Auf dem Handy ist alle 20 Sekunden ein kleiner Ruckler wahrscheinlich (geschätzt 0,1 Sekunden oder mehr, nicht gemessen).
**Vorschlag:** Seltener und nur nach Änderungen speichern, gepackt schreiben und das Schreiben in einen Nebenfaden legen. Ruhende Abschnitte nicht jedes Mal neu packen.
**Aufwand:** M

### F10 | Schwere: mittel | Art: Technik | Status: belegt
**Was:** Der Bildschirm steckt in einer einzigen großen Datei.
**Beleg:** `ui/werk/werk_bildschirm.gd` hat 3424 Zeilen: Eingabe, Kamera, Editor, Seiten, Herausforderungen, Speichern und Einstellungen. Allein die Funktion `aktion` ab Zeile 580 ist rund 320 Zeilen lang und verteilt über 70 Befehle, die als Text übergeben werden. Ein Tippfehler fällt dort erst beim Antippen auf.
**Folge für Spieler:** Keine direkte. Neue Teile wie „Leere Buchten“ bringen aber leichter Fehler in alte Seiten.
**Vorschlag:** Schrittweise teilen: zuerst Editor, dann Seiten und Einstellungen, dann Herausforderungen, jeweils mit eigener Zeichen- und Befehlsfunktion wie schon bei der Karte.
**Aufwand:** L

### F11 | Schwere: klein | Art: Technik | Status: belegt
**Was:** Den Tests fehlen die Fälle rund um das Handy und um kaputte Daten.
**Beleg:** Nicht abgedeckt sind unlesbare Stände, Hintergrund und Beenden, das automatische Speichern, der Entwurf in Herausforderungen und die Aussparung. Die Werk-Tests fangen Skriptfehler nicht auf, der alte Lauf `tests/run_tests.gd` schon. `tests/run_tests_board.gd` und `tests/run_tests_runs.gd` sind nicht kaputt: Es sind Helfer, die `run_tests.gd` lädt, daher der Fehler beim Direktaufruf.
**Folge für Spieler:** F1, F5 und F6 konnten so unbemerkt bleiben.
**Vorschlag:** Diese Fälle ergänzen, den Fehlerfänger aus `run_tests.gd` übernehmen und alle Tests mit einem Aufruf starten.
**Aufwand:** S

### F12 | Schwere: klein | Art: Bug | Status: nachgestellt
**Was:** Kleinkram: „Neu anfangen“ löscht nicht alles, und das Intro spart oben einen Streifen aus.
**Beleg:** Der Knopf fragt „Wirklich alles löschen?“, die Meisterpunkte der Herausforderungen bleiben aber stehen (nachgestellt: 3 vorher, 3 nachher). Verdacht: Auf Handys mit Aussparung rückt `_rand_setzen` nur Gehäuse und Röhrenbild bis an den Rand (`ui/werk/werk_bildschirm.gd:266`), das Intro nicht.
**Folge für Spieler:** Ein echter Neuanfang ist nicht möglich. Beim Start kann oben ein andersfarbiger Rand zu sehen sein.
**Vorschlag:** Herausforderungen mitlöschen oder den Text ändern. Das Intro in die Randanpassung aufnehmen.
**Aufwand:** S

## So habe ich geprüft
Code, Export-Vorlagen, Store-Material und das vorhandene Paket 0.1.1 gelesen, nichts gebaut. Alle Testläufe ohne Fenster gestartet. Eigene Skripte mit getrenntem Spielstand: Speichern, kaputte Dateien, Hintergrund, 50 000 Takte sowie die Zeit je Takt (2000 Messungen) und je Bild (240 Bilder je Fall, Median) mit 5, 12 und 24 Bits. Die Bits hatten echte Programme, aber einen künstlich großen Akku, und die Kisten wurden laufend geleert. Dazu ein kurzer Lauf im Fenster für Bildrate und Zeichenaufrufe. Andere Prüfungen liefen gleichzeitig auf dem PC, die Zeiten schwanken deshalb.

Nicht geprüft: echtes Handy (Bildrate, Wärme, Akku, Startzeit, Aussparung, Zurück-Geste), Vollspeicher beim Schreiben, Installation über Google Play und das Paket nach einem neuen Bau.

Bis zur Veröffentlichung fehlt noch:

- Spielstand absichern (F1) und Entwürfe behalten (F5, F6).
- Modul der BABEL-Verbindung tauschen und die Rechte im neuen Paket prüfen (F2).
- Neue Version und neuer Code (F7).
- Store-Texte, Bilder und Datenschutzseite für das neue Spiel (F3). Der englische Eintrag braucht einen Hinweis, solange das Spiel nur deutsch ist.
- Bildrate begrenzen und auf einem echten Handy messen (F4, F9).
- Altcode vom Export ausschließen (F8).
- Den Zweig `werk-look` in den Hauptzweig übernehmen und auf den Server bringen; dort liegt er bisher nicht.
- Entscheiden, ob „Messwerte (Test)“ in den Einstellungen bleibt.
- Geschlossener Test mit genügend Testern, falls Google Play ihn für das Konto verlangt.
