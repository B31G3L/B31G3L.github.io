# WACHT: Fehlersuche
## Kurzurteil
Der Kern des Spiels ist stabil: Kein Absturz, keine endlose Welle, kein negativer Schrott in 591 Wellen über die echte Oberfläche und gut 300 reinen Logik-Wellen. Die Fehler sitzen am Rand: Erfolge gehen beim App-Neustart verloren, die Zurück-Taste schließt die App, Tipps am Wellenende treffen falsche Tasten. Dazu tun einige Chips, BIOS und Gebäude nicht das, was ihr Text sagt.
Note: 6/10 (Regelkern gut, aber F1 bis F4 müssen vor jeder Veröffentlichung weg)

## Gut
- **Stabil** – 108 Läufe mit Zufallstasten, Ziehen und Doppeltipps, alle 12 Roboter, alle Karten und Stufen, bis Welle 41: 0 Skriptfehler. Längste Welle 77 s.
- **Keine Gelddruckmaschine gefunden** – Schrott blieb immer ≥ 0; Kauf und Verkauf in einer Bauphase geben genau 100 % zurück.
- **Speichern in Bauphase und bei offener Wahl** – jeder geprüfte Stand war nach dem Laden inhaltlich gleich, auch mit float statt int.
- **Kaputte Datei** – leer, halb, `null`, alte Version: Das Spiel landet sauber auf der Startseite.
- **Gleicher Seed** – gleicher Laden, gleiche BIOS-Karten, gleiche Wellen (6 Wellen verglichen).
- **Testmeldungen geklärt** – alle 1637 Meldungen „Drawing is only allowed…“ kommen nur daher, dass `test_startseite` und `test_statistik_entdecken` die `_zeichne_*`-Funktionen direkt aufrufen. In rund 43 000 echten Bildern kam keine einzige.

## Funde
### F1 | Schwere: kritisch | Art: Bug | Status: nachgestellt
**Was:** Nach einem App-Neustart sind alle Erfolge wieder verschlossen. JSON macht aus `[2, 14]` `[2.0, 14.0]`, und `[2.0].has(2)` ist in Godot falsch.  **Beleg:** `wacht_bildschirm.gd:229–240`, `:431–437`, `_archiv_alle` (`haben.has(int(e.id))`). Kopie mit `is_debug_build()` = false: vor dem Neustart 2 Erfolge im Archiv und BIOS-Pool 20, danach 0 und 19. Nach der nächsten Welle werden dieselben Erfolge neu gemeldet, die Liste wächst: `[2.0, 2.0, 2, 14.0, …]`.  **Folge für Spieler:** Archiv leer, Banner immer wieder. In der Store-Version fehlen die Belohnungen (11 BIOS, 10 Chips) nach jedem Neustart. Im Test-Build ist der Pool-Teil verdeckt (alles frei).  **Vorschlag:** in `meta()` nach dem Lesen die Liste auf int umwandeln und Doppelte entfernen; Test mit echtem Datei-Umlauf.  **Aufwand:** S

### F2 | Schwere: hoch | Art: Bug | Status: nachgestellt (ohne Fenster, nicht am Handy)
**Was:** Die Android-Zurück-Taste beendet die App, statt Pause zu öffnen.  **Beleg:** `quit_on_go_back` steht nirgends auf false (gemessen: true). Signal `go_back_requested` ausgelöst: Programm endet. Bits & Bolts setzt es in `scenes/main.gd:69`.  **Folge für Spieler:** App zu; die laufende Welle beginnt von vorn.  **Vorschlag:** `get_tree().quit_on_go_back = false` in `_ready`.  **Aufwand:** S

### F3 | Schwere: hoch | Art: Bedienung | Status: nachgestellt
**Was:** Die 150-ms-Tippsperre am Wellenende (Konzept 4.13) fehlt, und die Tasten wechseln an derselben Stelle ihre Bedeutung.  **Beleg:** `tippen`/`_gui_input`. Tipp auf die Stelle der Fähigkeits-Taste gleich nach Welle 7: Chip-Wahl weg, dafür +5 Schrott. Tipp auf die Tempo-Stelle nach Welle 3: Welle 4 läuft sofort. Doppeltipp auf LOS (linker Teil): BYTEs Notstrom ist verbraucht.  **Folge für Spieler:** Chip, Bauphase oder Fähigkeit verloren, nicht umkehrbar.  **Vorschlag:** nach jedem Phasenwechsel 300–400 ms sperren, Drücken vor dem Wechsel verwerfen; Chip-Ablehnen mit zweitem Tipp.  **Aufwand:** S

### F4 | Schwere: hoch | Art: Bedienung | Status: belegt
**Was:** Die Kern-Anzeige oben und das Leuchten des Kerns ändern sich während der Welle nicht. Fällt der Kern auf 0, läuft die Welle weiter.  **Beleg:** `_zeichne_kopf` und `_zeichne_kern` lesen `lauf.kern`; der ändert sich erst in `welle_fertig`. Nur unten steht „−N“, und das verschwindet, wenn ein Gebäude gewählt ist. Gemessen: NULL, Welle 12, ohne Türme: Kern leer nach 19 s, Ende-Blatt nach 38 s.  **Folge für Spieler:** Gefahr kaum sichtbar, man schaut einer verlorenen Welle zu.  **Vorschlag:** `lauf.kern − welle.kern_schaden` zeigen; bei 0 Welle beenden (Chip Zweiter Kern beachten).  **Aufwand:** S

### F5 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Im geführten ersten Lauf kostet NEU in Welle 3 Schrott und bringt dieselben vier Karten.  **Beleg:** `wuerfeln()` gibt immer `FUEHRUNG_LADEN[3]`; der Knopf ist nur bis Welle 2 versteckt. 2× NEU: 50 → 45 Schrott, Laden gleich.  **Folge für Spieler:** Neulinge halten NEU für kaputt.  **Vorschlag:** festen Laden nur beim Start der Bauphase geben.  **Aufwand:** S

### F6 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Die Freischaltung der Wartung (20 Sperren flicken) geht wieder verloren.  **Beleg:** `_freischalt_zaehlen`: `repariert_alt` wird nur am regulären Laufende gesetzt. 20 geflickt, Menü, neuer Lauf, Welle 1: Zähler 0, Wartung wieder gesperrt.  **Folge für Spieler:** Fortschritt weg nach jedem Aufgeben oder Neustart eines Laufs.  **Vorschlag:** beim Flicken direkt hochzählen.  **Aufwand:** S

### F7 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Die Ziel-Taste wirkt in der laufenden Welle nicht.  **Beleg:** `aktion("ziel")` ändert nur `lauf.bauten`; der Turm in der Welle behält „erster“, die Taste zeigt „Stärkster“.  **Folge für Spieler:** Umstellen gegen Boss oder Heiler tut nichts.  **Vorschlag:** `welle.tuerme` mitändern.  **Aufwand:** S

### F8 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Chips und ein Gebäude wirken nicht wie beschrieben.  **Beleg:** Schaden in 20 Schuss:
- Spannungsspitze („jedes Turms“) und Nachhall („jeder Schuss“): bei Puls, Bogenspule, Stampfer 0 Wirkung (`_ein_schuss`, nur der letzte Zweig).
- Langer Atem und Kondensator: 0 Wirkung bei LOOP, SHIFT, HEXA, NULL (Konzept: +50 % Stärke).
- Zinseszins bei OKTA: 0 Wirkung (Konzept: 1 je 6).
- Schnelllader: nur BYTE und NULL haben etwas davon. So im Konzept, für 10 Roboter trotzdem leer.

**Folge für Spieler:** verschenkte Chip-Wahl oder 16 Schrott.  **Vorschlag:** Wirkung nachziehen, wirkungslose Karten nicht anbieten.  **Aufwand:** M

### F9 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** BIOS BAULAND ist ein reiner Nachteil: Keine der drei Karten hat noch Löcher.  **Beleg:** bebaubar vorher/nachher 43/43, 42/42, 65/65; Löcher entstehen nur durch SCHROTTFUND.  **Folge für Spieler:** +10 % Gegnerleben für nichts.  **Vorschlag:** neuer Vorteil, z. B. Schrotthaufen bebaubar, oder nur mit Loch anbieten.  **Aufwand:** S

### F10 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Gerostete Netze verstärken weiter, obwohl das Spiel „bis Wellenende aus“ sagt.  **Beleg:** `bestes_netz` prüft `bauten[c].rost`, das niemand setzt; die Welle merkt sich `gerostet`. Takt mit gerostetem Kühler: weiter 1,25.  **Folge für Spieler:** Rost ist bei Netzen harmlos, die Anzeige falsch.  **Vorschlag:** `gerostet` wie `stumm` behandeln.  **Aufwand:** S

### F11 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** „?“ in der Welle deckt den Bildschirm zu, die Welle läuft weiter.  **Beleg:** `_process` prüft nur `pause`; 5 s Anleitung = 5 s Welle bei Tempo 1.  **Folge für Spieler:** Wer nachliest, verliert Kern-Leben.  **Vorschlag:** bei `legende` anhalten.  **Aufwand:** S

### F12 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** RÜCKGÄNGIG stellt nicht alles her.  **Beleg:** `als_dict()` teilt `laden` und `stats` mit dem Lauf. Verkaufen, Karte bauen, RÜCKGÄNGIG: Geld zurück, gekaufte Karte fehlt im Laden. `verkauft` bleibt 1.  **Folge für Spieler:** Karte weg; Erfolg „Ohne Rückweg“ verloren.  **Vorschlag:** `duplicate(true)`; RÜCKGÄNGIG nach der nächsten Aktion löschen.  **Aufwand:** S

### F13 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** PANZERGLAS („auch über das Maximum“) verfällt still.  **Beleg:** 38/30, nächste BIOS-Wahl → 30/30. Pufferzelle („aufgefüllt“) senkt 38 auf 35.  **Folge für Spieler:** bis zu 8 Kern-Leben weg.  **Vorschlag:** nur bei GLASKANONE kappen, Pufferzelle nie senken.  **Aufwand:** S

### F14 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** App-Ende auf dem Sieg-Blatt: ENDLOS WEITER ist weg.  **Beleg:** `_ready` lädt nur Stände mit leerem `vorbei`.  **Folge für Spieler:** Der seltene Sieg lässt sich nicht fortsetzen.  **Vorschlag:** Sieg-Stand laden und Blatt zeigen.  **Aufwand:** S

### F15 | Schwere: klein | Art: Bug | Status: nachgestellt
**Was:** Falsches Ende-Blatt nach Aufgeben.  **Beleg:** `letzte_lieferung` wird nicht geleert: Es zeigt die Stoffe des vorigen Laufs. Endlos, Rekord 40, Aufgabe in Welle 23: „NEUER REKORD!“.  **Folge für Spieler:** falsche Angaben.  **Vorschlag:** beides zurücksetzen.  **Aufwand:** S

### F16 | Schwere: klein | Art: Technik | Status: nachgestellt
**Was:** Speicherlücken.  **Beleg:** NEU, Halten, Ziel, BIOS-Neuwurf und LOS speichern nicht; nach App-Ende in der Welle sind sie zurückgesetzt. In `_welle_ende` wird erst die Meta-Datei, zuletzt der Lauf geschrieben: Abbruch dazwischen (simuliert) zählt Sieg und Lieferung doppelt. Nach dem Laden ist die Gebäude-Reihenfolge sortiert: 94 von 260 Wellen liefen leicht anders, ab Stufe 2 wackelt teils ein anderes Gebäude.  **Folge für Spieler:** selten spürbar.  **Vorschlag:** bei LOS speichern, `JSON.stringify(…, "", false)`, Lauf zuerst schreiben.  **Aufwand:** S

### F17 | Schwere: klein | Art: Bug | Status: nachgestellt/belegt
**Was:** Kleinigkeiten.  **Beleg:**
- GEDRÄNGE: Vorschau Welle 11 zeigt 23 Gegner, es kommen 35.
- HEXA wird frei, auch wenn der Zwischenboss durchläuft.
- Das Rauschen gibt 0 statt 40 Beute.
- Der verbrauchte Zweite Kern wird wieder angeboten.
- SCHWARZMARKT + Lagerhalle: 6 statt höchstens 5 Angebote.
- `ersetzen` bleibt beim Laufwechsel stehen: Die nächste Wahl zeigt zuerst das Ersetzen-Blatt.
- Episch-Garantie, Sicht-Hilfe und Tauschregeln für Karte 2/3 aus dem Konzept fehlen.

**Folge für Spieler:** einzeln wenig.  **Vorschlag:** gesammelt beheben.  **Aufwand:** M

## So habe ich geprüft
- Eigene Skripte in `rev/arbeit/wacht_bugs`: Zufallsspieler über `_gui_input` (Tippen, Ziehen, Halten, Zurück, Neuladen), Logik-Läufe mit Speichervergleich vor jeder Welle, gezielte Nachstellungen, Speicherdatei mit fehlenden und falschen Feldern (fehlt ein Pflichtfeld: Lauf weg, kein Absturz).
- Store-Verhalten in einer Kopie mit `is_debug_build()` = false.
- Viele Läufe hatten künstlich viel Kern und Schrott, um weit zu kommen: keine Aussage zur Balance.
- NICHT geprüft: echtes Handy, echte Release-APK, App-Wechsel unter Android, jede der 30 BIOS und 34 Chips einzeln mit Messwert (Rest nur im Code gelesen), Schaffbarkeit aller Erfolge, englische Texte, Tempo auf dem Gerät.
