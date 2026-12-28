# Technik und Reife für die Veröffentlichung (B&B und WACHT)

## Kurzurteil
**Bits & Bolts** ist technisch fast bereit für das Update: Alte Spielstände passen, Rechte und 16-KB-Seiten stimmen. Offen sind lange Ladezeiten auf den höchsten Stufen, die Startzeit und der Datenschutztext. **WACHT** ist noch nicht reif. Die Bauphase rechnet in jedem Bild viel zu viel, und beim Update stünden alte Spieler ohne ihren Fortschritt da, und neue Spieler kämen in Bits & Bolts über dieses Spiel nicht mehr an REX.

Note B&B: 8/10 (solide, nur Ladezeit und Feinschliff). Note WACHT: 5/10 (sauberer Kern, aber Leistung und Update-Weg fehlen).

## Gut
- **B&B: Update von 1.5.0 klappt.** 10 mit dem Code von 1.5.0 erzeugte laufende Runs (Stufe 0–5 und Endlos) ergeben heute 10-mal genau dasselbe nächste Rätsel. Der Regelstand `run.rv` hält alt und neu getrennt (`core/run_logic.gd:9-12`).
- **Beide: sicheres Speichern.** `core/safe_save.gd` schreibt erst eine Nebendatei, prüft sie und behält die alte als `.bak`. Inhalt in beiden Repos gleich.
- **Beide: sparsame Rechte.** In den AABs 1.5.0 und 0.21.1 stehen nur Vibration, die eigene BABEL-Berechtigung (nur gleiche Signatur) und der geschützte Systemeintrag DUMP. Kein Internet. targetSdk 36, minSdk 24.
- **Beide: 16-KB-Seiten erfüllt.** Alle Bibliotheken in beiden AABs sind auf 16384 ausgerichtet.
- **Beide: Zurück und Kamera-Aussparung sind behandelt** (`wacht_bildschirm.gd:166`, `:3114`; `main.gd:131`, `:194`). Godot 4.7.2 meldet sich beim neuen Zurück-System von Android an.
- **WACHT: Die Wellen selbst rechnen schnell.** Welle 80 mit 26 Türmen: im Mittel 1,3 ms je Schritt am PC. Nach einer Unterbrechung von 4 s bekommt das Spiel höchstens 0,13 s auf einmal, die Welle springt also nicht vor.

## Funde

### F1 | Schwere: hoch | Art: Technik | Status: nachgestellt (Handywert geschätzt) | Spiel: WACHT
**Was:** Die Bauphase wird immer langsamer, je mehr steht. Die Abdeckung aller Spurfelder wird in jedem Bild zweimal neu berechnet, auch wenn nichts passiert.
**Beleg:** Zeit je `_draw` am PC: Welle 1 3,4 ms, Welle 10 8,3 ms, Welle 15 17 ms, Welle 20 21 ms, Welle 30 27 ms. Eine Abdeckung kostet dann 10,9 ms. Aufgerufen in `wacht_bildschirm.gd:1731` (Brett) und `:3016` (`luecken()` für die Tasten).
**Folge für Spieler:** Schätzung für ein Handy (2- bis 4-mal langsamer als der PC): ab Welle 15 etwa 15–30 Bilder je Sekunde, ab Welle 30 etwa 10–20. Ziehen ruckelt, der Akku leert sich.
**Vorschlag:** Abdeckung, Viertel und Lücken merken und nur nach Setzen, Ausbau, Verkauf, Schieben oder neuer Welle neu rechnen. Spart rund 22 von 27 ms.
**Aufwand:** S

### F2 | Schwere: hoch | Art: Technik | Status: belegt | Spiel: WACHT (trifft auch B&B)
**Was:** WACHT teilt über die BABEL-Verbindung nur noch die Lieferung, keine Roboter und Lacke. Es überschreibt damit die Datei des alten Spiels.
**Beleg:** `wacht_bildschirm.gd:415` schickt nur `game`, `title`, `lieferung`. Das alte Spiel schickte `bots`, `lacke`, `glows` (Tag archiv/licht, `autoload/game.gd`, `babel_own`). B&B zeigt REX nur, wenn ein anderes Spiel ihn meldet (`core/run_logic.gd:667-671`).
**Folge für Spieler:** Wer nach dem Tausch neu anfängt, bekommt REX und die Amps-&-Arcs-Lacke in B&B nicht mehr über dieses Spiel. Wer sie schon übernommen hat, behält sie.
**Vorschlag:** Vor dem Tausch REX und Lacke in WACHT einbauen und melden, mindestens die alten Werte aus `amps.json` weiter melden.
**Aufwand:** M

### F3 | Schwere: hoch | Art: Technik | Status: belegt | Spiel: WACHT
**Was:** Der alte Spielstand wird beim Update nicht gelesen. Er bleibt unbenutzt liegen.
**Beleg:** Alt `user://amps.json`, neu `user://wacht.save` und `user://wacht_meta.save` (`wacht_bildschirm.gd:9-10`). Kein Code liest `amps.json`. Das Konzept (8.4, 9.1) sieht die Übernahme von Lacken, Einstellungen und Erfolgen vor.
**Folge für Spieler:** Nach dem Update sind Roboter, Erfolge, Lacke, Verlauf, Sprache und Vibrationswahl weg, ohne Erklärung.
**Vorschlag:** Beim ersten Start einmal lesen: Sprache, Vibration, Röhrenbild, Lacke, passende Erfolge. Dazu ein Blatt „Neues Spiel, das bleibt“.
**Aufwand:** M

### F4 | Schwere: mittel | Art: Technik | Status: nachgestellt (Handywert geschätzt) | Spiel: B&B
**Was:** Rätsel auf den höchsten Stufen brauchen lange. Meist baut der Hintergrund sie vor. Wer schnell weitergeht oder die App neu öffnet, wartet auf einem stehenden Bild.
**Beleg:** Am PC, unter Last durch andere Prüfungen, wenige Runs: Stufe 0 Mittel 0,2 s, höchstens 1,6 s. Stufe 5 Hauptrechner Mittel 2,0 s, höchstens 5,7 s. Übertakten 10 höchstens 6,7 s. Endlos Etage 100 Mittel 1,8 s. Gewartet wird im Hauptfaden (`main.gd:3112-3114`, `puzzle_cache.gd` `wait_for`).
**Folge für Spieler:** Am Handy geschätzt 5–20 s Stillstand im schlimmsten Fall.
**Vorschlag:** Beim Warten nicht blockieren, sondern je Bild nachsehen und BYTE bewegen. Das fertige Rätsel im Run mitspeichern. Eine Zeitgrenze für den Generator.
**Aufwand:** M

### F5 | Schwere: mittel | Art: Technik | Status: belegt | Spiel: beide
**Was:** In Ruhe wird die Bildrate nicht gesenkt.
**Beleg:** Kein `max_fps` und kein `low_processor_usage_mode` in beiden Repos, gemessen 0 und aus. WACHT zeichnet in jedem Bild alles neu, auch in Pause und Menüs (`wacht_bildschirm.gd:512`). In B&B laufen Staub und Roboter der Startseite dauernd.
**Folge für Spieler:** Mehr Wärme und Akku als nötig.
**Vorschlag:** In Menüs und ruhiger Bauphase 30 Bilder je Sekunde, nach einer Berührung und in der Welle 60.
**Aufwand:** S

### F6 | Schwere: mittel | Art: Technik | Status: nachgestellt | Spiel: WACHT
**Was:** Am Ende einer Welle wird die Fortschrittsdatei viele Male hintereinander geschrieben.
**Beleg:** 19 Aufrufe von `meta_setzen` in einem `_welle_ende`, zusammen 317 ms am PC. Jeder Aufruf schreibt die ganze Datei (`wacht_bildschirm.gd:208-213`). Auch mitten in der Welle wird bei jeder neuen Gegnerart geschrieben (`_entdecken`). Rückgabewerte von `SafeSave.write` werden in beiden Spielen nicht beachtet.
**Folge für Spieler:** Ein kurzer Hänger am Wellenende. Bei vollem Speicher geht Fortschritt still verloren.
**Vorschlag:** Werte sammeln und einmal schreiben, bei Fehlschlag eine Meldung zeigen.
**Aufwand:** S

### F7 | Schwere: mittel | Art: Text | Status: belegt | Spiel: beide
**Was:** Die Datenschutzseiten passen nicht mehr genau.
**Beleg:** Beide Seiten nennen bei der BABEL-Verbindung nur Lackierungen. B&B teilt auch freigeschaltete Roboter und Rohstoffe (`autoload/game.gd`, `babel_own`), WACHT Rohstoffe. Die Amps-&-Arcs-Seite beschreibt außerdem eine Google-Rangliste, Musik und „im Spiel den Spielstand löschen“. In WACHT gibt es das alles nicht.
**Folge für Spieler:** Kein Datenabfluss, alles bleibt auf dem Gerät. Der Text muss aber stimmen, auch die Angaben in der Play Console.
**Vorschlag:** Roboter und Rohstoffe in beiden Sprachen ergänzen (auch `store/privacy.md`), die Amps-&-Arcs-Seite zusammen mit dem Tausch ändern, nicht vorher.
**Aufwand:** S

### F8 | Schwere: mittel | Art: Technik | Status: belegt | Spiel: WACHT
**Was:** Version und Google-Teil stammen noch vom alten Spiel.
**Beleg:** `export_presets.cfg` und `project.godot` stehen auf 0.21.1, Code 47. Dieser Code ist vergeben, der Play Store lehnt ihn ab. `data/play_games.json` fehlt, das Google-Addon ist im Paket, wird aber nie gestartet. Die alte Endlos-Liste zählte Takt × 100 + Roboter und passt nicht zu Wellen.
**Folge für Spieler:** In den Einstellungen steht „Version 0.21.1“. Alte und neue Bestwerte dürfen nicht in dieselbe Liste.
**Vorschlag:** Neue Nummer ab Code 48. Neue Bestenlisten anlegen, die alte ausblenden.
**Aufwand:** S (Nummer), M (Rangliste)

### F9 | Schwere: mittel | Art: Technik | Status: nachgestellt am PC | Spiel: B&B
**Was:** Das Laden der Hauptdatei dauert lange.
**Beleg:** `scenes/main.gd` (4309 Zeilen) und was daran hängt: 3,3–3,5 s in drei Messungen, davon rund 2,4 s für `main.gd` selbst. WACHT: 1,2 s. Gemessen mit der Entwickler-Fassung von Godot, das fertige Spiel kann schneller sein.
**Folge für Spieler:** Vermutlich einige Sekunden dunkles Bild vor dem Vorspann.
**Vorschlag:** Startzeit am Handy messen. Ist sie über 3 s, seltene Seiten (Werkstatt, Archiv, Einstellungen) in eigene Dateien legen und erst bei Bedarf laden.
**Aufwand:** M

### F10 | Schwere: klein | Art: Technik | Status: nachgestellt | Spiel: beide
**Was:** Die Tests helfen weniger, als sie könnten.
**Beleg:** WACHT: 594 bestanden in 25 s, aber 1637 Fehlerzeilen „Drawing is only allowed…“, darin gehen echte Fehler unter. B&B: 43 Effekt-Tests bestanden, aber `run_tests` und `run_ui_tests` waren unter Last nach je 280 s nicht fertig und wurden abgebrochen, ihr Ergebnis ist hier offen. Test-Versionen haben in WACHT alles frei (`OS.is_debug_build`), die echte Freischaltung sieht man erst im fertigen Paket.
**Folge für Spieler:** Keine direkte.
**Vorschlag:** Schnelle und lange Tests trennen, eine Zeitgrenze für `_draw` prüfen, einen Schalter „wie im Store“ für Test-Versionen.
**Aufwand:** S

## Checkliste bis zur Veröffentlichung
**Bits & Bolts (Update)**
- [ ] Neue Versionsnummer über 1.5.0, Code ab 65, Versionshinweise DE/EN
- [ ] Datenschutzseite und `store/privacy.md` ergänzen (F7)
- [ ] Am Handy prüfen: Startzeit, Wartezeit auf Stufe 5, Update über 1.5.0 mit laufendem Run
- [ ] Alle drei Testläufe einmal vollständig durchlaufen lassen
- [ ] Store-Bilder mit der neuen Karte, möglichst auch F4

**WACHT (ersetzt Amps & Arcs 0.21.1)**
- [ ] F1 und F6 beheben, dann am Handy bei Welle 20 und 30 messen
- [ ] Alten Spielstand übernehmen, Hinweisblatt (F3)
- [ ] REX, Lacke und Meldung an B&B (F2)
- [ ] Entscheiden: Rangliste und Erfolge bei Google jetzt oder später (F8)
- [ ] Version, Code ab 48, Datenschutzseite, Store-Texte und Bilder, README
- [ ] Fertiges Paket (nicht Debug) auf einem Handy mit altem 0.21.1-Stand testen, erst interner Test

## So habe ich geprüft
- Ohne Fenster mit Godot 4.7.2: Zeichenzeit nach Welle, Wellenschritte bis Welle 80 (Bot, Kern künstlich gefüllt), Speichern, Rätselbau, Laden, Verhalten nach Pause. Die Zeichenzeiten enthalten nur die Rechenarbeit, nicht die Grafikkarte.
- Zeiten entstanden, während andere Prüfungen liefen. Skripte: `rev/arbeit/technik/`.
- 1.5.0 aus Git ausgepackt und Runs mit dem heutigen Stand verglichen.
- **Nicht geprüft:** echtes Handy (Bildrate, Akku, Start, Speicher), echte Installation über die alte Version, Angaben in der Play Console, 32-Bit-Geräte (beide Spiele liefern nur 64 Bit).
