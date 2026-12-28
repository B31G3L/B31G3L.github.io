# Bits & Bolts: Fehlersuche (Wege, Module, Übertakten, Spielstand)
## Kurzurteil
Der neue Teil vom 27.12. ist technisch stabil: In 24 automatisch gespielten Runs mit 431 Neustarts mittendrin gab es keinen Absturz, keinen verlorenen Stand und kein unlösbares Rätsel. Alle 16 Module tun im Kern, was ihr Text sagt. Der wichtigste Fehler ist älter und steckt auch in 1.5.0: Ein gelöstes Rätsel lässt sich doppelt zählen, auch für die Endlos-Rangliste. Dazu kommen Wartezeiten beim Rätselbau und Punkte, die durch die Wartung sinken.
Note: 7/10 (solide und gut abgesichert, aber die Rangliste ist austricksbar)

## Gut
- **Speichern hält** – 431 Neustarts an zufälligen Stellen (im Rätsel, vor der Gabelung, in der Belohnungs- und Modulwahl, zwischen Sektoren). Raster, Fristen, Notizenzahl und Modulangebot waren danach gleich, Modulplätze und Akku nie über der Grenze. (Akku im Test auf 60 gesetzt, damit die Runs lang genug sind.)
- **Alte Spielstände und Endlos unverändert** – 37 Runs mit Regelstand 1 und 2 (Stand 2 auf allen Stufen) und 60 Endlos-Rätsel (Etage 1 bis 190) mit dem Code von 1.5.0 (9af5f20) verglichen: alle gleich. Je ein Run mit Stand 1 und 2 lief mit Neustarts bis zum Sieg durch.
- **Rätsel sind sauber** – 437 neue Rätsel gebaut: alle nur mit den Tipps lösbar, kein falscher Tipp, keine Lösung verletzt eine Regel. 410 unabhängig durchgezählt: genau eine Lösung (4 Zählungen zu lang, 23 mit falscher Vorgabe nicht gezählt).
- **Karte stimmt** – 1500 Karten: keine Sackgasse, jede Station erreichbar, Werkbank immer 6×6 ohne Ereignis, Störung immer mit Ereignis, Übertakten 3 und 6 wirken wie beschrieben.
- **Module mit Zähler** – Nachlader (jedes 2. Rätsel), Prüfspitze (jeder 3. Tipp), Prüfgerät (2 freie Verdachte), Taschenlampe (6 statt 4 Ziffern), Kühler, Notstrom und Doppeltipp einzeln gemessen: richtig.

## Funde
### F1 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Ein gelöstes Rätsel kann durch eine bestimmte schnelle Tippfolge zweimal gezählt werden. (Die genaue Folge steht nur in den internen Notizen, solange die Store-Version betroffen ist.)  **Beleg:** `scenes/main.gd` `_run_solved` prüft nicht, ob die Station schon fertig ist. Nachgestellt am Zwischenrechner 10 von 10, an der Werkbank und im Endlos-Modus je 3 von 3. Speicherbank und Hauptrechner blieben richtig. Der Code ist in 1.5.0 gleich.  **Folge für Spieler:** Endlos-Rangliste, Punkte, Freischaltungen, Erfolge und die Werkstatt-Lieferung können falsch hoch sein. Aus Versehen passiert es selten.  **Vorschlag:** In `_run_solved` abbrechen, wenn die Station schon als geschafft gilt (beim Hauptrechner: wenn der Sektor schon weiter ist), und „Zurück“ sperren, solange das Rätsel fertig ist. Dazu ein Test.  **Aufwand:** S

### F2 | Schwere: mittel | Art: Technik | Status: nachgestellt (PC), Verdacht (Handy)
**Was:** Beim Betreten steht das Spiel still, wenn das Rätsel noch nicht fertig gebaut ist. Es wartet im Hauptthread. An einer Gabelung baut nur ein Hintergrund-Thread beide Seiten nacheinander. Außerdem ist ein Rätsel nach dem Herausnehmen aus dem Vorrat weg: Verlassen und Wiederkommen baut dasselbe Rätsel neu.  **Beleg:** `core/puzzle_cache.gd` `wait_for()` (`wait_to_finish`) und `take()` (löscht). Gemessen auf Stufe 5+10, Betreten 1 s nach der Gabelung: 0,5 bis 4,6 s, Wiederbetreten 0,8 bis 5,2 s. 8×8 bauen: mittlerer Wert rund 1 s, längster 6,8 s. Der PC war durch andere Prüfungen belastet.  **Folge für Spieler:** Die Anzeige „lädt“ friert ein. Auf einem Handy dauert es vermutlich länger, dann droht die Android-Meldung „App reagiert nicht“.  **Vorschlag:** Mit `await` je Bild auf den Thread warten statt zu blockieren, auch den Neubau in den Thread legen und das laufende Rätsel im Vorrat behalten. Danach auf dem Pixel messen.  **Aufwand:** M

### F3 | Schwere: mittel | Art: Balance | Status: nachgestellt
**Was:** Die Wartung kostet Punkte. Sie hat kein Rätsel, die Wertung zählt aber gelöste Rätsel. Auch der Fortschritt im Verlauf rechnet mit der vollen Rätselzahl.  **Beleg:** `core/run_logic.gd` `score_parts()` und `total_puzzles()`. Sieg auf Stufe 5 mit 0/1/2 Wartungen: 9630 / 9095 / 8560 Punkte. Verlust im letzten Sektor: 92 / 85 / 77 % Fortschritt. Jede Karte hat 1 oder 2 Wartungen.  **Folge für Spieler:** Wer Hilfe nimmt, verliert bis zu 11 % Punkte, und nirgends steht warum. Mit alten Bestmarken ist das nicht direkt vergleichbar.  **Vorschlag:** Entscheiden: Wartung als Station mitzählen oder den Abzug auf der Karte nennen. Den Fortschritt nach Etagen rechnen.  **Aufwand:** S

### F4 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Ein bezahlter Tipp geht verloren, wenn man danach ein Modul in der Leiste antippt, um den Text zu lesen. Die nächste Tipp-Taste kostet für denselben Schritt wieder einen Tipp. Dasselbe gilt nach Verlassen und Wiederkommen.  **Beleg:** `ui/play_screen.gd` `module_info()` überschreibt `_tip`, `snapshot()` speichert ihn nicht. Test: Tipps 3 → 2 (Tipp offen), Modul angetippt, Tipp-Taste: 1.  **Folge für Spieler:** Ein Tipp ohne Gegenwert, bei 3 Start-Tipps spürbar.  **Vorschlag:** Offenen Tipp merken und nach „OK“ wieder zeigen, im Spielstand den bezahlten Schritt ablegen.  **Aufwand:** S

### F5 | Schwere: klein | Art: Bug | Status: nachgestellt
**Was:** Der Sortierer kann Ladung kosten. Seine drei Ziffern zählen als drei Züge, dadurch läuft ein Auftrag (DAEMON) ab.  **Beleg:** `ui/play_screen.gd` `_fill_cells()` → `_place()` → `_count_move()`. Bei höchstens 2 Ziffern Restfrist: 4 von 8 Versuchen mit −1 Ladung. Laut Code zählen auch Stromausfall und Ansteckung mit (nicht einzeln getestet).  **Folge für Spieler:** Eine Hilfe bestraft, bei 1 Ladung kann der Run enden.  **Vorschlag:** Von Modulen gesetzte Ziffern nicht als Züge zählen.  **Aufwand:** S

### F6 | Schwere: klein | Art: Bug | Status: nachgestellt
**Was:** Die Spürnase kann auf eine Zelle im Störsignal zeigen, in die man gerade nichts eintragen kann.  **Beleg:** `_sure_cell()` beachtet `_static` nicht. 2 von 14 FUZZ-Rätseln direkt beim Start. Die Lupe nutzt dieselbe Funktion, LUNA dieselbe Rechnung (dort nur gelesen).  **Folge für Spieler:** Das Modul ist verbraucht, der Hinweis nützt nichts.  **Vorschlag:** Solche Zellen überspringen und verdeckte Vorgaben nicht mitrechnen.  **Aufwand:** S

### F7 | Schwere: klein | Art: Bug | Status: belegt
**Was:** Übertakten 4 verspricht „1 Ereignis mehr in jedem Sektor“, manchmal kommt keins dazu.  **Beleg:** 3200 Sektoren verglichen: in 155 (5 %) gleich viele Ereignisse. Vermutliche Ursache: Das Zusatz-Ereignis Nebel wird neben „Einzigartig“ wieder gestrichen (`_plan()`).  **Folge für Spieler:** Kaum zu merken.  **Vorschlag:** Nebel in einzigartigen Sektoren gar nicht erst auswählen.  **Aufwand:** S

### F8 | Schwere: klein | Art: Technik | Status: nachgestellt
**Was:** Ein beschädigter Run macht das Weiterspielen unmöglich, statt sauber zu enden.  **Beleg:** Von Hand verändert: unbekannte Station in `panel` oder `at`, fehlende `map`, `run: null` oder unbekannte Art der Wahl → Skriptfehler, kein Rätsel und keine Karte. Fehlt `settings.lang`, bricht `load_game()` ab (`autoload/game.gd:114`). Fehlende oder kaputte `board`-Felder, fehlendes `rv` und eine Wahl ohne Art werden dagegen gut aufgefangen.  **Folge für Spieler:** Im normalen Spiel nicht aufgetreten. Nach einem künftigen Umbau der Karte könnte ein Run hängen.  **Vorschlag:** Beim Laden kurz prüfen, einen unlesbaren Run beenden und das sagen.  **Aufwand:** S

### F9 | Schwere: klein | Art: Text | Status: belegt
**Was:** Mit dem Kühler sagt das Ereignis weiter „Ein Kurzschluss kostet 2 Ladungen statt 1“, abgezogen wird 1.  **Beleg:** `i18n/de.json:335`, gemessen 5 → 4.  **Folge für Spieler:** Wirkt, als täte das Modul nichts.  **Vorschlag:** Eigene Kurzzeile mit Kühler.  **Aufwand:** S

### F10 | Schwere: klein | Art: Balance | Status: nachgestellt
**Was:** Der Kondensator lässt beim Tausch seine Ladung zurück: 2/5 → einbauen 3/6 → ausbauen 3/5.  **Beleg:** `core/modules.gd` `take()`/`drop()`.  **Folge für Spieler:** Kleiner Vorteil von 1 Ladung je Tausch.  **Vorschlag:** So lassen oder beim Ausbau 1 Ladung abziehen.  **Aufwand:** S

## So habe ich geprüft
- Eigene Skripte in `rev/arbeit/bnb_bugs/`, ohne Fenster, mit eigenem Speicherordner: Kartenprüfung, Rätselbau mit unabhängigem Lösungszähler, Bedienung der echten Hauptszene mit zufälligen Fehlern, Tipps, Modulen, Verlassen und Neustart.
- Vergleich mit dem Code von 1.5.0 aus einer Kopie, beschädigte Spielstände von Hand.
- Gelesen: Module, Karte, Vorrat, Spielstand, Wertung, Erfolge, Statistik, Teilen. Im Vorrat und Löser kein geteilter veränderlicher Zustand gefunden, der einen Wettlauf auslöst.
- Nicht geprüft: echtes Handy (Wartezeiten, Fingertippen, App-Ende durch Android), Google-Rangliste und Google-Erfolge, jede Kombination von Modul und Roboter, alle Übertakten-Schritte in ganzen Runs (nur zufällig verteilt), englische Texte.
