# WACHT: Spieldesign und Balance
## Kurzurteil
Das Spiel ist nicht zu schwer, der alte Bot ist zu dumm: Ein vernünftiger Spieler-Bot gewinnt Stufe 0 zu 87 %, der alte 1 von 12. Der Kern (bauen, Nachbarn, Laden) trägt, und die Stufen steigen sauber an. Der Spannungsbogen ist aber kaputt: Entschieden wird in Welle 5–10, Welle 11–19 passiert fast nichts, und der Endboss läuft auf Karte 1 und 2 immer durch, trotzdem gewinnt man.
Note: 6/10 (gutes Regelwerk, aber zweite Hälfte, Endboss und Roboter-Start brauchen Arbeit)

**Bots:** „klug“ = baut nach Wirkung je Schrott, reagiert auf die letzte Welle, rechnet nicht voraus. „Laie“ = kauft Zufälliges, stellt Türme an die Spur, kennt keine Boni. Klammer = 95-%-Bereich.

| klug, BYTE, 3 Karten | St. 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Siege | 87 % (73–94) | 87 % (73–94) | 81 % (66–91) | 73 % (57–85) | 62 % (46–76) | 39 % (25–55) |
| Aus bis W10 / W11–19 / W20 | 1/2/2 | 2/1/2 | 3/1/3 | 6/2/2 | 8/2/4 | 17/1/4 |

(je 36–38 Läufe)

| | Karte 1 | Karte 2 | Karte 3 |
|---|---|---|---|
| klug, alle Stufen (72–79 Läufe) | 67 % (56–76) | 65 % (54–75) | **83 % (73–90)** |
| Laie, Stufe 0, alle Roboter (je 168) | **16 % (11–22)** | 37 % (30–44) | 23 % (17–30) |

**Ziele aus Konzept 7.1:** Anfänger 50–65 %: Laie 25 % (22–29), verfehlt. Solide 85–95 %: 87 %, erreicht. Profi Stufe 5 25–40 %: schon „klug“ schafft 39 %, ein echter Profi also eher mehr. Ohne Werke verlieren: 23 % statt 67 % (Stufe 3), passt.

## Gut
- **Stufen** – die Siegquote fällt gleichmäßig von 87 auf 39 %, kein Sprung.
- **Werke lohnen sich, sind aber nicht alles** – ohne Werke 7 von 30 Siegen statt 20 von 30.
- **Viele Entscheidungen** – rund 170 Käufe, Ausbauten und Würfe je Lauf, etwa 8 je Welle.
- **Länge passt** – gemessen 8,5 Minuten Wellenzeit bei Tempo 1. Mit geschätzt 4 s je Entscheidung rund 20 Minuten (Ziel 20–25).

## Funde
### F1 | Schwere: hoch | Art: Balance | Status: nachgestellt
**Was:** Das Rauschen ist auf Karte 1 und 2 praktisch nicht zu besiegen, und man muss es auch nicht.  **Beleg:** 272 Läufe erreichten dort Welle 20: 0-mal wurde der Boss besiegt, 189-mal trotzdem gewonnen. Grund: Er kommt über Spur C (`wacht_daten.gd:190`), die nur 4 bzw. 3 Felder lang ist, also 11 bzw. 9 s bis zum Kern. Spur A hat 18 Felder (51 s). Er macht 20 Schaden, der Kern hat 30–35, und Flicken füllt vorher auf. Auf Karte 3 (alle Spuren 6 Felder) fiel er 82-mal in 113 Läufen.  **Folge für Spieler:** Das Finale endet mit einem Boss, der einfach durchläuft. Wer unter 21 Kern hat, verliert ohne Gegenmittel.  **Vorschlag (gegengeprüft):** Boss über Spur A schicken; erreicht er den Kern, ist der Lauf verloren. Leben 3600 bleiben.

| Versuch, gleiche Seeds | klug St. 0 (18) | Laie St. 0 (90) | Boss besiegt K1+K2 (klug) |
|---|---|---|---|
| heute | 67 % | 24 % | 0/14 |
| nur „Durchbruch = verloren“ | 39 % | 8 % | 0/14 |
| dazu Boss nur 2000 Leben, weiter Spur C | 44 % | 12 % | 0/14 |
| **Spur A + Durchbruch = verloren** | **61 %** | **21 %** | **10/14** |

Die Siegquote bleibt fast gleich, aber der Sieg ist verdient. Auf Stufe 3 sank sie von 44 auf 22 % (nur 18 Läufe): dort nachmessen.  **Aufwand:** S

### F2 | Schwere: hoch | Art: Balance | Status: nachgestellt
**Was:** Der Start-Bauplan entscheidet ab Stufe 1 fast allein.  **Beleg:** Stufe 3, klug: Start mit Turm (BYTE, HEXA, LOOP, SHIFT) 40/56 = 71 % (59–82). Start mit Klebefeld, Schott, Kühler, Verteiler, Presse oder Zufall (PATCH, GATE, VOLT, XOR, CLUMP, MIRA) 21/83 = 25 % (17–36), davon 45-mal Aus bis Welle 7. NULL (3/13) und OKTA (11/14) sind eigene Fälle.  **Folge für Spieler:** Die halbe Roboter-Auswahl fühlt sich ab Stufe 1 wie eine Strafe an.  **Vorschlag (gegengeprüft):** Diese sechs starten mit 40 statt 30 Schrott (= ein Bolzer). Gleiche Seeds: 20/72 (28 %) → 40/72 (56 %), Aus bis Welle 7: 39 → 20.  **Aufwand:** S

### F3 | Schwere: hoch | Art: Balance | Status: belegt
**Was:** Leerlauf in Welle 11–19.  **Beleg:** klug: nur 99 von 1631 dieser Wellen mit Kern-Treffer (6 %). Einkommen 160–240 je Welle, vor Welle 20 liegen im Schnitt 218 Schrott herum, beim Laien 438. Zinsen (höchstens 5) sind dann etwa 2 % des Einkommens, also egal.  **Folge für Spieler:** Eine halbe Laufzeit ohne Spannung, Geld ohne Zweck.  **Vorschlag:** Mehr Leben allein hilft nicht: W19 ×2,8 statt ×1,9 ändert beim klugen Bot nichts (72 → 72 %) und trifft eher den Laien (24 → 18 %, innerhalb der Streuung). Besser: (a) höhere Leben erst ab Stufe 1, (b) eine Ausgabe für viel Geld, z. B. Ausbau IV für 60–80 Schrott, höchstens 3 je Lauf, (c) Flicken jedes Mal +10 teurer.  **Aufwand:** M

### F4 | Schwere: hoch | Art: Balance | Status: belegt
**Was:** Die Lern-Karte ist für Anfänger die schwerste, die „schwerste Karte“ für gute Spieler die leichteste.  **Beleg:** Tabelle oben; `wacht_daten.gd:226` und `:258`. Karte 3 hat 65 Bauplätze (K1 43, K2 42), und dort hat Spur C keine Abkürzung. Für Laien ist sie nur früh hart (105 von 168 Aus bis W10).  **Folge für Spieler:** Der Einstieg ist härter als nötig, die Belohnungs-Karte enttäuscht Könner.  **Vorschlag:** Auf Karte 1 Spur C auf mindestens 8 Felder verlängern. Karte 3: 12–15 Felder zu Löchern machen (dann hat auch BIOS BAULAND wieder einen Sinn).  **Aufwand:** M

### F5 | Schwere: hoch | Art: Balance | Status: nachgestellt
**Was:** Die Wand für Einsteiger ist Welle 5–8, nicht der Zwischenboss.  **Beleg:** Stufe 0: Welle 1–4 fast ohne Schaden, dann öffnet Spur B. In der Laien-Teilmessung (214 Läufe) treffen in Welle 5 plötzlich 78 % der Läufe den Kern, Welle 5–8 kosten zusammen rund 16 Kern. 35 % der Laien sind bis Welle 10 raus. Der Notfall-Puffer (+10 Kern) half auf Karte 1 kaum messbar: 21/120 gegen 3/28.  **Folge für Spieler:** Erst zu leicht, dann ein Schlag ohne Vorwarnung.  **Vorschlag (gegengeprüft):** Stufe 0: 20 Schrott Zuschuss, wenn Spur B aufgeht. Der Laie erreicht Welle 20 dann in 51 statt 34 von 90 Läufen; die Siegquote steigt erst, wenn er auch den Boss schafft (21 → 24 %).  **Aufwand:** S

### F6 | Schwere: mittel | Art: Balance | Status: nachgestellt
**Was:** Der Bolzer ist Pflicht, Netze und Sperren sind Beiwerk.  **Beleg:** Stufe 3, je 30 Läufe (Bereich etwa ±17 Punkte):

| alles | ohne Bolzer | ohne Werke | ohne Netze | ohne Schott | ohne Sperren |
|---|---|---|---|---|---|
| 67 % | **10 %** | 23 % | 60 % | 70 % | 73 % |

Voll ausgebaut kostet der Bolzer 44 Schrott und macht mindestens so viel Schaden wie jeder andere Turm (40 % vom Gesamtschaden). Puls kostet 53 und macht ein Drittel davon.  **Folge für Spieler:** Zwei von vier Familien wirken freiwillig.  **Vorschlag:** Bolzer III Schaden 13 → 11; Puls 3/5/8 → 4/7/11; Kühler 25/35/50 → 30/45/65 %. Nicht simuliert.  **Aufwand:** S

### F7 | Schwere: mittel | Art: Balance | Status: belegt
**Was:** OKTA ist zu stark.  **Beleg:** Laie 26/42 = 62 % (47–75), alle anderen zusammen 101/462 = 22 %. Einkommen Welle 1–10: 600 gegen 260–400. Die Fähigkeit gibt jede Welle +2 Schrott je Tod, ungekürzt.  **Folge für Spieler:** Die Roboterwahl ist entschieden.  **Vorschlag:** +1 statt +2 je Tod, höchstens 10 je Welle.  **Aufwand:** S

### F8 | Schwere: mittel | Art: Idee | Status: belegt
**Was:** Jeder Lauf hat dieselben 20 Wellen und dieselben zwei Bosse, auf allen Karten.  **Beleg:** `WELLENPLAN` ist eine feste Liste (`wacht_daten.gd:170`); der Zufall steckt nur in Karte, Laden, BIOS und Chips.  **Folge für Spieler:** Nach etwa zehn Läufen kennt man alles auswendig.  **Vorschlag:** Für Welle 6–9, 11–14 und 15–19 je drei Pakete (Panzer / Luft / Schwarm), zu Beginn gezogen und angezeigt; dazu ein zweiter Endboss.  **Aufwand:** M

### F9 | Schwere: klein | Art: Balance | Status: belegt
**Was:** Chips und BIOS sind ungleich stark.  **Beleg:** Laie mit Zufallswahl, Läufe ab W14: mit Zweiter Kern +57 Punkte Siegquote, aber der Chip ersetzt bei 0 Kern genau den fehlenden Boss-Puffer (hängt an F1). PANZERGLAS +28 aus demselben Grund. Bei den übrigen Chips ist der Unterschied nicht sicher (±7).  **Vorschlag:** nach F1 neu messen.  **Aufwand:** S

## Vergleich mit Vorbildern (aus dem Gedächtnis, nicht nachgeschlagen)
- **Kingdom Rush:** Ein durchgelassener Endboss beendet die Karte. Das fehlt hier (F1).
- **Slay the Spire / Balatro:** Der Boss steht früh fest, man baut auf ihn hin. WACHT könnte ihn ab Welle 1 zeigen (F8).
- **Eigene Stärke von WACHT:** Nachbarschaft auf engem Brett. Pfeile und Rechnung machen die Boni lesbar (`w4_rechenkarte`).

## So habe ich geprüft
- Kopie von `core/wacht` im Arbeitsordner, Zahlen zur Laufzeit änderbar gemacht, sonst gleiche Regeln. Rund 2100 Läufe ohne Fenster.
- Alter Bot in der Kopie: 1 von 12 Siegen, wie bekannt.
- **Vorsicht:** Bots sind keine Menschen. „Klug“ kennt die nächsten zwei Wellen und sucht genau; der Laie kauft spät zu wenig ein. Vergleiche zwischen Varianten sind verlässlicher als die Prozentzahlen selbst. Vorschläge ohne „gegengeprüft“ sind geschätzt.
- Nicht geprüft: die 14 freischaltbaren Gebäude, gesperrte BIOS/Chips, Endlos, SHIFTs Verschieben und Versetzen, Zielwahl der Türme, echte Spieler. Der vorausrechnende „Profi“ lief nur 8-mal auf Stufe 0 (8 Siege).
