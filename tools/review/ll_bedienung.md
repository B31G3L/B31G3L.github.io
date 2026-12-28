# Lines & Loads: Bedienung und Texte
## Kurzurteil
Die Grundidee trägt: Alles geht mit einem Finger, ohne Tastatur, und jeder Tipp führt mit wenigen Blättern zum Ziel. Ab etwa fünf Bits wird der Editor aber zur Bremse. Zeilen lassen sich nicht frei einfügen oder verschieben, Tasten sind zu klein, und Eingaben gehen an mehreren Stellen ohne Rückfrage verloren. Die Texte sind witzig, kurz und fast fehlerfrei. Ein Nachschlagewerk für die 27 Bausteine der Palette fehlt.
Note: 5/10 (gute Struktur, aber Datenverlust im Editor, fehlendes Einfügen hinter Schleifen und fast durchweg zu kleine Tasten)

## Gut
- **Keine Tastatur nötig** – Namen, Zahlen, Sorten und Orte kommen aus Auswahlblättern. Eine Bedingung wie „WENN Draht in Kiste Y < 4“ ist in 5 Tippern gebaut (nachgezählt).
- **Nichts außerhalb des Schirms** – In allen gemessenen Zuständen von F1 bis B8 lagen alle Tippflächen auf dem Schirm, bei 1080×2340 und bei 1080×1920. Nur auf der Startseite überlappen sich zwei Roboter leicht (harmlos).
- **Rückgängig und Wiederholen** – 100 Schritte. Auch „Holen“ aus dem Regal und „Diskette lesen“ lassen sich im offenen Editor zurücknehmen.
- **Tippen und Ziehen sauber getrennt** – Ein Tipp zählt erst beim Loslassen, ab 24 Einheiten (etwa 9 dp) gilt es als Ziehen. Zwei Finger lösen im normalen Ablauf keinen Tipp aus, die Bildmitte bleibt beim Zoomen stehen.
- **24 Bits auf einen Blick** – Alle Bits stehen gleichzeitig in der Leiste, mit Gesicht, Nummer und Akku. Man muss nicht blättern.
- **Abreißen ist mild** – Baumaterial und Inhalt bleiben als Haufen liegen (`core/werk/welt.gd:1578`). Startgebäude sind geschützt.
- **Texte mit Charakter** – Fast alle Sätze passen in ihre Felder. Die stichprobenweise verglichenen Zahlen in den Hilfetexten (Kiste 20, Großkiste 4×25, Akku III viermal, Lastbit 16, Brikett 240) stimmen mit `core/werk/regeln.gd` überein.

## Funde
### F1 | Schwere: hoch | Art: Bug | Status: nachgestellt
**Was:** Wird ein Ziel fertig, während der Editor offen ist, schließt das Spiel den Editor und wirft alle Änderungen weg.
**Beleg:** `_ziel_erfuellt()` setzt `editor_bit = null` ohne Übernehmen (`ui/werk/werk_bildschirm.gd:177`). Die Zeit läuft beim Programmieren weiter (`:403`). Im Skript: drei neue Zeilen im Editor, Ziel wird fertig, danach „geschafft“-Karte offen, Editor zu, das Bit hat weiter kein Programm. Dasselbe steht in `_hf_fertig()` (`:3316`).
**Folge für Spieler:** Gerade gut laufende Werkstätten vernichten die Arbeit. Ein langes Programm ist weg, ohne Hinweis und ohne Rückgängig.
**Vorschlag:** Bei offenem Editor die Karte zurückhalten, bis der Editor zu ist. Oder den Entwurf je Bit merken und beim nächsten Öffnen anbieten.
**Aufwand:** S

### F2 | Schwere: hoch | Art: Bedienung | Status: nachgestellt
**Was:** Hinter einer Schleife oder einem WENN kann man nicht weiterschreiben. Es gibt auch kein Verschieben, kein Kopieren und kein Einfügen vor Zeile 1.
**Beleg:** `_einfuegen()` (`ui/werk/werk_bildschirm.gd:999`): Ist die Klammer gewählt, landet Neues in ihr, ist ein Kind gewählt, dahinter in derselben Klammer. Das Abwählen einer Zeile gibt es nicht; ein zweiter Tipp und ein Tipp ins Leere ändern nichts. Tippt man das LOOP-Beispiel der Reihe nach ein, stehen GEHE ZU Schmelze und LEGE AB in der Schleife, und das Bit bleibt nach 11 Takten stehen: „Ich stehe an keinem Vorkommen“. Das Konzept sieht Lücken antippen, Griff und Kopieren vor (`docs/werk/04_bildschirme.md`, 2.6).
**Folge für Spieler:** Schon das zweite Lehrprogramm lässt sich nicht von oben nach unten bauen. Auswege sind Fertig und neu öffnen, oder erst die Zeilen danach schreiben. Umbauen heißt löschen und neu tippen.
**Vorschlag:** Nach jeder Klammer eine Fußzeile „Ende“ zeigen, die man wählen kann, und oben eine Lücke vor Zeile 1. Dazu die Tasten „Hoch“, „Runter“ und „Kopieren“ für die gewählte Zeile.
**Aufwand:** M

### F3 | Schwere: hoch | Art: Bedienung | Status: nachgestellt
**Was:** Fast alle Tasten im Editor und in der Bit-Leiste sind deutlich kleiner als 44 dp.
**Beleg:** Kleinstes Maß je Tastenart (1 dp = 2,62 Einheiten): Programmzeile 21 dp, Rück/Vor/Regal 26 dp, Reiter 27 dp, Zeilentasten und Palette 29 dp, Bit-Leiste ab 5 Bits 30 dp, Zeigen/Bit öffnen im Engpass 31 dp, Zoom 35 dp, Programm/Anhalten/Abreißen 37 dp, untere Editor-Reihe 38 dp. Sortenliste ab B6: 34 dp, bei 1080×1920 nur 26 dp. Bei 80er-Feldern ist ein Kartenfeld 31 dp groß, in der ganzen Karte im Bild `c5_editor.png` etwa 17 dp. `Löschen` sitzt direkt neben `Bedingung` und `Ort` mit 4 dp Abstand.
**Folge für Spieler:** Danebentippen ist beim Programmieren die Regel. Eine falsche Zeile oder „Löschen“ statt „Ort“ kostet jedes Mal Zeit.
**Vorschlag:** Auf 1080×2340 sind im Editor über 1000 Einheiten für die Karte frei. Die Karte im Editor kleiner machen und Zeilen und Tasten auf mindestens 110 bis 116 Einheiten erhöhen. Bit-Leiste ab 13 Bits wischbar oder dreireihig. „Löschen“ ans andere Ende der Reihe.
**Aufwand:** M

### F4 | Schwere: hoch | Art: Bedienung | Status: nachgestellt
**Was:** „Abbrechen“ und die Zurück-Taste werfen Änderungen im Editor ohne Rückfrage weg. Nach einem „Test“ bricht „Abbrechen“ dagegen gar nichts ab.
**Beleg:** `zurueck_taste()` ruft im Editor `abbrechen` auf (`ui/werk/werk_bildschirm.gd:288`), der Verlauf wird beim nächsten Öffnen geleert. „Test“ und „Schritt“ setzen das neue Programm sofort auf das Bit (`_test_starten`, `:902`). Im Skript: altes Programm 5 Zeilen, Test mit 1 Zeile, Abbrechen, das Bit behält die 1 Zeile.
**Folge für Spieler:** Eine Wischgeste am Rand löscht lange Arbeit. Wer nur ausprobiert und abbricht, verliert sein altes, laufendes Programm.
**Vorschlag:** Beim Öffnen den alten Stand merken und bei „Abbrechen“ zurückspielen. Bei Änderungen kurz fragen: „Übernehmen“, „Verwerfen“, „Weiter bearbeiten“.
**Aufwand:** S

### F5 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** „Beispiel → Bit 1“ auf der Besuchskarte ersetzt das Programm von Bit 1 ohne Warnung.
**Beleg:** `besuch_beispiel` ruft direkt `programm_setzen` auf (`ui/werk/werk_bildschirm.gd:775`), immer für das erste Bit. Im Skript wurde ein Programm mit 9 Zeilen durch das Beispiel mit 8 Zeilen ersetzt. Zurückholen geht nicht. Der Knopf erscheint bei sieben der acht Besuche und liegt gleich groß neben „Übung“ und „Weiter“.
**Folge für Spieler:** Neugier zerstört ein laufendes Bit, oft das älteste und wichtigste.
**Vorschlag:** Ein Bit ohne Programm nehmen. Gibt es keins, das Beispiel ins Regal legen oder nachfragen: „Ersetzt das Programm von Bit 1“.
**Aufwand:** S

### F6 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Ein gewähltes Bit oder Gebäude kann man nicht schließen. Die Zurück-Taste öffnet stattdessen das Pause-Menü.
**Beleg:** Die Aktion „zu“ gibt es im Code, aber kein Knopf benutzt sie. „Bauen“ und „Engpass“ zeigt nur das BYTE-Blatt ohne Auswahl. Dorthin kommt man nur mit einem Tipp auf ein leeres Feld, und der schickt BYTE dorthin und bricht seinen Auftrag ab (nachgestellt: Abbau mit 4 Zeilen wurde zu „gehe, stopp“). Auch in den Modi Bauen, Zone und Engpass öffnet Zurück das Menü, der Modus bleibt an. Auf der Besuchskarte tut Zurück nichts.
**Folge für Spieler:** Wer nach dem Blick auf ein Bit bauen will, stört jedes Mal BYTE. Zurück verhält sich anders als auf dem Handy üblich.
**Vorschlag:** Schließen-Taste ins Infofeld, zweiter Tipp auf dasselbe Bit wählt ab. Reihenfolge für Zurück: Modus beenden, Auswahl schließen, dann erst Menü. Auf Karten „Weiter“ auslösen.
**Aufwand:** S

### F7 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Ein Programm auf andere Bits zu übertragen ist mühsam und bis F8 gar nicht möglich.
**Beleg:** Das Regal kommt erst mit F8, davor gibt es bis zu 7 Bits. Danach gezählt: 6 Tipper zum Ablegen, dann 6 Tipper je Bit (Bit, Programm, Regal, Holen, Name, Fertig). Für vier weitere Bits sind das 30 Tipper, für 23 weitere rechnerisch 144. Wer das Programm im Regal ändert, muss alles wiederholen. Erst eigene Bausteine (nach D4) ändern alle Bits auf einmal. Ähnlich zäh: „Warte“ von 10 auf 100 braucht 18 Tipper, jede Kiste 3 Tipper, weil der Baumodus nach jedem Platz endet.
**Folge für Spieler:** In der Mitte des Spiels besteht viel Zeit aus Wiederholung statt aus Tüfteln.
**Vorschlag:** „Übernehmen von …“ schon ab dem zweiten Bit, im Regal „Auf mehrere Bits spielen“ mit Antippen in der Leiste. Plus und Minus bei langem Druck schneller laufen lassen. Baumodus anlassen, bis man abbricht.
**Aufwand:** M

### F8 | Schwere: mittel | Art: Bug | Status: nachgestellt
**Was:** Bei WENN mit „Anzahl in …“ und einem UND fehlt die Taste „Sonst“.
**Beleg:** `_zeilen_knoepfe()` liefert 13 Tasten, `_editor()` zeichnet höchstens 12 (`ui/werk/werk_bildschirm.gd:2825`). Ab D2, sobald Werte frei sind, fällt „Sonst“ als letzte weg. „Halt“ fehlt dann ebenfalls. Der vorhandene Test prüft nur den frisch eingefügten Baustein und merkt das nicht.
**Folge für Spieler:** SONST scheint bei genau den Programmen nicht zu gehen, die es am meisten brauchen. Der Umweg ist, SONST vor der Bedingung einzuschalten.
**Vorschlag:** „Sonst“, „Halt“ und „Löschen“ fest anordnen und seltene Tasten hinter „Mehr …“ legen. Den Test um UND mit Anzahl erweitern.
**Aufwand:** S

### F9 | Schwere: mittel | Art: Bedienung | Status: belegt
**Was:** Erklärungen gibt es genau einmal. Danach kann man nichts mehr nachlesen.
**Beleg:** Die Kurztexte aus `NEU_TEXT` und die Beispiele der Lehrer stehen nur auf der Besuchskarte. Die Seite „Roboter“ zeigt später nur den Spruch und die erste Textzeile (`_roboter_seite`). Die Übungen fehlen in der Liste der Herausforderungen. Die Anleitung hat 7 Punkte und nennt weder Regal, Zettel, Zonen, Haltepunkt noch Engpass.
**Folge für Spieler:** Wer nach drei Tagen wiederkommt, weiß nicht mehr, was GIB ZURÜCK, RAUS oder HALT tun.
**Vorschlag:** Langer Druck auf eine Palettentaste zeigt den vorhandenen Kurztext. Auf der Seite „Roboter“ den ganzen Besuch mit Beispiel und Übung wieder öffnen.
**Aufwand:** M

### F10 | Schwere: mittel | Art: Bedienung | Status: nachgestellt
**Was:** Die Kamera springt zur falschen Zeit und folgt zur richtigen Zeit nicht.
**Beleg:** Jeder Tipp auf die Karte schaltet das Folgen wieder ein (`folgen = true` in `_tippen`). Beim Ziehen einer Zone wanderte das Bild nach der ersten Ecke (20, 20) von selbst zurück Richtung BYTE, Bildmitte danach (18, 14). Umgekehrt: Nach dem Ziehen ein Bit in der Leiste gewählt, und das Bild blieb stehen, obwohl das Bit 14 Felder weiter oben war.
**Folge für Spieler:** Zonen und Blaupausen in entfernten Ecken sind ein Kampf mit der Kamera. Ein Bit aus der Leiste zu finden dauert.
**Vorschlag:** Beim Tippen in Auswahlmodi `folgen` nicht ändern. Beim Wählen in der Leiste zum Bit fahren.
**Aufwand:** S

### F11 | Schwere: mittel | Art: Text | Status: nachgestellt
**Was:** Einige Texte sind zu klein oder laufen ineinander.
**Beleg:** Im Rezeptblatt der Montage schrumpfen die Zutaten ab D7 auf 18 Einheiten (6,9 sp). „1 Magnetkopf + 1 Motor + 1 Steuerplatine + 2 Stecker“ ragt auch dann noch aus seiner Taste in die Nachbarn. Beim Frontmodul läuft der Text bis x = 1084, also über den Rand. Im Engpass-Blatt liegt der Grund unter den Tasten: „Bit 2, Bit 1, Bit 4 warten hier · Formbank F hat noch kein Teil“ endet bei x = 786, die Tasten beginnen bei 594. Lange Bedingungen fallen auf 22 Einheiten (8,4 sp). Unter 11 sp liegen auch der Zustand in der Bit-Leiste (9,9 sp) und alle Untertexte (10,3 bis 10,7 sp).
**Folge für Spieler:** Rezepte und Engpassgründe sind am Handy schlecht oder gar nicht lesbar.
**Vorschlag:** Im Rezeptblatt Warenbilder mit Zahl statt Text, die Funktion `_waren_reihe` gibt es schon. Engpassgrund in eine eigene Zeile. Untergrenze 30 Einheiten, sonst umbrechen.
**Aufwand:** M

### F12 | Schwere: klein | Art: Text | Status: belegt
**Was:** Gleiche Dinge heißen verschieden, und einige Sätze sind grammatisch falsch.
**Beleg:** „Laufwerke“ (Menü) gegen „ABSCHNITTE“ (Titel desselben Blatts) und „eine Kiste für alle Abschnitte“. „Vorkommen“, „Ader“ und „Haufen“ für dasselbe, wobei „Haufen“ auch abgelegte Ware ist. SENDE und WARTE AUF heißen mal Signal, mal Glocke. Palette „REZEPT“ gegen Zeile „STELLE … auf“, „GIB PROGR.“ gegen „GIB PROGRAMM“. Zeilentexte: „GEHE ZU nächste Ladeplatz“, „nächste Kristallofen“, „nächste Ätzbad“, „nächste Ziel“. Meldungen nach dem Muster „nimmt kein %s“ ergeben „nimmt kein Schraube“. Titel der Auswahlblätter und Einträge wie „ABLEGEN …“ sind noch durchgehend groß, die Tasten daneben normal.
**Folge für Spieler:** Man sucht nach Unterschieden, die es nicht gibt. Die Sprache wirkt an diesen Stellen unfertig.
**Vorschlag:** Eine Wortliste festlegen (Laufwerk, Ader, Glocke) und überall anwenden. „NÄCHSTE:“ vor die Art setzen („GEHE ZU nächste: Ladeplatz“) oder das Geschlecht je Gebäude hinterlegen. „nimmt keine Ware: Schraube“. Blatt-Titel durch `schreib()` schicken.
**Aufwand:** S

### F13 | Schwere: klein | Art: Text | Status: belegt
**Was:** Drei Hilfetexte stimmen nicht mit dem Spiel überein.
**Beleg:** Farbhilfe: „T tun, S steuern, W wissen“. Kein Baustein bekommt je ein W, dafür kommen D, E und B vor und werden nicht erklärt. Anleitung 2: „Antippen zeigt das Rezept“, der Tipp schickt aber auch BYTE los, der dort ablegt oder alles herausnimmt (`tippe()` in `core/werk/kampagne.gd`). „Wirklich alles löschen?“ löscht den Fortschritt der Herausforderungen nicht (nachgestellt).
**Folge für Spieler:** Die Farbhilfe hilft gerade denen nicht, die sie brauchen. Nur Nachsehen verändert die Werkstatt.
**Vorschlag:** Text auf „T tun, S steuern, D Daten, E eigene, B Bits“ ändern. Ersten Tipp auf Maschinen nur zeigen lassen, mit den Tasten „Nehmen“ und „Ablegen“. Beim Löschen genau sagen, was bleibt.
**Aufwand:** S

### F14 | Schwere: klein | Art: Bedienung | Status: nachgestellt
**Was:** Weitere Tasten sind schwach gesichert oder haben Nebenwirkungen.
**Beleg:** „Neu anfangen“ fragt nach, aber die Bestätigung liegt auf genau derselben Stelle: Ein Doppeltipp löscht den Stand. Abreißen wirkt mit einem Tipp, ebenso laut Code „Zonen löschen“ (alle vier) und „Wegwerfen“ im Regal. „Fertig“ ohne Änderung startet das Programm neu und weckt ein angehaltenes Bit. Ein neuer eigener Baustein, den man mit Zurück verlässt, bleibt leer in der Liste; Löschen oder Umbenennen gibt es nicht.
**Folge für Spieler:** Selten, aber ärgerlich. Beim Neuanfang ist der ganze Stand weg.
**Vorschlag:** Bestätigung an anderer Stelle mit „Behalten“ daneben. Nach Abreißen, Wegwerfen und Zonen löschen kurz „Rückgängig“ anbieten. „Fertig“ nur bei Änderungen neu starten.
**Aufwand:** S

## So habe ich geprüft
Code der Oberfläche und der Texte gelesen, dazu eigene Skripte ohne Fenster gegen das echte Spiel laufen lassen. Ein Skript hat vor jedem der 32 Ziele die wichtigsten Zustände gezeichnet (Werkstatt, Infofelder, Editor mit fast jedem Baustein und jeder Bedingungsart, Auswahlblätter, Menü, Besuche) und danach alle 11 Herausforderungen und 8 Übungen. Es hat Tippflächen, Schriftgrößen, Ränder und Überlappungen gemessen, bei 1080×2340 und 1080×1920. Für die Messung habe ich lange Namen eingesetzt. Zwei weitere Skripte haben Handgriffe mit Touch-Ereignissen nachgestellt, Tipper gezählt und Tasten auf Nebenwirkungen geprüft. Freischaltungen und das fertige Ziel in F1 habe ich dafür gesetzt, nicht erspielt. Einige fertige Bilder habe ich angesehen.
Nicht geprüft: echtes Handy, Systemleisten und Kamera-Aussparung, Fühlbarkeit der Vibration, Zwischenablage der Diskette, der Einstieg F1 bis F4 im Ablauf. Verdacht ohne Fund: Der Schrift fehlen Zeichen wie ▤, ⧗, ϟ, ◆, ⌂, ★ und →. Am PC springt eine Systemschrift ein, am Handy sollte man das einmal ansehen.
