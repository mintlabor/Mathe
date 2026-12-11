from figuren import *

def treppe(k=1.0, klasse="skizze-gross", breite=None):
    """Einheiten-Reihe km² … mm²: nach rechts (kleinere Einheit) · 100, nach links (größere Einheit) : 100."""
    einh = ["km²", "ha", "a", "m²", "dm²", "cm²", "mm²"]
    w, bw, y0 = 112, 84, 40
    s = []
    for i, e in enumerate(einh):
        x = 14 + i * w
        s.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="44" rx="9" fill="{FLAECHE}" stroke="{BLAU}" stroke-width="2.5"/>')
        s.append(f'<text x="{x+bw/2}" y="{y0+29}" font-size="21" font-weight="700" text-anchor="middle" fill="{NAVY}">{e}</text>')
        if i < len(einh) - 1:
            m = x + bw / 2 + w / 2
            s.append(f'<path d="M{x+bw/2+8},{y0-4} Q{m},{y0-34} {x+w+bw/2-8},{y0-4}" fill="none" stroke="{GRUEN}" stroke-width="2.5" marker-end="url(#pg)"/>')
            s.append(f'<text x="{m}" y="{y0-30}" font-size="15" font-weight="700" text-anchor="middle" fill="{GRUEN}">· 100</text>')
            s.append(f'<path d="M{x+w+bw/2-8},{y0+48} Q{m},{y0+78} {x+bw/2+8},{y0+48}" fill="none" stroke="{ORANGE}" stroke-width="2.5" marker-end="url(#po)"/>')
            s.append(f'<text x="{m}" y="{y0+86}" font-size="15" font-weight="700" text-anchor="middle" fill="{ORANGE}">: 100</text>')
    W, H = 14 + 6 * w + bw + 14, y0 + 122
    defs = (f'<defs><marker id="pg" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{GRUEN}"/></marker>'
            f'<marker id="po" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ORANGE}"/></marker></defs>')
    st = f' style="width:{breite}"' if breite else ""
    leg = (f'<text x="{W/2-12}" y="{y0+114}" font-size="15" font-weight="700" text-anchor="end" fill="{GRUEN}">nach rechts (kleinere Einheit): · 100</text>'
           f'<text x="{W/2+12}" y="{y0+114}" font-size="15" font-weight="700" fill="{ORANGE}">nach links (größere Einheit): : 100</text>')
    return f'<svg class="{klasse}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif"{st}>{defs}{"".join(s)}{leg}</svg>'

WIESE = gitter(8, 6, [poly([(0,0),(8,0),(8,6),(0,6)], fill="#e6f4e0", stroke=GRUEN, sw=4), txt((4,-0.55), "200 m"), txt((8.1,3), "150 m", anker="start", gr=13),
                      txt((4,3), "🌾 Wiese", gr=22)], k=30, klasse="skizze")

S = {
  "nr": 2,
  "titel": "Wie viele Hektar?",
  "untertitel": "Flächeneinheiten umrechnen",
  "problem_kurz": "Problem: Was kostet das Mähen der Wiese?",
  "problemfrage": "Was kostet das Mähen der Wiese?",
  "woerter": ["Flächeneinheit", "mm² · cm² · dm² · m²", "a (Ar)", "ha (Hektar)", "km²", "Umrechnungszahl 100", "benachbart (direkt daneben)"],
  "lernziele_kurz": ["die Flächeneinheiten von mm² bis km² kennen", "Flächen in die benachbarte Einheit umrechnen"],
  "buch": ["● Basis: [BUCH: Parallelo 8, S. 126 Nr. __]", "●● Standard: [BUCH: Parallelo 8, S. 127 Nr. __]", "●●● Profi: [BUCH: Parallelo 8, S. 127 Nr. __]"],
  "merk_online": {
    "satz": "Benachbarte Flächeneinheiten haben die <b>Umrechnungszahl 100</b>. In die kleinere Einheit: <b>· 100</b>. In die größere Einheit: <b>: 100</b>.",
    "formel": "mm² ← cm² ← dm² ← m² ← a ← ha ← km²<br><small>jeder Schritt: 100</small>",
    "bsp": "30 000 m² in ha",
    "schritte": ["30 000 m² : 100 = 300 a", "300 a : 100 = 3 ha"],
  },
  "folien": {
    "abrufen": {"frage": "Exit-Ticket von letzter Stunde: Quadrat mit a = 6 cm. Wie groß ist der Flächeninhalt?", "optionen": ["12 cm²", "24 cm²", "36 cm²", "36 cm"], "loesung": 2},
    "situation": {"titel": "Heu machen",
      "text": "Familie Brand lässt eine Wiese mähen. Die Wiese ist ein Rechteck: 200 m lang und 150 m breit. Der Lohnunternehmer nimmt 40 € pro Hektar (ha).",
      "bild": WIESE},
    "problem_b": {"bekannt": "a = 200 m · b = 150 m<br>Preis: 40 € pro ha",
      "gesucht": "Fläche in ha → Kosten",
      "luecke": "Die Fläche in m² können wir ausrechnen: 200 · 150 = 30 000 m². Aber wie viele m² sind 1 Hektar?"},
    "eigene": {"auftrag": "Wie viele Hektar hat die Wiese? Was kostet das Mähen? Schreibe auf, wie du vorgehst.",
      "tipps": ["Rechne zuerst A = a · b in m².", "1 ha ist ein Quadrat mit 100 m Seitenlänge. Wie viele m² sind das?"],
      "hinweis": "Erwartet: 30 000 m² = 30 ha (durch 1000) oder 300 ha (durch 100, nur ein Schritt). Beim Vergleichen aufgreifen."},
    "erarbeitung_e": {"titel": "Wie groß ist 1 m²?",
      "auftrag": "Klebt aus Zeitungspapier ein Quadrat mit 1 m Seitenlänge. Legt 10-cm-Quadrate (1 dm²) hinein. Wie viele passen hinein? Was bedeutet das für 1 m² und 1 dm²?",
      "hinweis": "Materialkiste je Gruppe: Zeitungen, Klebeband, Zollstock, 10 Pappquadrate 10 cm × 10 cm (es reicht, eine Reihe zu legen und dann zu rechnen: 10 Reihen zu je 10). Lösungen mit 📷 fotografieren."},
    "erarbeitung_is": {"titel": "Die Einheiten-Reihe",
      "auftrag": "Jeder Schritt nach rechts: mal 100. Jeder Schritt nach links: durch 100. Prüfe es an eurem Zeitungs-Quadrat.",
      "bild": treppe(),
      "vernetzen": "Warum ist die Umrechnungszahl 100 und nicht 10? Tipp: 1 m = 10 dm. Ein Quadrat 1 m × 1 m ist also 10 dm × 10 dm = ? dm²"},
    "vergleichen": {"auftrag": "30 ha, 300 ha oder 3 ha? Wer hat recht? Haltet eure Karte hoch.",
      "hinweis": "Gezielt zeigen: durch 1000 gerechnet (30 ha) · nur ein Schritt (300 a ≠ 300 ha) · richtig über a: 3 ha."},
    "sicherung": {"titel": "Flächeneinheiten umrechnen",
      "merksaetze": ["1 cm² = 100 mm² · 1 dm² = 100 cm² · 1 m² = 100 dm²", "1 a = 100 m² · 1 ha = 100 a · 1 km² = 100 ha", "Benachbarte Einheiten: Umrechnungszahl <b>100</b>."],
      "formel": "kleinere Einheit: · 100 &nbsp;&nbsp;|&nbsp;&nbsp; größere Einheit: : 100",
      "bsp": "Wiese 200 m × 150 m, 40 € pro ha",
      "schritte": ["A = 200 m · 150 m = 30 000 m²", "30 000 m² : 100 = 300 a", "300 a : 100 = 3 ha → 3 · 40 € = 120 €"],
      "luecke": "5 m² = ___ dm² &nbsp;·&nbsp; 700 cm² = ___ dm²",
      "hinweis": "Lösung Lückenbeispiel: 5 · 100 = 500 dm² · 700 : 100 = 7 dm². Per 🎲 kontrollieren."},
    "uebung": {"buch": "S. 126–127 [BUCH: Nr. __]", "formel": "Umrechnungszahl 100",
      "zusatz": "<p>kleinere Einheit · 100 · größere Einheit : 100</p>", "bsp": "4 ha in a", "schritte": ["4 · 100 = 400", "4 ha = 400 a"]},
    "reflexion": {"antwort": "Die Wiese hat 30 000 m² = 300 a = 3 ha. Das Mähen kostet 3 · 40 € = 120 €.",
      "naechste": "Reicht das Geld für den neuen Boden? – Sachaufgaben in Schritten lösen"},
  },
  "folie_aufgaben": ["1", "2b", "3c", "5a", "7c"],
  "aufgaben": [
    {"nr": 1, "titel": "Fit bleiben", "mix": True, "stufe": 1, "hilfe": None, "seite": 3, "karo": 12,
     "text": "Ein Rechteck ist 12 m lang und 5 m breit. Berechne den Flächeninhalt.",
     "subs": [{"zettel": "", "typ": "zahl", "loesung": 60, "einheit": "m²", "weg": "A = 12 m · 5 m = <b>60 m²</b>", "tipps": ["A = a · b"]}]},
    {"nr": 2, "titel": "In die kleinere Einheit", "stufe": 1, "hilfe": "A", "seite": 3, "karo": 16,
     "text": "Rechne um. Tipp: In die kleinere Einheit rechnest du <b>· 100</b>.",
     "subs": [
       {"zettel": "4 cm² = <span class='luecke'></span> mm²", "online": "Rechne um: 4 cm² = ? mm²", "typ": "zahl", "loesung": 400, "einheit": "mm²", "weg": "4 · 100 = <b>400 mm²</b>"},
       {"zettel": "7 m² = <span class='luecke'></span> dm²", "online": "Rechne um: 7 m² = ? dm²", "typ": "zahl", "loesung": 700, "einheit": "dm²", "weg": "7 · 100 = <b>700 dm²</b>"},
       {"zettel": "3 ha = <span class='luecke'></span> a", "online": "Rechne um: 3 ha = ? a", "typ": "zahl", "loesung": 300, "einheit": "a", "weg": "3 · 100 = <b>300 a</b>"},
       {"zettel": "2 dm² = <span class='luecke'></span> cm²", "online": "Rechne um: 2 dm² = ? cm²", "typ": "zahl", "loesung": 200, "einheit": "cm²", "weg": "2 · 100 = <b>200 cm²</b>"},
     ]},
    {"nr": 3, "titel": "In die größere Einheit", "stufe": 1, "hilfe": "A", "seite": 3, "karo": 16,
     "text": "Rechne um. Tipp: In die größere Einheit rechnest du <b>: 100</b>.",
     "subs": [
       {"zettel": "500 mm² = <span class='luecke'></span> cm²", "online": "Rechne um: 500 mm² = ? cm²", "typ": "zahl", "loesung": 5, "einheit": "cm²", "weg": "500 : 100 = <b>5 cm²</b>"},
       {"zettel": "900 dm² = <span class='luecke'></span> m²", "online": "Rechne um: 900 dm² = ? m²", "typ": "zahl", "loesung": 9, "einheit": "m²", "weg": "900 : 100 = <b>9 m²</b>"},
       {"zettel": "600 m² = <span class='luecke'></span> a", "online": "Rechne um: 600 m² = ? a", "typ": "zahl", "loesung": 6, "einheit": "a", "weg": "600 : 100 = <b>6 a</b>"},
       {"zettel": "800 a = <span class='luecke'></span> ha", "online": "Rechne um: 800 a = ? ha", "typ": "zahl", "loesung": 8, "einheit": "ha", "weg": "800 : 100 = <b>8 ha</b>"},
     ]},
    {"nr": 4, "titel": "Welche Einheit passt?", "stufe": 2, "hilfe": "B", "seite": 3, "karo": 0,
     "text": "Kreuze die passende Einheit an.",
     "subs": [
       {"zettel": "Display eines Handys: &nbsp; ☐ cm² &nbsp; ☐ m² &nbsp; ☐ ha", "online": "Welche Einheit passt zum Display eines Handys?", "typ": "auswahl", "optionen": ["cm²", "m²", "ha"], "loesung": 0, "weg": "<b>cm²</b> (etwa 100 cm²)"},
       {"zettel": "Boden eines Klassenraums: &nbsp; ☐ mm² &nbsp; ☐ m² &nbsp; ☐ km²", "online": "Welche Einheit passt zum Boden eines Klassenraums?", "typ": "auswahl", "optionen": ["mm²", "m²", "km²"], "loesung": 1, "weg": "<b>m²</b> (etwa 60 m²)"},
       {"zettel": "Ein Acker: &nbsp; ☐ cm² &nbsp; ☐ dm² &nbsp; ☐ ha", "online": "Welche Einheit passt zu einem Acker?", "typ": "auswahl", "optionen": ["cm²", "dm²", "ha"], "loesung": 2, "weg": "<b>ha</b>"},
       {"zettel": "Das Land Niedersachsen: &nbsp; ☐ m² &nbsp; ☐ a &nbsp; ☐ km²", "online": "Welche Einheit passt zur Fläche des Landes Niedersachsen?", "typ": "auswahl", "optionen": ["m²", "a", "km²"], "loesung": 2, "weg": "<b>km²</b>"},
     ]},
    {"nr": 5, "titel": "Mit Komma", "stufe": 2, "hilfe": "C", "seite": 4, "karo": 14,
     "text": "Rechne um.",
     "subs": [
       {"zettel": "2,5 m² = <span class='luecke'></span> dm²", "online": "Rechne um: 2,5 m² = ? dm²", "typ": "zahl", "loesung": 250, "einheit": "dm²", "weg": "2,5 · 100 = <b>250 dm²</b>"},
       {"zettel": "350 cm² = <span class='luecke'></span> dm²", "online": "Rechne um: 350 cm² = ? dm²", "typ": "zahl", "loesung": 3.5, "einheit": "dm²", "weg": "350 : 100 = <b>3,5 dm²</b>"},
     ]},
    {"nr": 6, "titel": "Fehlerdetektiv", "stufe": 2, "hilfe": "D", "seite": 4, "karo": 12,
     "text": "Tom rechnet: <span class='math'>6 m² = 60 dm²</span>",
     "subs": [
       {"zettel": "Was hat Tom falsch gemacht?", "typ": "auswahl", "optionen": ["Er hat mit 10 statt mit 100 multipliziert.", "Er hätte durch 100 teilen müssen.", "Alles ist richtig."], "loesung": 0,
        "weg": "Tom hat mit 10 multipliziert. Bei Flächeneinheiten ist die Umrechnungszahl 100."},
       {"zettel": "Rechne richtig: 6 m² = <span class='luecke'></span> dm²", "online": "Rechne richtig: 6 m² = ? dm²", "typ": "zahl", "loesung": 600, "einheit": "dm²", "weg": "6 · 100 = <b>600 dm²</b>"},
     ]},
    {"nr": 7, "titel": "Der Acker", "stufe": 3, "hilfe": "E", "seite": 4, "karo": 18, "antwortzeile": True,
     "text": "Ein Acker ist rechteckig: 400 m lang und 125 m breit. Saatgut kostet 90 € pro Hektar.",
     "subs": [
       {"zettel": "Berechne den Flächeninhalt in m².", "typ": "zahl", "loesung": 50000, "einheit": "m²", "weg": "A = 400 m · 125 m = <b>50 000 m²</b>"},
       {"zettel": "Rechne in ha um.", "typ": "zahl", "loesung": 5, "einheit": "ha", "weg": "50 000 m² : 100 = 500 a; 500 a : 100 = <b>5 ha</b>"},
       {"zettel": "Was kostet das Saatgut?", "typ": "zahl", "loesung": 450, "einheit": "€",
        "folie": "Acker 400 m × 125 m, Saatgut 90 € pro ha. Was kostet das Saatgut?",
        "weg": "5 · 90 € = <b>450 €</b>. Antwort: Das Saatgut kostet 450 €."},
     ]},
    {"nr": 8, "titel": "Was ist größer?", "stufe": 3, "hilfe": "F", "seite": 4, "karo": 12,
     "text": "Drei Wiesen: <b>4 000 m²</b> · <b>45 a</b> · <b>0,5 ha</b>",
     "subs": [
       {"zettel": "Welche Wiese ist am größten? Rechne alle in m² um.", "typ": "auswahl", "optionen": ["4 000 m²", "45 a", "0,5 ha"], "loesung": 2,
        "weg": "45 a = 4 500 m² · 0,5 ha = 50 a = 5 000 m². Am größten: <b>0,5 ha</b>."},
     ]},
  ],
  "hilfekarten": {
    "A": "Schau auf die Einheiten-Reihe (Seite 1).<br>Ein Schritt nach <b>rechts</b> (kleinere Einheit): <span class='math'>· 100</span><br>Ein Schritt nach <b>links</b> (größere Einheit): <span class='math'>: 100</span>",
    "B": "Stell dir die Fläche vor.<br>Passt sie auf deine Hand? → cm²<br>Ein Zimmer? → m² · Ein Feld? → ha<br>Ein ganzes Land? → km²",
    "C": "Mit Komma geht es genauso.<br><span class='math'>· 100</span>: Komma 2 Stellen nach <b>rechts</b>.<br><span class='math'>: 100</span>: Komma 2 Stellen nach <b>links</b>.",
    "D": "Wie viele dm² passen in 1 m²?<br>1 m = 10 dm, also 10 Reihen mit je 10 dm².<br>Das sind <span class='math'>10 · 10 = ?</span>",
    "E": "Erst <span class='math'>A = a · b</span> in m².<br>Dann zwei Schritte nach links: m² → a → ha (jedes Mal : 100).<br>Zum Schluss: ha · 90 €.",
    "F": "Rechne alles in m² um.<br>45 a: ein Schritt nach rechts → · 100<br>0,5 ha: zwei Schritte nach rechts → · 100 · 100",
  },
  "zettel": {
    "titel": "Flächeneinheiten umrechnen",
    "kurztitel": "Flächeneinheiten",
    "unter": "Einführung · passt zu Parallelo 8, <b>S. 126–127</b> (Rechteck und Quadrat)",
    "banner": {"ziel": "Du rechnest Flächen in die benachbarte Einheit um.",
               "karte": '<div class="frage">Eine Wiese hat 30 000 m².</div><div class="gl">30 000 m² = ? ha</div><div class="frage">Wie viele Hektar sind das?</div>',
               "rosa": "Auf dem Hof rechnet man in Hektar!"},
    "worum": f'''<p>Kleine Flächen misst man in <b>mm²</b> oder <b>cm²</b>, Zimmer in <b>m²</b>, Felder in <b>a</b> (Ar) oder <b>ha</b> (Hektar), Länder in <b>km²</b>.</p>
      <p>1 m² ist ein Quadrat mit 1 m Seitenlänge. 1 m = 10 dm. In das Quadrat passen also 10 Reihen mit je 10 kleinen Quadraten (1 dm²): <b>10 · 10 = 100</b>.</p>
      <div style="margin:2px 0;">{treppe(klasse="", breite="100%")}</div>''',
    "merk_tab": "MERKE · Umrechnungszahl 100",
    "merk": '''<div class="formelzeile"><span class="f">1 cm² = 100 mm²</span><span class="f">1 dm² = 100 cm²</span><span class="f">1 m² = 100 dm²</span></div>
      <div class="formelzeile"><span class="f">1 a = 100 m²</span><span class="f">1 ha = 100 a</span><span class="f">1 km² = 100 ha</span></div>
      <p style="margin-top:4px;">In die <b>kleinere</b> Einheit: <b>· 100</b> &nbsp;·&nbsp; In die <b>größere</b> Einheit: <b>: 100</b></p>''',
    "wortspeicher": [["a (Ar)", "100 m², z. B. ein großer Garten", "benachbart", "direkt nebeneinander in der Reihe"],
                     ["ha (Hektar)", "100 a = 10 000 m², z. B. ein Feld", "Umrechnungszahl", "die Zahl, mit der man umrechnet: 100"]],
    "beispiel": {"lbl": "Heu machen",
      "aufgabe": "Familie Brand lässt eine Wiese mähen. Die Wiese ist 200 m lang und 150 m breit. Das Mähen kostet 40 € pro Hektar. <b>Was kostet das Mähen?</b>",
      "schritte": [
        ("Fläche in m² berechnen", '<table class="rechnung"><tr><td class="l">A</td><td>=</td><td>200 m · 150 m = <b>30 000 m²</b></td><td class="kom">Länge mal Breite</td></tr></table>'),
        ("Ein Schritt nach links: m² → a", '<table class="rechnung"><tr><td class="l">30 000 m²</td><td>=</td><td>300 a</td><td class="op">| : 100</td><td class="kom">größere Einheit → durch 100</td></tr></table>'),
        ("Noch ein Schritt: a → ha", '<table class="rechnung"><tr><td class="l">300 a</td><td>=</td><td><b>3 ha</b></td><td class="op">| : 100</td><td class="kom">noch einmal durch 100</td></tr></table>'),
        ("Kosten und Antwortsatz", '<span class="math">3 · 40 € = 120 €</span><br><span class="antwort"><b>Antwort:</b> Das Mähen kostet 120 €.</span>'),
      ]},
    "tipps": ["Schau zuerst auf die Einheiten-Reihe: nach <b>rechts</b> · 100, nach <b>links</b> : 100.",
              "Prüfe dein Ergebnis: Kleinere Einheit → <b>größere</b> Zahl. Größere Einheit → <b>kleinere</b> Zahl.",
              "Zwei Schritte? Dann rechnest du zweimal.",
              "Du kommst nicht weiter? Nimm die <b>Hilfekarte</b> zur Aufgabe (Seite 5)."],
    "aufgaben_hinweis": "Schau bei jeder Aufgabe auf die Einheiten-Reihe: <b>nach rechts · 100 · nach links : 100</b>",
    "gelernt": "Flächeneinheiten: mm² → cm² → dm² → m² → a → ha → km². Benachbarte Einheiten: Umrechnungszahl <b>100</b>. Kleinere Einheit: · 100. Größere Einheit: : 100.",
    "selbst": ["die Flächeneinheiten der Größe nach ordnen.", "eine passende Einheit für eine Fläche wählen.",
               "in die kleinere Einheit umrechnen (· 100).", "in die größere Einheit umrechnen (: 100)."],
  },
  "exit": {
    "lernziele": [
      {"text": "Ich kenne die Flächeneinheiten von mm² bis km².", "foerdern": "Zettel Nr. 4 + Schülerseite ● Basis", "fordern": "Zettel Nr. 8"},
      {"text": "Ich kann eine Fläche in die benachbarte Einheit umrechnen.", "foerdern": "Zettel Nr. 2–3 + [BUCH: Parallelo 8, S. 126 Nr. __]", "fordern": "Zettel Nr. 7 + Schülerseite ●●● Profi"},
    ],
    "fehlertypen": {"zahl": "Falsche Umrechnungszahl (10 oder 1000 statt 100)", "richtung": "In die falsche Richtung umgerechnet (· statt : oder umgekehrt)",
                    "schritt": "Nur einen Schritt umgerechnet (m² → a statt ha)", "groesse": "Einheit passt nicht zur Größe der Fläche"},
    "fragen": [
      {"lz": 0, "typ": "auswahl", "frage": "Welche Einheit passt zur Fläche eines Fußballfeldes?", "optionen": ["m²", "mm²", "km²"], "loesung": 0,
       "erklaerung": "Ein Fußballfeld hat etwa 7 000 m².", "fehler": {"1": "groesse", "2": "groesse"}},
      {"lz": 1, "typ": "zahl", "frage": "3 m² = ? dm²", "einheit": "dm²", "loesung": 300, "erklaerung": "3 · 100 = 300 dm²",
       "fehler": [{"wert": 30, "id": "zahl"}, {"wert": 0.03, "id": "richtung"}, {"wert": 3000, "id": "zahl"}]},
      {"lz": 1, "typ": "zahl", "frage": "800 cm² = ? dm²", "einheit": "dm²", "loesung": 8, "erklaerung": "800 : 100 = 8 dm²",
       "fehler": [{"wert": 80, "id": "zahl"}, {"wert": 80000, "id": "richtung"}]},
      {"lz": 1, "typ": "zahl", "frage": "20 000 m² = ? ha", "einheit": "ha", "loesung": 2, "erklaerung": "20 000 : 100 = 200 a; 200 : 100 = 2 ha",
       "fehler": [{"wert": 200, "id": "schritt"}, {"wert": 20, "id": "zahl"}]},
    ],
  },
}
