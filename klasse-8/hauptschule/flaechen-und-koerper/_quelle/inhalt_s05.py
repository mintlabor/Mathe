from figuren import *

FELD = gitter(9, 6, [poly([(0,0),(8,0),(6,5)], fill="#e6f4e0", stroke=GRUEN, sw=4), txt((4,-0.55), "Grundseite g", gr=14),
                     txt((7.2,5.4), "1 Kästchen = 10 m", gr=13, farbe=NAVY)], k=30, klasse="skizze")

WELCHE = gitter(8, 5, [poly([(0,0),(8,0),(6,5)], fill=FLAECHE, stroke=BLAU, sw=3),
                       linie((6,5),(2,0), stroke=ORANGE, sw=2.5), linie((6,5),(4,0), stroke=ORANGE, sw=2.5), linie((6,5),(6,0), stroke=ORANGE, sw=2.5),
                       txt((2,-0.5), "1", farbe=ORANGE, gr=16), txt((4,-0.5), "2", farbe=ORANGE, gr=16), txt((6,-0.5), "3", farbe=ORANGE, gr=16)], k=26)

SPITZ_ONLINE = gitter(7, 4, [poly([(0,0),(7,0),(2,4)], fill=FLAECHE, stroke=BLAU, sw=3), txt((3.5,-0.5), "g", gr=15)], k=26)
RECHT_ONLINE = gitter(6, 3, [poly([(0,0),(6,0),(0,3)], fill=FLAECHE, stroke=BLAU, sw=3), winkel((0,0)), txt((3,-0.5), "g", gr=15)], k=26)
PLAN = gitter(7, 4, [poly([(0,0),(7,0),(5,4)], fill="#e6f4e0", stroke=GRUEN, sw=3), txt((3.5,-0.5), "g", gr=15), txt((1.6,3.5), "1 Kästchen = 10 m", gr=12, farbe=NAVY)], k=24)
STUMPF_ONLINE = gitter(7, 3, [linie((-0.5,0),(7,0), stroke="#18222f", sw=1.5, dash="5 4"), poly([(0,0),(4,0),(6,3)], fill=FLAECHE, stroke=BLAU, sw=3), txt((2,-0.5), "g", gr=15)], k=26)

SPITZ_MM, _ = dreieck_mm(7, 4, 2, beschr=[((41, 53), "g")])
RECHT_MM, _ = dreieck_mm(6, 3, 0, beschr=[((36, 43), "g")], extra='<polyline points="6,32 10,32 10,36" fill="none" stroke="#18222f" stroke-width="0.4"/>')
STUMPF_MM, _ = dreieck_mm(4, 3, 6, verlaengern=True, beschr=[((26, 43), "g")])

GEO = gitter(8, 5, [poly([(0,0),(8,0),(3,5)], fill=FLAECHE, stroke=BLAU, sw=3), linie((3,5),(3,0)), winkel((3,0)),
                    poly([(1,0),(5,0),(3,2)], fill="none", stroke=NAVY, sw=1.5, dash="3 3"),
                    txt((4.6,-0.5), "g", gr=14), txt((3.25,3), "h", farbe=ROT, gr=16, anker="start")], k=24, breite="100%")

S = {
  "nr": 5,
  "titel": "Wo ist die Höhe?",
  "untertitel": "Höhen einzeichnen, messen und den Flächeninhalt berechnen",
  "problem_kurz": "Problem: Auf dem Plan fehlt die Höhe",
  "problemfrage": "Wie groß ist das Feldstück, wenn die Höhe auf dem Plan fehlt?",
  "woerter": ["Höhe h", "senkrecht (90°)", "Geodreieck", "Mittellinie", "Lot (senkrechte Linie)", "Maßstab: 1 Kästchen = 10 m", "verlängern"],
  "lernziele_kurz": ["die Höhe zu einer Grundseite einzeichnen", "die Höhe messen und damit den Flächeninhalt berechnen"],
  "buch": ["● Basis: [BUCH: Parallelo 8, S. 128 Nr. __]", "●● Standard: [BUCH: Parallelo 8, S. 129 Nr. __]", "●●● Profi: [BUCH: Parallelo 8, S. 130 Nr. __]"],
  "merk_online": {
    "satz": "Die <b>Höhe h</b> geht von der Spitze <b>senkrecht</b> (90°) zur Grundseite g. Sie ist der kürzeste Weg. Die schräge Seite ist <b>nicht</b> die Höhe.",
    "formel": "h ⟂ g &nbsp;&nbsp;<small>(h steht senkrecht auf g)</small>",
    "bsp": "Plan: g = 8 Kästchen, h = 5 Kästchen, 1 Kästchen = 10 m",
    "schritte": ["g = 80 m, h = 50 m", "A = 80 m · 50 m : 2 = 2 000 m²"],
  },
  "folien": {
    "abrufen": {"frage": "Exit-Ticket von letzter Stunde: Dreieck mit g = 8 cm und h = 5 cm. Wie groß ist A?", "optionen": ["40 cm²", "20 cm²", "13 cm²", "80 cm²"], "loesung": 1},
    "situation": {"titel": "Das dreieckige Feldstück",
      "text": "Familie Brand hat ein dreieckiges Feldstück. Auf dem Plan ist 1 Kästchen in echt 10 m lang. Es sind nur die drei Seiten eingezeichnet. Die Höhe fehlt.",
      "bild": FELD},
    "problem_b": {"bekannt": "Plan mit Karos · 1 Kästchen = 10 m<br>Grundseite g = 8 Kästchen",
      "gesucht": "Höhe h → Flächeninhalt A",
      "luecke": "Wir kennen A = g · h : 2. Aber wo ist h, wenn sie nicht eingezeichnet ist? Ist die schräge Seite die Höhe?"},
    "eigene": {"auftrag": "Wo liegt die Höhe? Wie lang ist sie? Wie groß ist das Feldstück? Zeichne und rechne.",
      "tipps": ["Die Höhe ist der kürzeste Weg von der Spitze zur Grundseite.", "Die Höhe trifft die Grundseite im rechten Winkel (90°)."],
      "hinweis": "Erwartet: schräge Seite als Höhe gezählt · Maßstab vergessen (8 · 5 : 2 = 20). Beim Vergleichen aufgreifen."},
    "erarbeitung_e": {"titel": "Die Höhe mit dem Geodreieck", "sozialform": "PA",
      "auftrag": "1. Lege die <b>Mittellinie</b> des Geodreiecks genau auf die Grundseite g. 2. Schiebe das Geodreieck, bis die lange Kante durch die Spitze geht. 3. Zeichne von der Spitze bis zu g. 4. Markiere den rechten Winkel.",
      "extra": GEO.replace('style="max-width:100%"', 'class="skizze"'),
      "hinweis": "Material: Geodreieck, Übungszettel Seite 3 (Dreiecke in echter Größe). Partner kontrolliert: Steht die Höhe senkrecht? Typische Fehler mit 📷 fotografieren."},
    "erarbeitung_is": {"titel": "Was passiert, wenn …?",
      "auftrag": "Schiebe die Spitze mit dem Regler v. Beobachte die Höhe.",
      "modell": {"typ": "dreieck", "g": 6, "h": 4, "v": 2, "regler": ["v"], "bereich": {"v": [-3, 10]}, "zeige": ["hoehe", "flaeche"], "an": ["hoehe"]},
      "vernetzen": "Was passiert mit der Höhe, wenn die Spitze genau über einer Ecke steht? Und wenn die Spitze über die Grundseite hinaus wandert? Bleibt A gleich?"},
    "vergleichen": {"fehlerkarte": {"wer": "Kim",
        "rechnung": "Kim zählt die schräge rechte Seite als Höhe: <span class='fehler'>h ≈ 5,4 Kästchen</span> → A = 80 · 54 : 2",
        "erklaerung": "Die Höhe muss senkrecht auf g stehen. Die schräge Seite ist länger als die Höhe. Richtig: h = 5 Kästchen = 50 m.",
        "ja": ["Die Höhe ist immer der kürzeste Weg von der Spitze zu g.", "Jeder andere Weg ist schräg und länger."],
        "nein": ["Die Höhe ist immer eine Seite des Dreiecks.", "Nur im rechtwinkligen Dreieck ist eine Seite die Höhe."]},
      "hinweis": "Daumen hoch/runter zu den Aussagen, dann per 🎲 begründen lassen."},
    "sicherung": {"titel": "Die Höhe im Dreieck",
      "merksaetze": ["Die <b>Höhe h</b> geht von der Spitze <b>senkrecht</b> (90°) zur Grundseite g.", "Rechtwinkliges Dreieck: Die Seite am rechten Winkel ist schon die Höhe.",
                     "Stumpfes Dreieck: Die Höhe liegt <b>außerhalb</b>. Verlängere g."],
      "formel": "h ⟂ g &nbsp;&nbsp; dann: A = g · h : 2",
      "bsp": "Feldstück: g = 8 Kästchen, h = 5 Kästchen, 1 Kästchen = 10 m",
      "schritte": ["g = 8 · 10 m = 80 m · h = 5 · 10 m = 50 m", "A = 80 m · 50 m : 2 = 4 000 m² : 2 = 2 000 m²"],
      "luecke": "Plan: g = 6 Kästchen, h = 4 Kästchen, 1 Kästchen = 10 m → g = ___ m, h = ___ m, A = ___ m²",
      "hinweis": "Lösung Lückenbeispiel: g = 60 m, h = 40 m, A = 60 · 40 : 2 = 1 200 m²."},
    "uebung": {"buch": "S. 128–129 [BUCH: Nr. __]", "formel": "h ⟂ g", "zusatz": "<p>Erst h einzeichnen, dann A = g · h : 2</p>",
      "bsp": "g = 6 cm, gemessen h = 3 cm", "schritte": ["A = 6 · 3 : 2", "A = 9 cm²"]},
    "reflexion": {"antwort": "Die Höhe steht senkrecht auf g und ist 5 Kästchen lang, also 50 m. A = 80 m · 50 m : 2 = 2 000 m².",
      "naechste": "Zaun für die dreieckige Weide – der Umfang des Dreiecks"},
  },
  "folie_aufgaben": ["1", "3b", "4b", "5c", "6b"],
  "aufgaben": [
    {"nr": 1, "titel": "Fit bleiben", "mix": True, "stufe": 1, "hilfe": None, "seite": 3, "karo": 9,
     "text": "Dreieck mit g = 10 cm und h = 3 cm. Berechne A.",
     "subs": [{"zettel": "", "folie": "Dreieck: g = 10 cm, h = 3 cm. Berechne A.", "typ": "zahl", "loesung": 15, "einheit": "cm²",
               "weg": "A = 10 · 3 : 2 = 30 : 2 = <b>15 cm²</b>", "tipps": ["A = g · h : 2"]}]},
    {"nr": 2, "titel": "Welche Linie ist die Höhe?", "stufe": 1, "hilfe": "A", "seite": 3, "karo": 0, "bild": WELCHE, "bild_breite": "60mm",
     "text": "Von der Spitze gehen drei Linien zur Grundseite.",
     "subs": [{"zettel": "Welche Linie ist die Höhe? Linie <span class='luecke' style='min-width:12mm'></span><br>Begründe: <span class='luecke' style='min-width:60mm'></span>",
               "online": "Von der Spitze gehen drei Linien zur Grundseite. Welche Linie ist die Höhe?",
               "typ": "auswahl", "optionen": ["Linie 1", "Linie 2", "Linie 3"], "loesung": 2,
               "weg": "<b>Linie 3</b>. Sie trifft die Grundseite senkrecht (90°). Linie 1 und 2 sind schräg."}]},
    {"nr": 3, "titel": "Höhe einzeichnen und messen", "stufe": 1, "hilfe": "B", "seite": 3, "karo": 12, "bild": SPITZ_MM, "bild_breite": "82mm", "bild_online": SPITZ_ONLINE,
     "text": "Das Dreieck ist in echter Größe gezeichnet. Die Grundseite ist g = 7 cm.",
     "subs": [
       {"zettel": "Zeichne die Höhe mit dem Geodreieck ein. Miss sie.<br>h = <span class='luecke' style='min-width:16mm'></span> cm",
        "online": "1 Kästchen = 1 cm. Die Grundseite ist g = 7 cm. Zähle: Wie lang ist die Höhe h?",
        "typ": "zahl", "loesung": 4, "einheit": "cm", "weg": "Gemessen: <b>h = 4 cm</b>"},
       {"zettel": "Berechne den Flächeninhalt.", "online": "Berechne den Flächeninhalt dieses Dreiecks (g = 7 cm).",
        "folie": "Dreieck mit g = 7 cm. Die Höhe ist gemessen: h = 4 cm. Berechne A.",
        "typ": "zahl", "loesung": 14, "einheit": "cm²", "weg": "A = 7 cm · 4 cm : 2 = 28 cm² : 2 = <b>14 cm²</b>"},
     ]},
    {"nr": 4, "titel": "Das rechtwinklige Dreieck", "stufe": 2, "hilfe": "C", "seite": 4, "karo": 0, "zusatz": "<p style='margin-left:35px'>Rechnung: <span class='luecke' style='min-width:120mm'></span></p>",  "bild": RECHT_MM, "bild_breite": "70mm", "bild_online": RECHT_ONLINE,
     "text": "Das Dreieck hat einen rechten Winkel. Die Grundseite ist g = 6 cm.",
     "subs": [
       {"zettel": "Wo ist hier die Höhe? Male sie farbig an.", "online": "Das Dreieck hat einen rechten Winkel. Wo ist hier die Höhe zu g?",
        "typ": "auswahl", "optionen": ["Die Seite am rechten Winkel ist schon die Höhe.", "Die Höhe liegt außerhalb des Dreiecks.", "Dieses Dreieck hat keine Höhe."], "loesung": 0,
        "weg": "Die linke Seite steht senkrecht auf g. Sie ist schon die Höhe: <b>h = 3 cm</b>."},
       {"zettel": "Miss h und berechne den Flächeninhalt.", "online": "1 Kästchen = 1 cm. Berechne den Flächeninhalt.",
        "folie": "Rechtwinkliges Dreieck: g = 6 cm, die Seite am rechten Winkel ist 3 cm. Berechne A.",
        "typ": "zahl", "loesung": 9, "einheit": "cm²", "weg": "A = 6 cm · 3 cm : 2 = 18 cm² : 2 = <b>9 cm²</b>"},
     ]},
    {"nr": 5, "titel": "Der Plan", "stufe": 2, "hilfe": "D", "seite": 4, "karo": 12, "bild": PLAN, "bild_breite": "60mm",
     "text": "Auf dem Plan ist 1 Kästchen in echt 10 m lang.",
     "subs": [
       {"zettel": "Wie lang ist g in echt? g = <span class='luecke' style='min-width:16mm'></span> m", "online": "Auf dem Plan ist 1 Kästchen = 10 m. Wie lang ist die Grundseite g in echt?",
        "typ": "zahl", "loesung": 70, "einheit": "m", "weg": "7 Kästchen · 10 m = <b>70 m</b>"},
       {"zettel": "Zeichne h ein. Wie lang ist h in echt? h = <span class='luecke' style='min-width:16mm'></span> m", "online": "Wie lang ist die Höhe h in echt? (1 Kästchen = 10 m)",
        "typ": "zahl", "loesung": 40, "einheit": "m", "weg": "4 Kästchen · 10 m = <b>40 m</b>"},
       {"zettel": "Berechne den Flächeninhalt in m².", "online": "Berechne den Flächeninhalt des Feldes in m².",
        "folie": "Plan: g = 7 Kästchen, h = 4 Kästchen, 1 Kästchen = 10 m. Wie groß ist das Feld in m²?",
        "typ": "zahl", "loesung": 1400, "einheit": "m²", "weg": "A = 70 m · 40 m : 2 = 2 800 m² : 2 = <b>1 400 m²</b>"},
     ]},
    {"nr": 6, "titel": "Das stumpfe Dreieck", "stufe": 3, "hilfe": "E", "seite": 4, "karo": 0, "zusatz": "<p style='margin-left:35px'>Rechnung: <span class='luecke' style='min-width:120mm'></span></p>",  "bild": STUMPF_MM, "bild_breite": "82mm", "bild_online": STUMPF_ONLINE,
     "text": "Bei diesem Dreieck liegt die Spitze nicht über der Grundseite (g = 4 cm). Die gestrichelte Linie verlängert g.",
     "subs": [
       {"zettel": "Zeichne die Höhe ein (außerhalb!). Miss sie. h = <span class='luecke' style='min-width:16mm'></span> cm",
        "online": "1 Kästchen = 1 cm. Die Grundseite g = 4 cm ist gestrichelt verlängert. Wie lang ist die Höhe h?",
        "typ": "zahl", "loesung": 3, "einheit": "cm", "weg": "Die Höhe trifft die <b>Verlängerung</b> von g. Gemessen: <b>h = 3 cm</b>"},
       {"zettel": "Berechne den Flächeninhalt.", "online": "Berechne den Flächeninhalt dieses Dreiecks (g = 4 cm).",
        "folie": "Stumpfes Dreieck: g = 4 cm, die Höhe (außerhalb) ist 3 cm. Berechne A.",
        "typ": "zahl", "loesung": 6, "einheit": "cm²", "weg": "A = 4 cm · 3 cm : 2 = 12 cm² : 2 = <b>6 cm²</b> (Für g zählt nur die echte Seite, nicht die Verlängerung.)"},
     ]},
  ],
  "hilfekarten": {
    "A": "Die Höhe trifft die Grundseite im <b>rechten Winkel</b>.<br>Lege dein Geodreieck an: Welche Linie passt genau zur Mittellinie?",
    "B": "Mittellinie des Geodreiecks <b>auf g</b> legen.<br>Schieben, bis die Kante durch die Spitze geht.<br>Von der Spitze bis g zeichnen.",
    "C": "Schau auf den rechten Winkel.<br>Die Seite, die <b>senkrecht</b> auf g steht, ist schon die Höhe.",
    "D": "Zähle die Kästchen.<br>Dann jede Länge mal 10 m.<br>Erst dann <span class='math'>A = g · h : 2</span> rechnen.",
    "E": "Verlängere g nach rechts (gestrichelt).<br>Zeichne von der Spitze senkrecht nach unten auf die Verlängerung.<br>Für g nimmst du nur 4 cm.",
  },
  "zettel": {
    "titel": "Die Höhe im Dreieck",
    "kurztitel": "Höhe im Dreieck",
    "unter": "Einführung · passt zu Parallelo 8, <b>S. 128–129</b> (Flächeninhalt vom Dreieck) · <b>Drucke in Originalgröße (100 %)</b>, damit du richtig messen kannst.",
    "banner": {"ziel": "Du zeichnest die Höhe mit dem Geodreieck ein und misst sie.",
               "karte": '<div class="frage">Auf dem Plan fehlt die Höhe.</div><div class="gl">h = ?</div><div class="frage">Die schräge Seite ist es nicht!</div>',
               "rosa": "Mit dem Geodreieck findest du sie!"},
    "worum": f'''<div class="zwei" style="align-items:center;"><div style="flex:0 0 76mm;">{GEO}</div><div>
      <p>Für <span class="math">A = g · h : 2</span> brauchst du die <b>Höhe h</b>. Oft ist sie nicht eingezeichnet.</p>
      <p>Die Höhe geht von der <b>Spitze</b> zur <b>Grundseite</b>. Sie trifft die Grundseite <b>senkrecht</b> – im rechten Winkel (90°).</p>
      <p class="hinweis">Die Höhe ist der kürzeste Weg von der Spitze zur Grundseite.</p></div></div>''',
    "merk_tab": "MERKE · So zeichnest du die Höhe",
    "merk": '''<ol class="schritte">
      <li><span class="k">1</span><div>Lege die <b>Mittellinie</b> des Geodreiecks genau auf die Grundseite g.</div></li>
      <li><span class="k">2</span><div>Schiebe das Geodreieck, bis die Kante durch die <b>Spitze</b> geht.</div></li>
      <li><span class="k">3</span><div>Zeichne von der Spitze bis zu g. Markiere den rechten Winkel ⦜.</div></li>
      <li><span class="k">4</span><div><b>Sonderfälle:</b> Rechtwinkliges Dreieck → die Seite am rechten Winkel ist die Höhe. Stumpfes Dreieck → g verlängern, die Höhe liegt außerhalb.</div></li></ol>''',
    "wortspeicher": [["senkrecht", "im rechten Winkel (90°)", "Mittellinie", "die Linie in der Mitte des Geodreiecks"],
                     ["verlängern", "eine Linie länger zeichnen", "Maßstab", "1 Kästchen auf dem Plan = 10 m in echt"]],
    "beispiel": {"lbl": "Das Feldstück",
      "aufgabe": "Auf einem Plan ist ein dreieckiges Feldstück gezeichnet. 1 Kästchen ist in echt 10 m. Die Grundseite ist 8 Kästchen lang. Die Höhe fehlt. <b>Wie groß ist das Feldstück?</b>",
      "schritte": [
        ("Höhe einzeichnen", "Geodreieck mit der Mittellinie auf g legen. Bis zur Spitze schieben. Höhe zeichnen."),
        ("Höhe abzählen oder messen", "Die Höhe ist <b>5 Kästchen</b> lang. (Nicht die schräge Seite zählen!)"),
        ("In echte Längen umrechnen", '<table class="rechnung"><tr><td class="l">g</td><td>=</td><td>8 · 10 m = 80 m</td><td class="kom">1 Kästchen = 10 m</td></tr><tr><td class="l">h</td><td>=</td><td>5 · 10 m = 50 m</td><td class="kom"></td></tr></table>'),
        ("Flächeninhalt und Antwortsatz", '<span class="math">A = 80 m · 50 m : 2 = 4 000 m² : 2 = 2 000 m²</span><br><span class="antwort"><b>Antwort:</b> Das Feldstück ist 2 000 m² groß.</span>'),
      ]},
    "tipps": ["Die Höhe steht <b>immer senkrecht</b> auf der Grundseite.",
              "Miss genau: Lege die <b>0</b> des Geodreiecks an die Grundseite.",
              "Bei einem Plan: Erst die Kästchen zählen, dann <b>· 10 m</b> rechnen.",
              "Du kommst nicht weiter? Nimm die <b>Hilfekarte</b> zur Aufgabe (Seite 5)."],
    "aufgaben_hinweis": "Du brauchst ein <b>Geodreieck</b>. Zeichne die Höhe ein, miss sie, rechne dann <b>A = g · h : 2</b>.",
    "gelernt": "Die Höhe h geht von der Spitze <b>senkrecht</b> zur Grundseite g. Ich zeichne sie mit dem Geodreieck (Mittellinie auf g). Im stumpfen Dreieck liegt sie außerhalb.",
    "selbst": ["erkennen, welche Linie die Höhe ist.", "die Höhe mit dem Geodreieck einzeichnen.",
               "die Höhe messen und A = g · h : 2 berechnen.", "mit einem Plan (1 Kästchen = 10 m) rechnen."],
  },
  "exit": {
    "lernziele": [
      {"text": "Ich kann die Höhe zu einer Grundseite mit dem Geodreieck einzeichnen.", "foerdern": "Zettel Nr. 2–3 + Schülerseite ● Basis", "fordern": "Zettel Nr. 6"},
      {"text": "Ich kann die Höhe messen und damit den Flächeninhalt berechnen.", "foerdern": "Zettel Nr. 3 + [BUCH: Parallelo 8, S. 128 Nr. __]", "fordern": "Zettel Nr. 5 + [BUCH: Parallelo 8, S. 130 Nr. __]"},
    ],
    "fehlertypen": {"seite": "Schräge Seite als Höhe genommen", "massstab": "Maßstab nicht umgerechnet", "halb": "Vergessen, durch 2 zu teilen"},
    "fragen": [
      {"lz": 0, "typ": "auswahl", "frage": "Was stimmt über die Höhe h im Dreieck?", "optionen": ["Sie steht senkrecht (90°) auf der Grundseite.", "Sie ist immer die längste Seite.", "Sie ist eine schräge Seite des Dreiecks."],
       "loesung": 0, "erklaerung": "Die Höhe steht senkrecht auf g.", "fehler": {"1": "seite", "2": "seite"}},
      {"lz": 0, "typ": "auswahl", "frage": "Welche Linie ist die Höhe zur Grundseite?" + gitter(7, 4, [poly([(0,0),(7,0),(2,4)], fill=FLAECHE, stroke=BLAU, sw=3),
          linie((2,4),(4,0), stroke=ORANGE, sw=2.5), linie((2,4),(5.5,0), stroke=ORANGE, sw=2.5), linie((2,4),(2,0), stroke=ORANGE, sw=2.5),
          txt((4,-0.5), "1", farbe=ORANGE, gr=16), txt((5.5,-0.5), "2", farbe=ORANGE, gr=16), txt((2,-0.5), "3", farbe=ORANGE, gr=16)], k=26),
       "optionen": ["Linie 1", "Linie 2", "Linie 3"], "loesung": 2, "erklaerung": "Linie 3 trifft die Grundseite senkrecht.", "fehler": {"0": "seite", "1": "seite"}},
      {"lz": 1, "typ": "zahl", "frage": "Plan: 1 Kästchen = 10 m. Die Grundseite ist 6 Kästchen lang, die Höhe 3 Kästchen. Wie groß ist das Feld in m²?", "einheit": "m²", "loesung": 900,
       "erklaerung": "g = 60 m, h = 30 m; A = 60 · 30 : 2 = 900 m²", "fehler": [{"wert": 9, "id": "massstab"}, {"wert": 1800, "id": "halb"}, {"wert": 90, "id": "massstab"}]},
    ],
  },
}
