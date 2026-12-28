# Lines & Loads: Spieldesign und Balance
## Kurzurteil
Das Gerüst trägt: Alle 32 Ziele sind schaffbar, die Regeln sind gleichmäßig und die Rezeptkette ist schlüssig. Der Kern trägt noch nicht: Das Spiel verlangt kaum, dass man gut programmiert. Im ersten Abschnitt ist Tragen von Hand oft so schnell wie die Bits, und ab C2 braucht kein Ziel mehr einen neuen Baustein. Die Mengen sind zu klein, die Ketten zu lang. Darum lohnt sich eine Fabrik selten.
Note: 6/10 (sauber gebaut und vollständig spielbar, aber Programmieren zahlt sich zu wenig aus)

## Gut
- **Alles lösbar** – Die vier Durchläufe laufen fehlerfrei von F1 bis B8, auch mit nur 8 Bits bei allen Mengenzielen in Abschnitt 3 und 4.
- **Ruhig und ohne Sackgasse beim Material** – Adern gehen nie aus, BYTE braucht keinen Strom. Man kann jedes Mengenziel notfalls von Hand beenden.
- **Strom ist echt nötig** – Ganz ohne Laden bleiben die Durchläufe in F7, C3, D2 und B3 stehen. Mit der einen Zeile „wenn Akku unter 30“ steht in den Durchläufen von Abschnitt 1 und 2 nie ein Bit leer.
- **Dauerziele sind die besten Ziele** – D4 (12 Kabel und 12 Kontakte je Minute) und B5 (6 Steuerplatinen je Minute) verlangen als einzige eine ganze laufende Fabrik. Der Balken fällt nie zurück, das passt zum ruhigen Ton.
- **Übungen und Musterlösungen stimmen** – Alle 11 Herausforderungen und 8 Übungen sind lösbar (53 von 53 Prüfungen grün). Gut gelungen ist #11: eine Schmelze braucht wenig Bausteine (8), beide Schmelzen brauchen wenig Takte (112). Das sind zwei echte Wege.
- **Der Anfang ist klar gestaffelt** – F1 bis F4 bringen nacheinander Tragen, Programm, Schleife, Mengen und Bedingung. LOOP und GATE kommen genau dann, wenn man sie braucht.

## Funde
### F1 | Schwere: hoch | Art: Balance | Status: nachgestellt
**Was:** Im ersten Abschnitt ist Tragen von Hand etwa so schnell wie die Bits. Man kann die Festplatte ganz ohne ein einziges Programm fertig machen.
**Beleg:** Eigenes Skript: nur BYTE, kein Bit, alle Gebäude mit echtem Material bezahlt. F2: 135 Takte von Hand gegen 291 mit einem Bit. F3: 245 gegen 326 mit drei Bits. F5: 350 gegen 332. Langsamer ist die Hand bei F4 (446 gegen 276), F6 (530 gegen 325) und F8 (2748 gegen 1570). Ganz Abschnitt 1: 48 Minuten Laufzeit und 776 Tipps gegen 40 Minuten im Durchlauf mit Bits, der Gebäude und Bits sogar geschenkt bekommt. BYTE trägt 4, läuft 1,5 Felder je Takt und baut in 1 Takt ab (`core/werk/regeln.gd:13-16`); ein Bit trägt 2, läuft 1 Feld und braucht 2 Takte. In Abschnitt 2 verliert die Hand deutlich (99 gegen 48 Minuten).
**Folge für Spieler:** Wer einfach tippt, hat Erfolg und lernt das Programmieren nicht. Ausgerechnet das erste Bit lohnt sich für F2 nicht.
**Vorschlag:** F2 deutlich größer machen (etwa 30 Blech statt 10) und F3 ähnlich anheben. Oder BYTE nur 2 tragen lassen. Danach mit demselben Vergleich nachmessen: Ab F2 sollte das Bit gewinnen.
**Aufwand:** S

### F2 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Ein Bit mit leerem Akku kommt von allein nie wieder in Gang. Die im Konzept versprochene Rettung fehlt: „BYTE trägt ihn per Tipp zum nächsten Ladeplatz“ (Kapitel 4.7).
**Beleg:** Nach F4 liefen zwei Bits ohne Lade-Zeile. Sie standen nach 646 und 732 Takten leer (gut 5 bis 6 Minuten bei 1×, anderthalb bei 4×). Antippen tut nichts, `einbauen()` gibt leer zurück. Ein neues Programm „gehe zu Notstrom, lade auf“ half auch nach 2000 Takten nicht: Der Weg wird vorab bezahlt (`core/werk/welt.gd`, `_bezahle`). Auch Akku II einbauen füllt nichts. Bits kann man nicht verschrotten. Einziger Ausweg vor B4: Generator und Ladeplatz direkt neben das Bit bauen (nachgestellt, klappt), das sagt aber niemand.
**Folge für Spieler:** Ein Bit und seine Adresse sind praktisch verloren, und das genau dann, wenn Strom neu ist. Das widerspricht der Säule „ein Fehler kostet nur Zeit“.
**Vorschlag:** Tipp auf ein leeres Bit: BYTE holt es ab, trägt es zur nächsten Ladestelle und lässt es dort laden. Dazu ein Satz von BYTE: „Bit 2 ist leer. Tipp es an, ich trag es.“
**Aufwand:** M

### F3 | Schwere: hoch | Art: Balance | Status: nachgestellt
**Was:** Ab C2 verlangt kein Ziel mehr einen neuen Baustein. Zettel, Rechnen, eigene Bausteine, Listen, Signale, SOLANGE, WARTE BIS, GIB PROGRAMM und BAUE GEBÄUDE bleiben Zugabe.
**Beleg:** Die Abschnitte 3 und 4 laufen komplett mit 8 Bausteinen: GEHE ZU, BAUE AB, NIMM, LEGE AB, WIEDERHOLE, WARTE, LADE AUF, WENN/SONST. Dazu kommen die Bedingungen Akku und ANZAHL und der Ort NÄCHSTE. Alles davon ist nach C1 frei. Das längste Programm hat 9 Zeilen, Speicher II und III braucht man nie. Auch D6 „Der Reihe nach“, im Konzept ein „Variablen-Rätsel“, löst sich mit einem Bit je Sorte, das einfach wartet, bis es dran ist (`tests/werk_durchlauf3.gd`, `folge`).
**Folge für Spieler:** OKTA, PATCH, ASKI und MORSE bringen Neues, das man nur in der Übung einmal braucht. Danach gibt es keinen Grund dafür. Die zweite Hälfte wiederholt denselben Gedanken mit anderen Teilen.
**Vorschlag:** Je Lehrer ein Ziel bauen, bei dem der neue Baustein klar gewinnt. Beispiele: wechselnde Bestellungen am Laufwerk (Liste), eine Maschine für zwei Rezepte bei wenig Bauplatz (Zettel, STELLE REZEPT EIN), D6 mit höchstens zwei Bits am Ziel oder wechselndem Muster. Die offenen Herausforderungen der Gruppen 4 bis 7 zuerst bauen, dort gehören diese Ideen hin.
**Aufwand:** L

### F4 | Schwere: hoch | Art: Balance | Status: nachgestellt
**Was:** Spätere Ziele verlangen sehr viele Sorten, aber nur winzige Mengen. Automatisieren lohnt sich dabei nicht.
**Beleg:** Aus dem Rezeptbaum gerechnet: B7 braucht 27 Rezepte für nur 6 Endteile und 170 Rohstoffe. C9: 16 Rezepte, 73 Rohstoffe. B8, das Finale: 16 Rezepte, 111 Rohstoffe, also weniger als D3 (220). Im Durchlauf heißt das für B7: 41 Umbauten der Werkstatt, 433-mal ein Bit neu einstellen, 73 verschiedene Programme. Für D7 sind es 31 Umbauten und 316 Einstellungen. (Der Durchlauf stellt Teil für Teil her; wer dauerhafte Linien baut, stellt weniger um, muss aber für wenige Stücke mehr aufbauen.)
**Folge für Spieler:** Das fühlt sich nach Einkaufsliste an, nicht nach Fabrik. Der Aufwand steigt mit den Sorten, der Ertrag eines guten Programms sinkt.
**Vorschlag:** Weniger verschiedene Teile je Ziel, dafür größere Mengen oder eine Rate. Aus C7, D5 und B6 Dauerziele machen, denn die funktionieren. B7 so stellen, dass die alten Abschnitte liefern und der Lift gebraucht wird.
**Aufwand:** M

### F5 | Schwere: mittel | Art: Bedienung | Status: belegt
**Was:** Bis F8 kann man kein Programm von einem Bit auf ein anderes übertragen. Das Konzept sieht dafür „Programm übernehmen“ ab F3 und ein Vorlagen-Regal ab F1 vor (Kapitel 3.1 und 5.8).
**Beleg:** Der Knopf REGAL erscheint erst mit dem Baustein `regal` (`ui/werk/werk_bildschirm.gd:2779`), den F8 freigibt. Einen anderen Weg zum Kopieren gibt es im Code nicht. Dabei sind ab F6 sieben Bits erlaubt. Ein durchgehendes Programm auf alle Bits kopiert wäre hier sogar die beste Lösung: F5 175 statt 332 Takte, F6 211 statt 325 gegenüber der Arbeitsteilung im Durchlauf.
**Folge für Spieler:** Sieben Bits mit je 9 bis 14 Zeilen von Hand füllen. Das macht das Tippen von Hand (F1) noch verlockender.
**Vorschlag:** Regal schon mit F2 freigeben. Bei F8 bleibt als Belohnung, dass es in allen Abschnitten gilt.
**Aufwand:** S

### F6 | Schwere: mittel | Art: Balance | Status: nachgestellt
**Was:** B4 „Selbst gebaut“ soll zeigen, dass Bits Bits bauen. Man erfüllt es mit einem Programm aus einer Zeile, und BYTE füttert die Montage von Hand.
**Beleg:** Eigenes Skript: Dauerauftrag an, Vorlage „gehe zu Frontblende“, BYTE trägt Blech und Draht. Fertig nach 594 Takten (5 Minuten) und 54 Tipps. Kein anderes Bit hat gearbeitet. Das Konzept sagt: „BYTE darf die Montage nicht anfassen“ (6.7).
**Folge für Spieler:** Der Höhepunkt „Roboter bauen Roboter“ geht an einem vorbei, ohne dass man ihn erlebt.
**Vorschlag:** Bei B4 nur Bits zählen, deren Blech und Draht ein Bit gebracht hat. BYTE sagt dann: „Ich schau nur zu.“
**Aufwand:** S

### F7 | Schwere: mittel | Art: Balance | Status: nachgestellt
**Was:** Das Meisterstück #30 „Selbstversorger“ geht ganz ohne Strom. Fünf Zeilen reichen für alle neun LEDs.
**Beleg:** Zwei Bits mit demselben Programm (GEHE ZU K, WIEDERHOLE 2, BAUE AB, GEHE ZU Ziel, LEGE AB): 5 Bausteine (Grenze 14), Akku 78 (Grenze 112), 2 Bits. Kupfer und Ziel liegen nebeneinander, der Startakku 40 reicht für die Hälfte (`core/werk/herausforderung.gd`, #30). Die Musterlösung mit Generator schneidet mit 16 Bausteinen und Akku 112 schlechter ab.
**Folge für Spieler:** Das schwerste Energie-Rätsel ist das leichteste der Gruppe. Generator und Staub sind Dekoration.
**Vorschlag:** Ziel weiter weg vom Kupfer setzen oder 40 Kupfer verlangen, sodass drei volle Akkus sicher nicht reichen. Dann die Grenzen neu messen.
**Aufwand:** S

### F8 | Schwere: mittel | Art: Balance | Status: belegt
**Was:** In zwei Herausforderungen ist die Bausteine-Wertung beim Öffnen nicht erreichbar.
**Beleg:** #06 „Pendel“ verlangt 7 für „gut“ und 5 für „sehr gut“. Kiste A versperrt den Gang, also braucht man zwei verschiedene Programme mit je mindestens 4 Zeilen, zusammen 8. #08 „Treppe“ verlangt 12 und 9. Fünf Kisten brauchen je ein GEHE ZU und ein LEGE AB, dazu das Holen. Mit den Bausteinen aus F1 bis F6 bleibt das über 12; die Musterlösung hat 30. Mit ZETTEL und FÜR JEDES (erst nach B1) sind es 7, das habe ich nachgestellt.
**Folge für Spieler:** Man sucht nach einer Lösung, die es noch nicht gibt, und erfährt nicht, warum.
**Vorschlag:** #06 auf 9/8 setzen. #08 später öffnen oder den Hinweis zeigen „Mit ZETTEL geht es kürzer, komm wieder“.
**Aufwand:** S

### F9 | Schwere: mittel | Art: Balance | Status: nachgestellt
**Was:** Vier Ziele laufen sehr lang, und mehr Bits helfen dabei kaum.
**Beleg:** Reine Laufzeit bei 1× im Durchlauf: D3 17, D6 22, D7 23, B7 20 Minuten. Das Konzept will höchstens 3 bis 5 je Ziel (8.3). Bei 4× sind es 4 bis 6 Minuten. Die Bits warten dabei 73 bis 82 % ihrer Zeit. Mit nur 8 arbeitenden Bits (außer bei den Dauerzielen und B4) dauert Abschnitt 3 fast gleich lang (83 statt 81 Minuten), Abschnitt 4 ebenso (70 statt 70). Dieses Ergebnis gilt für die Bauweise des Durchlaufs, eine Maschine je Sorte und ein Teil nach dem anderen. Alle vier Abschnitte zusammen: 239 Minuten Laufzeit bei 1×, etwa 60 bei 4×.
**Folge für Spieler:** Adressen 17 bis 24 fühlen sich als Belohnung leer an, wenn man nicht viele Linien gleichzeitig baut.
**Vorschlag:** D3 und D6 in den Mengen teilen. In der Engpass-Ansicht klar sagen: „Zweite Maschine hilft, mehr Bits nicht.“
**Aufwand:** S

### F10 | Schwere: mittel | Art: Balance | Status: belegt
**Was:** Neues kommt in Stößen, danach lange nichts. Nur 8 von 31 Zielen vor dem Ende bringen einen Lehrer mit.
**Beleg:** C5 schaltet auf einmal ES GIBT, NICHT/UND/ODER, RAUS, VON VORN, STOPP und Zonen frei, dazu Belichter, Chip, Tempo II und zwei Adressen, ohne Lehrer und ohne Übung (`core/werk/kampagne.gd`, ZIELE und BESUCHE). Auch D2 (Rechnen, gemeinsame Zettel, Rezept einstellen) hat keinen. Dagegen bringen F5, F7, C4, C6, C7, C8, D3, D6 und B5 bis B8 keinen neuen Baustein, zuletzt vier Ziele hintereinander.
**Folge für Spieler:** Zuerst zu viel auf einer Karte, dann kein neuer Gedanke mehr. Besonders das letzte Stück ist nur noch Abarbeiten.
**Vorschlag:** C5 aufteilen: Zonen nach C6, RAUS und VON VORN nach C7, STOPP nach C8. Für D2 ein kurzer zweiter Besuch von OKTA.
**Aufwand:** M

### F11 | Schwere: mittel | Art: Balance | Status: nachgestellt
**Was:** Generator, Ladeplatz, Staub und Brikett sind bequem, aber nie nötig. Die kostenlose Notstrom-Buchse trägt die ganze Kampagne.
**Beleg:** Abschnitt 1 läuft im mitgelieferten Durchlauf nur mit der Buchse, ohne ein leeres Bit. Ich habe Abschnitt 2 bis 4 ebenso umgestellt: Alles wird fertig, nur langsamer (68 statt 48, 125 statt 81, 87 statt 70 Minuten). Einschneidend ist es nur beim Dauerziel D4 (25 statt 5 Minuten). Mit Generator verbringen Bits in Abschnitt 3 und 4 nur 0 bis 4 % der Zeit an der Ladestelle; das Konzept wollte 10 bis 20 % für Strom insgesamt (Wege und Staub-Bits sind in meiner Zahl nicht drin).
**Folge für Spieler:** F4 kündigt Stromversorgung als neue Aufgabe an. In Abschnitt 1 lohnt sich der Generator aber nicht.
**Vorschlag:** So lassen, wenn Strom nur nebenbei laufen soll. Sonst ein Ziel, das den Generator braucht, etwa F5 mit „liefere 6 Briketts“, oder D4 als Strom-Prüfung ausdrücklich ankündigen.
**Aufwand:** S

### F12 | Schwere: mittel | Art: Balance | Status: belegt
**Was:** Nach B8 fällt die Motivation ab. B6, B7 und B8 schalten kaum etwas frei, und nach dem Abspann gibt es keine Aufgabe mehr.
**Beleg:** B6 gibt nur eine größere Karte, B7 und B8 haben eine leere Freischaltung (`core/werk/kampagne.gd`, ZIELE). Freies Spiel und Wochenaufgabe sind bekannt noch nicht gebaut. Bis dahin bleiben 11 Herausforderungen, von denen alle schon ab F6 offen sind. BYTE sagt nach dem Ende weiter „Das nächste Laufwerk wartet“, obwohl keines mehr kommt (`byte_sagt`, `ui/werk/werk_bildschirm.gd:2306`).
**Folge für Spieler:** Man hat 24 Bits und alle Teile und keinen Grund, sie zu benutzen.
**Vorschlag:** Als kleine Lösung ein endloser Auftrag je Laufwerk mit wachsender Rate und Bestmarke, gebaut auf den Dauerzielen. BYTEs Satz nach B8 ändern.
**Aufwand:** M

### F13 | Schwere: klein | Art: Balance | Status: belegt
**Was:** Kleinkram bei Wertung und Werkzeugen. Die Bits-Wertung ist geschenkt, und viele Freischaltungen braucht man nie.
**Beleg:** In allen 11 Herausforderungen ist die Bits-Grenze gleich der Zahl der Startfelder. Jede Lösung bekommt dort 3 LEDs, das sind 33 von 99 Meisterpunkten. Kein Durchlauf benutzt Großkiste, Sauger, Staubsammler, Lift, Lichtzelle, Lastbit, Akku II und III, Speicher II und III, Tragkraft III, Tempo III, Getriebesatz, Auswurfsatz oder Akkupack.
**Folge für Spieler:** Eine von drei Zahlen sagt nichts aus. Teure Upgrades wirken wie Pflicht, sind aber keine.
**Vorschlag:** Bits-Grenze dort auf 1 setzen, wo ein Bit reicht (#04 und #07 nachgestellt). Zwei oder drei Upgrades streichen oder an ein Ziel binden, etwa ein langer Weg für das Lastbit.
**Aufwand:** S

## So habe ich geprüft
Gelesen: Konzept (Hauptdokument), alle Ziele und Freischaltungen, Regeln, Welt-Logik, Herausforderungen, die vier Durchläufe. Gelaufen: `werk_durchlauf` 1 bis 4 und `werk_hf_tests`, alle grün. Dazu eigene Skripte ohne Fenster: Kampagne nur mit BYTE samt Baukosten, Durchläufe ohne Laden, nur mit Notstrom und mit höchstens 8 oder 12 Bits, ein Programm auf viele Bits kopiert, leeres Bit retten, B4 von Hand, 20 andere Lösungen für Herausforderungen und der Rohstoffbedarf je Ziel.

Grenzen: Alle Minuten sind reine Laufzeit bei 1×, keine Spielzeit von Menschen. Denk- und Bauzeit habe ich nicht gemessen. Das Hand-Skript arbeitet streng nacheinander und räumt überzählige Ware kostenlos weg, es ist also eine grobe Messung; B4 ist dort ausgelassen und einzeln geprüft. Die Durchläufe bekommen Gebäude, Bits und Upgrades geschenkt. Eine dauerhaft laufende Großfabrik mit parallelen Linien habe ich nicht gebaut. Nicht geprüft: Handy, Lesbarkeit, Bedienung im Editor, Echtzeit-Gefühl. Dass die Kampagne 13 bis 14 Stunden dauert, steht im Konzept; belegen kann ich es nicht.
