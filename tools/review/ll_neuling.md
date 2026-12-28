# Lines & Loads: Neuling, die erste Stunde
## Kurzurteil
Die ersten 20 Sekunden sind stark: Man tippt auf Losbauen, folgt dem Pfeil und hat nach 5 Tippern das erste Ziel geschafft. Danach bricht der Einstieg. Der erste Roboter, um den es im ganzen Spiel geht, lässt sich in F2 und F3 nicht bauen, weil der Knopf fehlt. Ein einziger falscher Tipp in F1 kann den Spielstand festfahren. Das Aussehen trägt jetzt, der Einstieg noch nicht; die schwersten Fehler sind aber klein und schnell zu beheben.
Note: 4/10 (schöner, klarer Start, aber zwei kritische Sperren und ein Übungs- und Editorablauf, der Anfänger in die Irre führt)

## Gut
- **Schneller erster Erfolg** – F1 braucht 5 Tipper (mit Losbauen) und rund 18 Sekunden bei Tempo 1. Pfeil und Satz passen zusammen: „Tipp auf den Haufen mit dem Pfeil“ (Bild `b1_anfang`).
- **Ein Tipp, ein Auftrag** – BYTE läuft hin, füllt sich die Hände und legt am Ziel ab. Das versteht man ohne Anleitung.
- **Vorspann** – kurz (4 Sekunden), ohne Ton verständlich, durch Antippen zu überspringen. Er zeigt, wo man ist.
- **Fehler sind ohne Ton sichtbar** – Falsche Orte geben ein Schild auf der Karte („Schmelze nimmt kein Kupfer“). Hängt ein Bit, sagt BYTE: „Bit 1 hängt: Ich stehe an keinem Vorkommen. Tipp es an.“ Dazu gibt es Farbe und laut Code Vibration.
- **Ort wählen im Programm** – Nach GEHE ZU fragt das Spiel sofort nach dem Ziel, mit gelbem Rahmen und dem Satz „Tippe oben auf das Ziel“.
- **Anleitung und Rezepte** – sieben kurze Punkte mit Bild (`a2_anleitung`). Maschinen zeigen ihr Rezept als Bilder mit Zahlen.

## Funde
### F1 | Schwere: kritisch | Art: Bug | Status: nachgestellt
**Was:** In F2 und F3 kann man kein Bit bauen. Mit 3 Blech und 4 Draht zeigt die Montage nur „Noch kein Rezept gewählt. Drin: 3 Blech, 4 Draht“ und keinen einzigen Knopf.
**Beleg:** Nachgespielt nur mit Tippern, danach 45 Sekunden gewartet: nichts passiert. Ursache: Die Montage startet ohne Rezept (core/werk/kampagne.gd:151). „Bit bauen“ erscheint nur, wenn das Rezept schon „Bit“ ist (ui/werk/werk_bildschirm.gd:2495–2497), „Rezept“ nur ab zwei Rezepten (kurz darüber in `_info_ding`). In F2 und F3 gibt es genau eines. Erst nach F3 kommt mit dem Schaber ein zweites dazu. Dann fand ich „Rezept“, danach „Bit“, danach „Bit bauen“. Die Tests merken es nicht, weil sie `k.bit_bauen()` direkt aufrufen (tests/werk_tests.gd:275).
**Folge für Spieler:** BYTE und die Leiste sagen dauernd „3 Blech + 4 Draht werden in der Montage ein Bit“. Wer das befolgt, steht vor einer stummen Maschine. Das Programmieren in der Werkstatt fehlt zwei Ziele lang. Man kommt zwar von Hand weiter, hält das Spiel aber für kaputt.
**Vorschlag:** Beim Freischalten des Bauplans die Montage auf „Bit“ stellen, wenn sie noch kein Rezept hat. Den Knopf „Bit bauen“ immer zeigen, sobald der Bauplan frei ist. Dazu ein Test, der den Knopf wirklich antippt.
**Aufwand:** S

### F2 | Schwere: kritisch | Art: Bug | Status: nachgestellt
**Was:** BYTE kann nichts wegwerfen oder ablegen. Trägt er in F1 oder F2 die falsche Ware, ist der Spielstand festgefahren.
**Beleg:** Drei Wege nachgestellt. (a) F1 und F2: Wollmaus oder Staubhaufen antippen, 4 Staub in der Hand; Festplatte, Schmelze, Ziehbank, Montage, Vorkommen und (in F1 geprüft) freies Feld und BYTE selbst helfen nicht. (b) F1: Schrott in die Schmelze, später das Blech genommen; keine Maschine und kein Ziel nimmt es (mit Draht genauso). (c) F2: 8 Fuhren Schrott ohne Abholen; die Schmelze ist voll (10 Schrott, 10 Blech), BYTE steht mit 4 Schrott davor und kann kein Blech holen. `tippe()` kennt kein Ablegen auf dem Boden (core/werk/kampagne.gd:523–575). Im Fall (b) blieb die Ware auch nach Speichern und Laden in der Hand.
**Folge für Spieler:** F1 heißt „Staub im Gehäuse“, und auf der Karte liegen Staubhaufen und Wollmäuse mit Augen. Ein Neuling tippt sehr wahrscheinlich darauf. Dann hilft nur Einstellungen → „Neu anfangen“, und das sagt ihm niemand.
**Vorschlag:** Tipp auf BYTE oder ein Knopf „Ablegen“ neben den Händen leert sie. Zusätzlich in F1 und F2 falsche Vorkommen freundlich ablehnen: „Staub brauchen wir gerade nicht.“
**Aufwand:** S

### F3 | Schwere: hoch | Art: Bedienung | Status: nachgestellt
**Was:** In der Übung verschwindet nach „Fertig“ der Start-Knopf. Der Weg, der nach Los aussieht, zählt nicht.
**Beleg:** Nach „Fertig“ bleibt das Bit gewählt; unten stehen nur „Programm“ und „Weiter“. „Start“ kommt erst zurück, wenn man auf ein leeres Feld tippt. Mit „Weiter“ läuft das Bit und bringt 2/2 Kupfer, der Balken ist voll, aber es kommt kein „Geschafft“. Stattdessen steht da „Ziel braucht kein Kupfer mehr“. Mit „Test“ im Editor passiert dasselbe. Gewertet wird nur, wenn `laeuft` gesetzt ist (core/werk/herausforderung.gd, `takt()`), und das macht nur START.
**Folge für Spieler:** Das allererste eigene Programm ist richtig, und das Spiel sagt es nicht. Der wichtigste Aha-Moment geht verloren.
**Vorschlag:** In Übungen nach „Fertig“ die Auswahl aufheben oder sofort starten. „Weiter“ und „Test“ in Übungen auch werten.
**Aufwand:** S

### F4 | Schwere: hoch | Art: Bedienung | Status: nachgestellt
**Was:** Aus einer Schleife kommt man im Editor nicht heraus. Jeder neue Baustein landet darin.
**Beleg:** In LOOPs Übung GEHE ZU, WIEDERHOLE, BAUE AB, GEHE ZU, LEGE AB der Reihe nach getippt: Alle drei letzten Zeilen stehen in der Schleife. Das Bit hängt dann mit „Ich stehe an keinem Vorkommen“. WIEDERHOLE antippen, die gewählte Zeile nochmal antippen und ins Leere tippen halfen nicht (`_einfuegen`, ui/werk/werk_bildschirm.gd:999). Geklappt hat nur: „Fertig“ und das Programm neu öffnen. Laut Code geht auch, die Schleife zuletzt zwischen fertige Zeilen zu setzen.
**Folge für Spieler:** LOOPs Beispiel lässt sich in der natürlichen Reihenfolge nicht nachbauen. Wer noch nie programmiert hat, erkennt die kleine Einrückung nicht als Grund.
**Vorschlag:** Unter jede Schleife eine antippbare Zeile „danach weiter“ oder ein Knopf „Raus aus der Schleife“. Den Block sichtbar mit einer Klammer schließen.
**Aufwand:** M

### F5 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Nach einem Programmfehler hängt auch das verbesserte Programm, weil das Bit die alte Ware behält.
**Beleg:** LEGE AB vergessen: Das Bit steht mit 2 Schrott und „Hände voll“. Danach das richtige Programm gesetzt (GEHE ZU S, BAUE AB, GEHE ZU Schmelze, LEGE AB): sofort wieder „Hände voll“, auch nach 130 weiteren Sekunden bei Tempo 4. `programm_setzen` (core/werk/welt.gd:274) lässt die Hände, wie sie sind.
**Folge für Spieler:** Man macht es richtig und bekommt dieselbe rote Meldung. Ein Anfänger zweifelt an seinem richtigen Programm.
**Vorschlag:** Beim Setzen eines neuen Programms die Hände leeren oder die Ware als Haufen danebenlegen. Sonst zumindest erklären: „Ich trage noch 2 Schrott. Erst ablegen.“ mit einem Knopf dafür.
**Aufwand:** S

### F6 | Schwere: hoch | Art: Balance | Status: nachgestellt
**Was:** F1 bis F4 gehen ganz ohne Bit. Das Spiel führt nie bis zum ersten Programm.
**Beleg:** Nur mit BYTE gespielt: F1 5, F2 18, F3 33, F4 73 Tipper, zusammen 129 Tipper und rund 7 Minuten bei Tempo 1. Gebaute Bits: 0. Es ist mein kürzester gefundener Weg, kein bewiesenes Minimum. Der Pfeil endet nach F2 (ui/werk/werk_bildschirm.gd, `_tipp_ding`) und zeigt mit Blech in der Hand immer zur Festplatte, nie zur Montage.
**Folge für Spieler:** Man erlebt ein Trag-Spiel mit viel Tippen statt eines Programmier-Spiels. Selbst wenn der Knopf aus F1 da ist, zwingt oder lockt nichts zum ersten Bit.
**Vorschlag:** Das erste Bit zum eigenen kleinen Schritt machen („Bau Bit 1“) und den Pfeil bis Montage, „Bit bauen“, Bit und Programm führen. Erst danach die 10 Bleche verlangen.
**Aufwand:** M

### F7 | Schwere: mittel | Art: Text | Status: nachgestellt
**Was:** BYTE rät in F1 und F2 falsch, sobald man vom Weg abkommt.
**Beleg:** Mit 4 Kupfer oder 4 Staub sagt er „Hände voll. Tipp auf die Festplatte!“. Dort heißt es „Ziel will kein Staub“, und BYTE wiederholt denselben Rat (Bild vom Nachspielen). Der Rat prüft in F1 nur die Menge, nicht die Sorte (`byte_sagt`, ui/werk/werk_bildschirm.gd:2306).
**Folge für Spieler:** Man folgt der Hilfe und wird abgewiesen, im Kreis.
**Vorschlag:** Falsche Ware beim Namen nennen und den Ausweg sagen: „Das ist Kupfer. Leg es ab, wir brauchen Schrott.“
**Aufwand:** S

### F8 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Warum BYTE wartet, sieht man nicht.
**Beleg:** An der vollen Schmelze ist der innere Grund „Schmelze H voll – warte“, angezeigt wird weiter „Ab in die Schmelze damit“. Trägt er zu viel zum Ziel, wartet er still mit dem Rest („Ziel braucht kein Schraube mehr“ steht nur intern).
**Folge für Spieler:** BYTE steht herum und wirkt kaputt.
**Vorschlag:** Den Wartegrund in BYTEs Sprechblase zeigen und ein „…“ über ihn setzen, wie bei den Bits.
**Aufwand:** S

### F9 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Beim Programmieren in der Übung ist die Aufgabe weg, und das Ziel ist schwer zu finden.
**Beleg:** Der Text „Bring 2 Kupfer ins Ziel: GEHE ZU, BAUE AB, GEHE ZU, LEGE AB“ verschwindet, sobald man das Bit antippt. Das Ziel ist ein kleiner blauer Kasten am unteren Kartenrand, abgeschnitten und ohne Namen. Die Übungskarte füllt nur einen kleinen Teil des Schirms.
**Folge für Spieler:** Man muss sich die Schritte merken und das Ziel raten.
**Vorschlag:** Aufgabe als eine Zeile über dem Programm stehen lassen, Ziel mit „Ziel“ beschriften, kleine Karten größer zeigen.
**Aufwand:** S

### F10 | Schwere: mittel | Art: Text | Status: nachgestellt
**Was:** Die Karten nach einem Ziel bringen zu viel auf einmal, und die nötigen Wörter bleiben unerklärt.
**Beleg:** Nach F1 stehen dort ein Spruch, zwei Sätze, vier Programmzeilen und sechs Neuheiten, darunter „1 Adressen“. Nach F4 sind es acht Neuheiten. „Adresse“ (wie viele Bits man haben darf), „Takte“ und die Buchstaben S, H, M, D erklärt in den geprüften Texten niemand. LOOPs Karte erklärt Schleifen, obwohl man wegen F1 noch kein Bit hat.
**Folge für Spieler:** Man tippt „Weiter“, ohne zu lesen, und damit auch an der Übung vorbei.
**Vorschlag:** Höchstens zwei Neuheiten zeigen, den Rest in einer Liste. „1 Adresse: Platz für 1 Bit“. Nach F1 die Übung als Hauptknopf anbieten.
**Aufwand:** M

### F11 | Schwere: klein | Art: Text | Status: belegt
**Was:** Kleinigkeiten in Text und Bild.
**Beleg:** „F1 Staub im Gehäuse“ verlangt Schrott. BYTE sagt „Festplatte“, die Meldung sagt „Ziel“. „Ziel will kein Schraube“ und „kein Kupfer mehr“ passen nicht zu jedem Wort. „#U-BYTE“ ist ein interner Name. „BYTE kommt vorbei“, obwohl man ihn die ganze Zeit spielt. „Es fehlt: Schraube. Bau dafür: Presse: 1 Blech.“ klingt, als koste die Presse 1 Blech; sie kostet 4 Blech und 2 Draht. Der Pfeil verdeckt den Haufen, auf den er zeigt.
**Folge für Spieler:** Kleine Stolperer, gerade für Neulinge.
**Vorschlag:** Texte in einem Durchgang glätten, F1 in „Schrott fehlt“ oder ähnlich umbenennen.
**Aufwand:** S

## So habe ich geprüft
Zuerst habe ich nur die fertigen Bilder angesehen und meine Eindrücke notiert, danach Code und Konzept gelesen. Ein eigenes Skript hat das Spiel mit Tippern auf sichtbare Knöpfe und Kartenfelder bedient und die gezeichneten Texte mitgeschrieben. Gespielt wurden Startseite, F1 bis F4 komplett von Hand, die Übungen von BYTE und LOOP sowie typische Fehler: falsche Ware, volle Maschine, LEGE AB vergessen, falsche Reihenfolge, falscher Ort, leeres Programm. Von GATEs Übung habe ich nur den Anfang gesehen. An einer Stelle habe ich BYTEs Hände im Skript geleert, um nach der Sperre weiterzuprüfen; die Zählung stammt aus einem Lauf ohne diesen Eingriff.
Die Fehlerprogramme liefen auf einem Bit in F4, weil es vorher keines gibt. Die Zeiten sind Spielzeit bei Tempo 1 ohne Nachdenken; ein echter Neuling braucht länger. Bei „falsche Reihenfolge“ und „falsches Ziel“ trug das Bit noch Ware vom vorigen Versuch, die eigene Meldung dazu habe ich deshalb nicht gesehen.
Nicht geprüft: echtes Handy, Finger, Vibration, Ton, Ziele ab F5 und echte Testspieler.
