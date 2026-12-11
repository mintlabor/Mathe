# Quelle der Einheit „Flächen- und Körperberechnung“ (Klasse 8 HS)

Alle Stunden dieser Einheit werden aus **einer Quelle je Stunde** erzeugt. So stehen in der Präsentation,
auf der Schülerseite und auf dem PDF-Übungszettel immer **dieselben Aufgaben mit denselben Nummern**.

| Datei | Inhalt |
|---|---|
| `plan.py` | Stundenplan der Einheit (55 Stunden, Abschnitte A–O) → Übersichtsseite mit Kacheln |
| `inhalt_sNN.py` | Alles zu Stunde NN: Folien, Aufgaben, Hilfekarten, Zettel-Texte, Exit-Ticket |
| `bauen.py` | Generator: Präsentation, Schülerseite, Exit-Ticket, PDF-Zettel |
| `seiten.py` | Übersichtsseite, Lernlandkarte, Zettel-Seite |
| `figuren.py` | SVG-Bausteine (Karoraster, Dreiecke in echter Größe zum Messen) |
| `Vorlage_Mathe8.css` | festgelegte Designvorlage der Übungszettel (unverändert aus dem Projekt) |

Erzeugt wird:

```
../stunde-NN/index.html      Präsentation
../schueler/stunde-NN.html   Schülerseite (Aufgaben = Zettel, mit Selbstkontrolle)
../schueler/exit-NN.html     Exit-Ticket
../zettel/stunde-NN.pdf      Übungszettel, 6 Seiten A4
../index.html, ../schueler/index.html, ../zettel/index.html
```

## Neu bauen

```
python3 bauen.py          # alle Stunden + Übersichten
python3 bauen.py 4        # nur Stunde 4 (+ Übersichten)
python3 bauen.py --ohne-pdf
```

Benötigt: Python 3, Playwright (Python) und Google Chrome. Der Generator verteilt freien Platz
auf den Zetteln automatisch auf die Rechenkästchen und meldet, wenn etwas in die Fußzeile ragt.

## Neue Stunde

`inhalt_s08.py` kopieren, Nummer und Inhalte ändern, `python3 bauen.py` ausführen.
Die Kachel in der Übersicht wird dann automatisch farbig.
Buchaufgaben stehen als `[BUCH: Parallelo 8, S. … Nr. __]` und werden von der Lehrkraft ergänzt.
