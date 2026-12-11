"""Stundenplan der Einheit (55 Stunden). Freigegeben vom Lehrer am 11.12.2026.
Fertige Stunden haben eine Datei inhalt_sNN.py – dann wird die Kachel farbig und verlinkt."""

ABSCHNITTE = [
  ("A · Rechteck und Quadrat", "Wiederholung: Umfang und Flächeninhalt · Flächeneinheiten umrechnen · Sachaufgaben in Teilaufgaben", "Parallelo 8, S. 126–127", [
    (1, "Zaun oder Boden?", "Umfang und Flächeninhalt unterscheiden"),
    (2, "Wie viele Hektar?", "Flächeneinheiten umrechnen"),
    (3, "Reicht das Geld?", "Sachaufgaben in Teilaufgaben lösen"),
  ]),
  ("B · Das Dreieck", "Flächeninhalt und Umfang · Formel anschaulich begründen · Höhe zeichnerisch bestimmen · Problemfrage in Gruppen", "Parallelo 8, S. 128–130", [
    (4, "Der Giebel", "Flächeninhalt des Dreiecks"),
    (5, "Wo ist die Höhe?", "Höhe einzeichnen und messen"),
    (6, "Zaun für die Schafweide", "Umfang des Dreiecks"),
    (7, "Wimpel für das Schulfest", "Anwendungen und rückwärts rechnen"),
    (8, "Gleiche Fläche – gleiches Dreieck?", "Problemfrage, Gruppenarbeit, Präsentation"),
  ]),
  ("C · Das Parallelogramm", "Flächeninhalt durch Schneiden und Legen · Haus der Vierecke · Formen in der Umwelt", "Parallelo 8, S. 131–133 und S. 44", [
    (9, "Parallelogramm: Schneiden und Legen", "Partnerarbeit mit Schere und Papier"),
    (10, "Parallelogramm berechnen", "Flächeninhalt und Umfang"),
    (11, "Das Haus der Vierecke", "Vierecke nach Eigenschaften ordnen · Formen in der Umwelt"),
    (12, "Parallelogramm anwenden", "Anwendungsaufgaben"),
  ]),
  ("D · Zusammengesetzte Flächen", "Strategien: Zerlegen und Ergänzen · Flächen schätzen (Deutschlandkarte) · Präsentation", "Parallelo 8, S. 139–143", [
    (13, "Zerlegen oder ergänzen?", "Strategien für zusammengesetzte Flächen"),
    (14, "Flächen geschickt zerteilen", "Übungsaufgaben"),
    (15, "Wie groß ist Deutschland?", "Fläche schätzen mit der Karte (Partnerarbeit)"),
    (16, "Wir stellen vor", "Präsentation der Ergebnisse"),
  ]),
  ("E · Das Trapez", "Problemaufgabe in Gruppen · Formel A = (a + c)/2 · h · Übungs- und Anwendungsaufgaben", "Parallelo 8, S. 136–138", [
    (17, "Trapez: Die Problemaufgabe", "Partner- und Gruppenarbeit"),
    (18, "Die Trapezformel", "Präsentation und Sicherung"),
    (19, "Trapez üben", "Übungsaufgaben"),
    (20, "Trapez anwenden", "Anwendungsaufgaben"),
  ]),
  ("F · Übung: Flächen", "Vertiefung aller Flächen- und Umfangsformeln", "Parallelo 8, S. 144–146", [
    (21, "Lerntheke: alle Flächenformeln", "Stationen mit Laufzettel"),
    (22, "Vertiefung", "Übungsaufgaben"),
  ]),
  ("G · Der Kreis: Umfang", "Experiment mit der Drehscheibe · Umfang berechnen", "ohne Buchbezug", [
    (23, "Das Drehscheiben-Experiment", "Partnerarbeit"),
    (24, "Umfang des Kreises", "Formel und Übungsaufgaben"),
    (25, "Kreisumfang anwenden", "Anwendungsaufgaben"),
  ]),
  ("H · Der Kreis: Flächeninhalt", "Flächeninhalt erarbeiten · Übungs- und Anwendungsaufgaben", "ohne Buchbezug", [
    (26, "Kreisfläche: Erarbeitung", "Partner- und Gruppenarbeit"),
    (27, "Flächeninhalt des Kreises", "Formel und Musterbeispiel"),
    (28, "Kreisfläche üben", "Übungsaufgaben"),
    (29, "Kreisfläche anwenden", "Anwendungsaufgaben"),
  ]),
  ("I · Übung: Flächen und Kreis", "Vertiefung aller Flächeninhalts- und Umfangsformeln", "–", [
    (30, "Lerntheke: Flächen und Kreis", "Stationen mit Laufzettel"),
    (31, "Vertiefung", "Übungsaufgaben"),
  ]),
  ("J · Würfel und Quader", "Wiederholung Volumen und Oberfläche · Volumeneinheiten · Volumen messen", "–", [
    (32, "Volumeneinheiten", "Einheiten wählen und umrechnen"),
    (33, "Volumen von Würfel und Quader", "Messen und berechnen"),
    (34, "Oberfläche von Würfel und Quader", "Netz und Oberfläche"),
    (35, "Würfel und Quader anwenden", "Anwendungsaufgaben (Partnerarbeit)"),
  ]),
  ("K · Prismen", "Prismen untersuchen · Netze und Schrägbilder · Oberfläche und Volumen · maßstäbliches Modell", "Parallelo 8, S. 186–197", [
    (36, "Prismen untersuchen", "Prismen erkennen und beschreiben"),
    (37, "Netze herstellen", "Netze zeichnen und falten"),
    (38, "Schrägbilder zeichnen", "Methode Schrägbild"),
    (39, "Oberfläche von Prismen", "Grund-, Mantel- und Oberfläche"),
    (40, "Volumen von Prismen", "V = G · h"),
    (41, "Prismen üben", "Maßstäbliches Modell · Übungsaufgaben"),
  ]),
  ("L · Zusammengesetzte Körper", "Körper zerlegen und berechnen", "Parallelo 8, S. 199–200", [
    (42, "Körper zerlegen", "Partner- und Gruppenarbeit"),
    (43, "Zusammengesetzte Körper berechnen", "Übungsaufgaben"),
    (44, "Zusammengesetzte Körper üben", "Übungsaufgaben"),
  ]),
  ("M · Der Zylinder", "Zylinder untersuchen · Netz und Schrägbild · Oberfläche und Volumen", "ohne Buchbezug", [
    (45, "Zylinder untersuchen", "Eigenschaften des Zylinders"),
    (46, "Netz und Schrägbild", "Zylinder zeichnen"),
    (47, "Oberfläche des Zylinders", "Formel und Übung"),
    (48, "Volumen des Zylinders", "Formel und Übung"),
    (49, "Zylinder üben", "Übungsaufgaben"),
  ]),
  ("N · Zusammengesetzte Körper anwenden", "Anwendungsaufgaben", "Parallelo 8, S. 204–206", [
    (50, "Anwendungsaufgaben I", "Körper im Alltag"),
    (51, "Anwendungsaufgaben II", "Körper im Alltag"),
  ]),
  ("O · Abschluss", "Übung, Klassenarbeit und Rückgabe", "Parallelo 8, S. 152–153 und S. 210–211", [
    (52, "Lerntheke", "Bist-du-fit- und TÜV-Seiten"),
    (53, "Fit für die Klassenarbeit", "Übung vor der Klassenarbeit"),
    (54, "Klassenarbeit", "Flächen und Körper"),
    (55, "Rückgabe und Berichtigung", "Fehler verstehen und verbessern"),
  ]),
]
