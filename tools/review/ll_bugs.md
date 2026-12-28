# Lines & Loads: Fehlersuche
## Kurzurteil
Die Bedienoberfläche hält viel aus: rund 16.000 zufällige Tipps brachten nur eine einzige Art Skriptfehler. Die schweren Fehler stecken in Abläufen, die jeder Spieler trifft. BYTE kann sich in der ersten Minute mit Staub festfahren, und nach jedem Neustart der App bleiben einfache Programme rot stehen. Dazu kommen Lagen, aus denen ein Bit nicht mehr herauskommt, und verlorene Arbeit im Editor.
Note: 5/10 (Oberfläche und Rechenkern stabil, aber zwei Fehler treffen fast jeden Spieler)

## Gut
- **Robuste Knöpfe** – Zwei Zufallsläufe (70 Startstände über alle vier Abschnitte, zusammen knapp 16.000 Eingaben) endeten ohne Absturz und ohne Sackgasse. Der einzige Skriptfehler ist F9.
- **Rückgängig und Wiederholen stimmen** – 60 Sitzungen mit bis zu 25 zufälligen Änderungen: alles zurück und wieder vor ergab jedes Mal genau den alten und den neuen Stand.
- **Endlosschleifen bremsen das Spiel nicht** – Eine leere SOLANGE-Schleife läuft 500 Takte in 94 ms (am PC). Die Denkgrenze je Takt greift. Bausteine, die sich als Zeile immer wieder selbst rufen, sind im Code auf 8 Ebenen begrenzt.
- **Lager, Maschinen und Ziele werden vollständig gespeichert** – Beim Vergleich vor und nach dem Laden waren alle Dinge, Zettel und Zonen gleich. Es fehlt nur die laufende Programmstelle der Bits (F2).
- **Kaputte Disketten-Codes werden meist sauber abgelehnt** – Leerer, gekürzter und verfälschter Text gibt „Das ist kein Disketten-Code“. Lücken stehen in F13.

## Funde
### F1 | Schwere: kritisch | Art: Bug | Status: nachgestellt
**Was:** In F1 und F2 kann BYTE Staub aufheben, den es nirgends wieder loswird. Danach geht nichts mehr.
**Beleg:** Neues Spiel, Tipp auf den Staubhaufen oben (Feld 10,1): BYTE trägt 4 Staub. Festplatte, Schmelze, Ziehbank und Montage lehnen ab, neue Ware lehnt BYTE ab („BYTE trägt schon Staub“). Eine Kiste gibt es erst nach F2, Bits, die helfen könnten, gibt es am Anfang nicht, und einen Knopf zum Fallenlassen gibt es nicht (`core/werk/kampagne.gd:523`, `tippe`). BYTE sagt dazu auch noch: „Hände voll. Tipp auf die Festplatte!“ (`ui/werk/werk_bildschirm.gd:2315`). Dasselbe mit Kupfer: Nach etwa 15 Stück ist die Ziehbank voll, und BYTE bleibt auf dem Rest sitzen.
**Folge für Spieler:** Ein neugieriger Tipp in der ersten Minute beendet das Spiel. Es hilft nur „Neu anfangen“, und das sagt niemand.
**Vorschlag:** Knopf „Ablegen“ bei BYTE: Die Ware landet als Haufen auf dem Feld daneben. Bis dahin Staub sperren, solange ihn nichts annimmt.
**Aufwand:** S

### F2 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Nach dem Laden beginnt jedes Bit sein Programm von oben, behält aber die Ware in den Händen. Bei einfachen Programmen führt das zu „Hände voll“ und das Bit bleibt rot stehen.
**Beleg:** Kleine Fabrik mit drei Bits, darunter die Beispiele von LOOP und GATE aus dem Spiel. An 60 Stellen gespeichert, geladen und weiterlaufen lassen: In 59 von 60 Fällen war danach mindestens ein Bit rot, ohne Laden in keinem. Beim Wechsel Abschnitt 1 → 2 → 1 waren es 22 von 30. Ursache: `stack` und `aktion` werden nicht gespeichert (`core/werk/kampagne.gd:693`, `BIT_OHNE`), `_welt_laden` ruft `programm_setzen`. Das Konzept verspricht das Gegenteil (`docs/werk/01_sprache.md:181`: „läuft alles genau an der Stelle weiter“).
**Folge für Spieler:** Wird die App beendet, steht die Fabrik beim nächsten Start. Der Knopf „Anhalten“ hilft nicht, das Bit wird sofort wieder rot. Man muss jedes Programm umbauen, damit es zuerst ablegt.
**Vorschlag:** Programmstelle und laufende Aktion mitspeichern. Schnelle Zwischenlösung: Wer beim Laden etwas trägt, überspringt BAUE AB und NIMM bis zum ersten LEGE AB.
**Aufwand:** M

### F3 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Wer eine laufende Herausforderung mit dem Knopf SCHRITT zu Ende bringt, landet in einer Sackgasse.
**Beleg:** Aufgabe #01, START, Bit öffnen, SCHRITT bis zur Lösung. `_schritt` ruft immer `_ziel_erfuellt` statt `_hf_fertig` (`ui/werk/werk_bildschirm.gd`, `_schritt`). Die Besuchskarte bricht mit einem Skriptfehler ab (`werk_bildschirm.gd:1586`, „satz“ fehlt), bevor ihre Knöpfe gezeichnet sind. Danach gibt es null antippbare Knöpfe, die Zurück-Taste tut nichts, die Lösung ist nicht eingetragen.
**Folge für Spieler:** Der Bildschirm reagiert nicht mehr. Nur das Beenden der App hilft, und die Lösung ist weg.
**Vorschlag:** In `_schritt` wie in `_process` nach Herausforderung und Kampagne unterscheiden. Zurück-Taste soll Besuch und Ergebniskarte schließen.
**Aufwand:** S

### F4 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Ein Bit mit leerem Akku ist lange Zeit für immer verloren.
**Beleg:** Nach F4 braucht ein Bit Strom. Ein altes Programm ohne LADE AUF lief 600 Takte, dann stand das Bit mit Akku 0 neun Felder vor dem Notstrom. Umprogrammieren auf „Gehe zu Notstrom, lade auf“ half auch nach 2.000 Takten nicht, ein Tipp mit BYTE auch nicht. Bits lassen sich nicht abreißen, ihre Adresse bleibt belegt. Die Rettung LADE BIT kommt erst in Abschnitt 4. Das Konzept sagt: „BYTE kann es mit einem Tipp zum nächsten Ladeplatz tragen“ (`docs/werk/02_wirtschaft_kampagne.md:267`); das fehlt im Spiel.
**Folge für Spieler:** Wer nach F4 nicht schnell umbaut, verliert seine Bits samt Adressen und muss den Rest von Hand tragen.
**Vorschlag:** Tipp auf ein leeres Bit: BYTE trägt es zum nächsten Ladeplatz. Alternativ lädt ein leeres Bit im Stehen ganz langsam.
**Aufwand:** M

### F5 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Ein erfülltes Ziel schließt den offenen Editor und wirft alle Änderungen weg.
**Beleg:** Die Zeit läuft im Editor weiter. Editor mit 4 Zeilen offen, BYTE liefert das letzte Blech: Der Besuch kommt, der Editor ist zu, das Bit hat weiter sein altes Programm mit 2 Zeilen (`ui/werk/werk_bildschirm.gd`, `_ziel_erfuellt` setzt `editor_bit = null`). Auch ohne Ziel geht Arbeit verloren: Die Zurück-Taste verwirft ohne Frage, und der Editor-Stand wird beim Beenden der App nicht gespeichert.
**Folge für Spieler:** Ein langes Programm verschwindet mitten im Bauen, gerade im schönsten Moment.
**Vorschlag:** Besuch erst zeigen, wenn der Editor zu ist. Den Editor-Stand als Entwurf je Bit mitspeichern.
**Aufwand:** S

### F6 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** „Schaber ab“ legt das Werkzeug unter das stehende Bit statt daneben. Das Bit sitzt dann fest. Ähnlich geht es, wenn man auf ein Feld baut, zu dem ein Bit gerade läuft.
**Beleg:** `werkzeug_ausbauen` prüft zuerst das eigene Feld (`core/werk/kampagne.gd`, `[Vector2i.ZERO] + RICHTUNGEN`). Danach meldet das Bit „Kein Weg zu S.1“. BYTE kommt nicht an den Haufen, denn ein Tipp auf das Feld wählt immer das Bit. Beim Bauen prüft `passt` nur, wo Bits gerade stehen, nicht wohin sie laufen (`core/werk/welt.gd`, `passt`): Bit und BYTE landen im Bauplatz mit „Kein Weg zu Feld“. BYTE befreit man durch Abreißen, beim Bit wählt der Tipp wieder nur das Bit.
**Folge für Spieler:** Bit und Schaber sind blockiert. Retten kann höchstens ein zweites Bit mit einem passenden Programm.
**Vorschlag:** Eigenes Feld aus der Liste nehmen, laufende Ziele in `passt` mitprüfen. Wer auf einem belegten Feld steht, darf immer aufs Nachbarfeld.
**Aufwand:** S

### F7 | Schwere: hoch | Art: Technik | Status: nachgestellt
**Was:** Ist der Spielstand nicht lesbar, beginnt das Spiel still von vorn und überschreibt die alte Datei.
**Beleg:** Datei auf die halbe Länge gekürzt, Spiel gestartet: Ziel 0. Nach dem ersten Wechsel in den Hintergrund lag der neue leere Stand auf der Platte, eine Sicherungskopie gibt es nicht (`core/werk/kampagne.gd`, `laden` gibt null zurück, `_ready` startet neu). Dasselbe bei einer unbekannten Versionsnummer oder einem fehlenden Feld. Außerdem prüft `speichern` nicht, ob das Schreiben geklappt hat, bevor die alte Datei ersetzt wird (am Code belegt).
**Folge für Spieler:** Selten, aber dann sind viele Stunden Kampagne weg, ohne Meldung.
**Vorschlag:** Letzten guten Stand als zweite Datei behalten und beim Laden darauf zurückfallen. Unlesbare Dateien umbenennen statt überschreiben.
**Aufwand:** S

### F8 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Ein fertig gewordener Bauplatz bleibt ausgewählt und lässt sich noch „abreißen“. Das verdoppelt Material und beschädigt das neue Gebäude.
**Beleg:** Bauplatz Kiste antippen, BYTE liefert 2 Blech, die Kiste steht. Das Infofeld zeigt weiter den Bauplatz mit Knopf „Abreißen“. Danach liegt ein Haufen mit 2 Blech auf demselben Feld wie die Kiste, und der Name der Kiste ist aus der Namensliste gelöscht. Programme mit diesem Namen finden sie also nicht mehr.
**Folge für Spieler:** Ein Geister-Gebäude auf der Karte, rote Bits und kostenloses Material.
**Vorschlag:** Auswahl auf das neue Gebäude umsetzen. `abriss` nur ausführen, wenn das Ding noch auf der Karte steht.
**Aufwand:** S

### F9 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** GEHE ZU ohne Ort gibt keine rote Meldung, sondern in jedem Takt Skriptfehler.
**Beleg:** Baustein GEHE ZU einfügen, Ortswahl abbrechen, FERTIG. `st.ort.has(…)` läuft auf null (`core/werk/welt.gd:1094`). In 5 Takten 53 Skriptfehler, im Zufallslauf über 1.500. Das Bit zeigt „arbeitet“ und bewegt sich nicht.
**Folge für Spieler:** Ein typischer Anfängerfehler, und das Spiel sagt nicht, was fehlt.
**Vorschlag:** Fehlenden Ort abfangen und rot melden: „Zeile 1: Wohin? Es fehlt der Ort.“ FERTIG könnte leere Lücken gleich markieren.
**Aufwand:** S

### F10 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** ABBRECHEN nach TEST stellt das alte Programm nicht wieder her.
**Beleg:** Programm mit 4 Zeilen, zwei gelöscht, TEST, ABBRECHEN: Das Bit behält die 2 Zeilen. `_test_starten` überschreibt das echte Programm, `_editor_zu(false)` holt es nicht zurück. SCHRITT benutzt denselben Weg.
**Folge für Spieler:** Wer nur etwas ausprobiert, verliert sein funktionierendes Programm.
**Vorschlag:** Beim Öffnen des Editors das alte Programm merken und bei ABBRECHEN wieder einsetzen.
**Aufwand:** S

### F11 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Wer an einem Gebäude wartet, das abgerissen wird, wartet ewig weiter.
**Beleg:** Bit steht mit 2 Schrott vor voller Kiste A, Kiste abgerissen: Nach 500 Takten steht dort noch immer „A voll – warte“ (`core/werk/welt.gd`, `entferne` löscht den Merk-Ort, aber nicht die laufende Aktion).
**Folge für Spieler:** Das Bit nennt ein Gebäude, das es nicht mehr gibt. Erst ein neu gesetztes Programm löst das.
**Vorschlag:** In `entferne` laufende Aktionen auf dieses Ding beenden und rot melden: „A gibt es nicht mehr“.
**Aufwand:** S

### F12 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** In Herausforderungen gehen ungelöste Programme verloren, und die Wertung lässt sich austricksen.
**Beleg:** Programm in #02 geschrieben, LISTE, wieder geöffnet: leer. Gespeichert wird nur eine gelöste Aufgabe. Wertung: #01 mit zwei Bits gestartet und kurz vor Schluss ein Programm geleert. Ergebnis: 21 Takte mit „1 Bit“, 5 Bausteine. Mit wirklich nur einem Bit sind es 32 Takte. Gezählt wird erst am Ende (`core/werk/herausforderung.gd`, `wertung`).
**Folge für Spieler:** Wer kurz in die Werkstatt schaut, fängt neu an. Für spätere Ranglisten wären die Zahlen unbrauchbar.
**Vorschlag:** Programme bei jedem FERTIG mitspeichern. Wertung mit den Programmen vom START rechnen, Änderungen im Lauf sperren oder den Lauf abbrechen.
**Aufwand:** S

### F13 | Schwere: klein | Art: Technik | Status: nachgestellt
**Was:** Eigene Bausteine und Disketten können das Spiel ausbremsen oder Fehler auslösen.
**Beleg:** Zwei Bausteine dürfen sich gegenseitig als Wert aufrufen, der Editor bietet das an. Mit 4 Aufrufen je Baustein dauert ein einziger Takt am PC 590 ms, mit jedem weiteren ein Vielfaches (`core/werk/welt.gd`, `_ruf_wert`: Grenze 200 gilt je Aufruf, nicht insgesamt). Eigens gebaute, formal gültige Codes mit unbekanntem Vergleichszeichen, Eingängen „null“ oder einem Wert statt Prozentzahl kommen durch die Prüfung und erzeugen Skriptfehler (`core/werk/programm.gd`, `_gueltig`).
**Folge für Spieler:** Selten. Ein fremder Code kann aber ein Bit still lahmlegen.
**Vorschlag:** Ein gemeinsames Schrittbudget je Takt. In der Prüfung Vergleichszeichen, Eingänge und Zahlenfelder genau festlegen.
**Aufwand:** S

### F14 | Schwere: klein | Art: Bug | Status: nachgestellt
**Was:** Kleinkram rund um Neuanfang, Besuche, Montage und Zurück-Taste.
**Beleg:** „Neu anfangen“ fragt „Wirklich alles löschen?“, lässt aber die gelösten Herausforderungen und einen gewählten Bauplatz-Modus stehen. Wird die App während eines Besuchs beendet, kommt er nicht wieder, samt NEU-Liste und Beispiel. Ist die Montage ringsum zugebaut, verschwinden 3 Blech und 4 Draht ohne Bit und ohne Meldung. Der Dauerauftrag gibt einem Bit mit 24 Zeilen auch ein Programm mit 60 Zeilen. Beim Bauen öffnet die Zurück-Taste die Pause, statt das Bauen abzubrechen.
**Folge für Spieler:** Kleine Irritationen und einzelne verpasste Erklärungen.
**Vorschlag:** Beim Neuanfang alles zurücksetzen, Besuch mitspeichern, Montage erst mit freiem Feld starten, Speichergrenze überall gleich prüfen, Zurück-Taste zuerst den Modus beenden lassen.
**Aufwand:** M

## So habe ich geprüft
Quelltext von Logik und Bildschirm gelesen und Verdachtsfälle mit eigenen Skripten nachgestellt, ohne Fenster und mit eigenem Spielstand-Ordner. Gelaufen sind: 60 Speicherpunkte je mit und ohne Strom, 30 Abschnittswechsel, sechs Arten defekter Dateien, zwei Zufallsläufe mit festen Saaten über die echten Knöpfe, 60 Rückgängig-Sitzungen, kaputte und absichtlich falsche Disketten-Codes. Manche Lagen habe ich direkt hergestellt (zum Beispiel Ware in den Händen oder fast erfüllte Ziele), statt sie von Anfang an zu erspielen. Der Musik-Schalter wurde im Zufallslauf mitgetippt und brachte keinen Fehler; gehört habe ich nichts.
Nicht geprüft: Verhalten auf einem echten Handy (Beenden durch das System, Zurück-Geste, voller Speicher, Tempo), sehr lange Läufe über Stunden, Spielstände älterer Fassungen und Blaupausen im Detail. Die Zeitangaben stammen vom PC.
