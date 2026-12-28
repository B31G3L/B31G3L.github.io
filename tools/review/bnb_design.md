# Bits & Bolts – Spieldesign und Balance
## Kurzurteil
Das Rätsel, die Ereignisse und der Sammelteil tragen über viele Runs. Der neue Run-Teil (Wege, Module) sieht nach Entscheidungen aus, hat aber kaum welche: Die besondere Station ist fast immer besser, und man kann immer alle sechs nehmen. Dazu kommt ein schwerer Fehler: Manche Hauptrechner-Sektoren von MIRA lassen das Spiel minutenlang einfrieren.
Note: 6/10 (starker Kern, aber die Wegwahl ist fast ohne Preis und ein Bau-Hänger trifft Fortgeschrittene)

## Gut
- **Viel Abwechslung zwischen Runs** – 98 verschiedene Stationsfolgen in 400 Karten ab Stufe 1 (Stufe 0: 21).
- **Kaum tote Angebote** – nur 0–6 % der angebotenen Module sind im Rest der Karte nutzlos.
- **Schwerer wird es ohne Uhr** – Stufe 0→5 verdoppelt die Last je Rätsel (40 → 81) und bringt mehr Vorausdenken (8 → 36 Schritte je Run).
- **Guter Sammelbogen** – gewinnt man die Hälfte der Runs, sind nach 10 Runs etwa 10–22 Roboter frei, alle 37 und alle Erinnerungen nach 71–126 Runs (Simulation). Am Run-Ende steht ein nächstes Ziel.
- **Punkte ohne Farm-Trick** – es zählt die Bestmarke je Roboter, der Stufenfaktor belohnt Schweres. Ein Umweg über die Wartung kostet Punkte (Stufe 5: 9000 → 8500).

## Funde
### F1 | Schwere: kritisch | Art: Bug | Status: nachgestellt
**Was:** Kommt MIRA in Sektor 2 oder 4 des Hauptrechners (ab Stufe 3), treffen „Spiegel“, „Einzigartig“ und MIRAs Klammer zusammen. Liegen die zwei Linien nicht genau gegenüber, gibt es kein solches Raster: Spiegel und Klammer erzwingen zwei gleiche Zeilen, Einzigartig verbietet sie. Der Generator sucht trotzdem bis zu 200-mal und das je Bauversuch neu.
**Beleg:** `core/generator.gd:163`, `core/run_logic.gd` `BOSS_RULES`/`_plan`/`_build`. Am PC: Seed 100018 Stufe 5, Sektor 4: **156 s**; Seed 100021 Stufe 3, Sektor 2: 54 s (andere Agenten liefen mit). Sind alle Roboter frei, betrifft es **5,2 % der Runs auf Stufe 4 und 5, 5,0 % auf Stufe 3** (je 3000 Seeds), bei weniger freien Robotern mehr. Die Regeln und der Generator sind in 1.5.0 schon gleich, der Fehler ist also im Store.
**Folge für Spieler:** Oft baut der Hintergrund schon während des Sektors davor. Reicht das nicht, wartet `_start_run_puzzle` (`scenes/main.gd:3112`) im Hauptthread: Das Bild steht, Android kann „App reagiert nicht“ melden. Nach einem Neustart beginnt derselbe Bau von vorn. Am Handy nicht gemessen.
**Vorschlag:** MIRA nie in einen Spiegel-Sektor setzen, sondern in Sektor 1 oder 3 tauschen. „Einzigartig“ nur wegzulassen reicht nicht ganz: Bei 8×8 fand auch dann eine Lage (Zeile 1 und 7) in drei Versuchen keine Lösung. Dazu eine Zeitgrenze im Generator und ein Test, der alle Roboter × Spiegel-Sektoren baut.
**Aufwand:** S

### F2 | Schwere: hoch | Art: Balance | Status: belegt
**Was:** Die besondere Station gewinnt fast immer gegen das normale Rätsel.
**Beleg:** Text im Spiel: „Rätsel: ohne Besonderheit, ohne Lohn“ (`node_p_d`). Gemessen, besondere Station gegen Rätsel derselben Etage:

| Station | Last Stufe 2 | Last Stufe 5 | Ereignisse Stufe 5 | Lohn |
|---|---|---|---|---|
| Werkbank | 35 statt 40 | **38 statt 59** | 0 statt 0,5 | Modul |
| Wartung | 0 statt 47 | 0 statt 68 | 0 statt 0,9 | +2/+3 Ladung oder Tipp |
| Speicher | 46 statt 46 | 73 statt 69 | 0,8 statt 0,7 | Erinnerung oder Tipp |
| Störung | 48 statt 48 | 76 statt 74 | 1,1 statt 0,55 | Modul oder Tipp |

Nur die Störung hat ein Risiko, und ab Übertakten 6 fällt auch das weg (1,09 gegen 1,09 Ereignisse). In 3200 von 3200 Karten führt ein Weg durch **alle sechs** besonderen Stationen; die Verbindungslinien zwingen also nie zu einem Verzicht.
**Folge für Spieler:** Nach wenigen Runs tippt man immer die besondere Seite an. Im Modell steigt die Siegquote dadurch auf Stufe 3 von 55 auf 91 %, auf Stufe 5 von 14 auf 55 % (Profil „Geübt“).
**Vorschlag:** (1) Rätsel an Gabelungen bekommt Lohn: ohne Kurzschluss +1 Ladung, bei vollem Akku +1 Tipp. Das hebt den geraden Weg im Modell auf Stufe 3 von 54 auf 76 %. (2) Werkbank ab Stufe 3 mit normaler Denkstufe. (3) Störung bringt ab Stufe 3 zwei Ereignisse, dafür Modul **und** Tipp. (4) Linien so legen, dass höchstens vier von sechs besonderen Stationen erreichbar sind.
**Aufwand:** M

### F3 | Schwere: hoch | Art: Balance | Status: belegt (Quote: Modell)
**Was:** Raten ist billiger als Denken. Bei nur 0 und 1 verrät jeder Kurzschluss die richtige Ziffer, auch wenn sie ab Stufe 2 nicht mehr als Notiz erscheint. Ein Rateversuch kostet im Schnitt eine halbe Ladung, ein Tipp immer einen ganzen Tipp.
**Beleg:** `play_screen.gd:1155 ff.`. Wer alle einfachen Schritte richtig macht und bei jedem Durchdenken-Schritt erst Tipps nutzt und dann rät, gewinnt mit besonderen Wegen **99 % auf Stufe 1, 86 % auf Stufe 2, 65 % auf Stufe 3**, 17 % auf Stufe 5. Endlos: im Mittel 42 Etagen.
**Folge für Spieler:** Das Vorausdenken lässt sich bis Stufe 3 überspringen.
**Vorschlag:** Ab Stufe 2 kostet der zweite und jeder weitere Kurzschluss im selben Rätsel 1 mehr. Das wirkt, aber mäßig: Rater auf Stufe 2 von 86 auf 73 %, Geübte auf Stufe 3 von 91 auf 85 %. Mit F2 zusammen angehen.
**Aufwand:** S

### F4 | Schwere: mittel | Art: Balance | Status: belegt
**Was:** Die Stufen wachsen ungleich.
**Beleg:** Last je Rätsel, Stufe 0–5: 40,0 · 43,7 · 50,5 · 56,1 · **74,6** · 81,0. Also +9, +16, +11, **+33**, +9 %. Vorausdenken je Run: 8 · 9 · **21** · 27 · 31 · 36.
**Folge für Spieler:** Sprünge bei 1→2 (Denken) und 3→4 (Zellen), danach ein Plateau.
**Vorschlag:** Stufe 1: ab Etage 4 ohne den Denk-Nachlass. Stufe 4: erste 8×8-Etage erst Etage 8, erster Sektor 6×6. Stufe 5 bleibt.
**Aufwand:** S

### F5 | Schwere: mittel | Art: Balance | Status: belegt (Quote: Modell)
**Was:** Von zehn Übertakten-Schritten merkt man etwa die Hälfte kaum.
**Beleg:** Siegquote „Geübt“ Schritt 0–10: 56 · 52 · 49 · 47 · **22** · 16 · 15 · **7** · 3 · 2 · 1 %. „Könner“: 98 · 98 · 98 · 98 · 93 · 91 · 90 · **80** · 71 · 65 · 58 %. Schritt 1, 2, 3 und 6 ändern höchstens 4 Punkte. Schritt 6 umgeht man über Werkbank und Wartung.
**Folge für Spieler:** Drei Schritte passiert wenig, dann kommt eine Wand.
**Vorschlag:** Reihenfolge ändern: 5 (zwei Plätze) auf 1, 8 (4 Ladungen) auf 3, 4 später auf 6. Schritt 6 soll auch für die Werkbank gelten.
**Aufwand:** S

### F6 | Schwere: mittel | Art: Balance | Status: Modell
**Was:** Module sind sehr ungleich stark.
**Beleg:** Plus an Siegquote mit genau einem Modul ab Start (Stufe 3, „Geübt“, ohne 46 %): Kühler +23, Notstrom +22, Kondensator +15, Lupe +13, Spürnase +12, Sicherung +12 … Prüfgerät +3, Echo +3, Sortierer +2, Doppeltipp +2, Antenne +1. Man bekommt auf besonderen Wegen im Mittel 3,3–3,9 Module bei 3 Plätzen, geraden Weges 0,9–1,8.
**Folge für Spieler:** Nach wenigen Runs nimmt man immer dieselben. Lupe und Spürnase sind sich sehr ähnlich.
**Vorschlag:** Antenne: Sicht +2. Echo: zwei Notizen. Sortierer: ganze Zeile. Doppeltipp: die nächsten zwei Tipps. Kühler: nur der erste Kurzschluss je Rätsel. Auf der Karte vor der Wahl zeigen, wie viele passende Ereignisse noch kommen („noch 2× Nebel“).
**Aufwand:** S

### F7 | Schwere: klein | Art: Balance | Status: Simulation
**Was:** Fünf Roboter hängen in einer langen Kette: HEXA → CHROMA → PIXA → SWAP → CLUMP.
**Beleg:** Bei 50 % Siegen und zufälliger Roboterwahl kommen sie im Mittel nach 9, 61, 73, 81 und 91 Runs; alle anderen bis Run 41. Wer gezielt HEXA spielt, ist vermutlich schneller.
**Vorschlag:** CHROMA 8 statt 15, PIXA, SWAP und CLUMP je 5 statt 10.
**Aufwand:** S

### F8 | Schwere: klein | Art: Text | Status: belegt
**Was:** Die Stufentexte sind veraltet. **Beleg:** `level_fx_4` sagt „8x8 ab Etage 8“, gebaut wird ab Etage 7 (`BIG_FLOOR_V2`). Bei Stufe 3 fehlt das 8×8 auf Etage 7, bei Stufe 1 fehlen die Endgegner-Regeln. `goal_memories` nennt nur den Hauptrechner, nicht den Speicher. Übertakten taucht als „Nächstes Ziel“ erst auf, wenn alle Roboter, Meisterlacke und Erinnerungen da sind (`main.gd:1884–1908`). **Folge für Spieler:** falsche Erwartung, Profis übersehen ihr Ziel. **Vorschlag:** Texte anpassen, Übertakten direkt nach dem ersten Sieg auf Stufe 5 nennen. **Aufwand:** S

### F9 | Schwere: klein | Art: Idee | Status: Modell
**Was:** Endlos misst bei sehr guten Spielern vor allem Ausdauer. **Beleg:** Etagen im Mittel: Einsteiger 9, Geübt 35, Könner 68, Meister 186. **Vorschlag:** Überstufen ab Etage 101 alle 10 statt 20 Etagen. Das ändert die Vergleichbarkeit der Rangliste. **Aufwand:** S

## So habe ich geprüft
- **Gemessen:** 146 Runs mit allen Rätseln gebaut (16–17 je Stufe 0–5 und Übertakten 3, 6, 9), 3200 Karten nur als Plan, 24 simulierte Laufbahnen. Drei Runs auf Stufe 4 sind wegen F1 ausgelassen.
- **Last** = leere Zellen + 6 je Durchdenken + 2 je Regelschritt, wie in `balance_report.gd`.
- **Modell, alles Annahmen:** Fehler je Zelle 1,5 / 0,7 / 0,3 / 0,1 % und „kommt beim Durchdenken nicht weiter“ 40 / 20 / 8 / 2 % (Einsteiger, Geübt, Könner, Meister); Regelschritte 2-mal, Ereignisse 1,5-mal so fehleranfällig. Mit milderen oder härteren Werten ändern sich die Quoten stark (Stufe 3, Geübt, gerade/besonders: 80/99 bis 23/71 %), der Vorsprung der besonderen Wege bleibt. Die Werte der antippbaren Module, von Echo und Doppeltipp sind am unsichersten. Endlos ist nur angenähert.
- **Nicht geprüft:** echte Spielzeiten und Siegquoten (liegen nur auf Geräten), Laufdauer in Minuten, Bauzeit am Handy, Einstieg mit echten Neulingen, die Vorschläge zu F4–F7 im Spiel.
- Skripte: `rev/arbeit/bnb_design/`. Am Repo wurde nichts geändert.
