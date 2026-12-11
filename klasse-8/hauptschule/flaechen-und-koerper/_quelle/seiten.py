"""Übersichtsseite der Einheit, Lernlandkarte und Zettel-Seite (werden von bauen.py aufgerufen)."""
import importlib, json, os, re
from bauen import HIER, EINHEIT_NAME, WURZEL, SPEICHER, nn, esc

def lade_stunden():
    fertig = {}
    for f in sorted(os.listdir(HIER)):
        m = re.match(r"inhalt_s(\d+)\.py$", f)
        if m:
            fertig[int(m.group(1))] = importlib.import_module(f"inhalt_s{m.group(1)}").S
    return fertig

def uebersicht():
    from plan import ABSCHNITTE
    fertig = lade_stunden()
    teile = []
    for titel, beschr, buch, stunden in ABSCHNITTE:
        k = []
        for nr, t, info in stunden:
            if nr in fertig:
                S = fertig[nr]
                k.append(f'''        <a class="kachel" href="stunde-{nn(nr)}/" style="--farbe: var(--k8)">
          <div class="nr">Stunde {nr}</div>
          <div class="titel">{esc(S["titel"])}</div>
          <div class="info">{esc(S["problem_kurz"])}</div>
        </a>''')
            else:
                k.append(f'''        <div class="kachel geplant">
          <div class="nr">Stunde {nr}</div>
          <div class="titel">{esc(t)}</div>
          <div class="info">{esc(info)}</div>
        </div>''')
        teile.append(f'''    <section class="abschnitt">
      <h2>{esc(titel)}</h2>
      <p class="beschreibung">{esc(beschr)}<br><small>Buch: {esc(buch)}</small></p>
      <div class="kacheln">
''' + "\n".join(k) + '''
      </div>
    </section>''')
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{EINHEIT_NAME} – Klasse 8 Hauptschule</title>
  <link rel="stylesheet" href="../../../style.css">
</head>
<!-- Erzeugt mit _quelle/bauen.py aus plan.py – Änderungen bitte dort machen. -->
<body style="--accent: var(--k8)">
  <header>
    <div class="inner">
      <div class="pfad"><a href="../../../">Start</a> › <a href="../../">Klasse 8</a> › <a href="../">Hauptschule</a> › {EINHEIT_NAME}</div>
      <h1>{EINHEIT_NAME}</h1>
      <p class="untertitel">Umfang, Flächen, Kreis, Prismen und Zylinder · Klasse 8 · Hauptschule · 55 Stunden</p>
    </div>
  </header>

  <main>
    <p class="legende">Jede Stunde folgt demselben Ablauf: <strong>Abrufen → Problem aus dem Alltag → eigene Lösung versuchen → Ideen vergleichen → Sichern nach dem EIS-Prinzip (E = handeln, I = Bild, S = Zeichen) → Üben → Reflexion</strong>.<br>
    Zu jeder fertigen Stunde gibt es einen <strong>Übungszettel (PDF)</strong> und eine <strong>Schülerseite</strong> mit <strong>denselben Aufgaben und Nummern</strong> – auf der Schülerseite mit Selbstkontrolle.<br>
    Farbige Kacheln sind fertig und können im Unterricht gestartet werden. Graue Kacheln sind in Planung.</p>

    <div class="kacheln" style="margin-top:1rem">
      <a class="kachel" href="schueler/" style="--farbe: var(--k7)">
        <div class="nr">Für Schülerinnen und Schüler</div>
        <div class="titel">🗺️ Lernlandkarte und Übungen</div>
        <div class="info">Selbstständig üben mit Tipps, Selbstkontrolle und Ampel</div>
      </a>
      <a class="kachel" href="zettel/" style="--farbe: var(--k7)">
        <div class="nr">Material zum Drucken</div>
        <div class="titel">📄 Übungszettel (PDF)</div>
        <div class="info">Je Stunde 6 Seiten: Einführung, Musterbeispiel, Aufgaben in 3 Stufen, Hilfekarten, Lösungen</div>
      </a>
    </div>

''' + "\n\n".join(teile) + f'''

  </main>

  <footer>Mathematik · Klasse 8 · Hauptschule · {EINHEIT_NAME}</footer>
</body>
</html>
'''

def lernlandkarte():
    fertig = lade_stunden()
    zeilen = []
    for nr, S in sorted(fertig.items()):
        ik = json.dumps([l["text"] for l in S["exit"]["lernziele"]], ensure_ascii=False)
        zeilen.append(f'    {{ nr: {nr}, titel: {json.dumps(S["titel"], ensure_ascii=False)}, problem: {json.dumps(S["problem_kurz"], ensure_ascii=False)}, link: "stunde-{nn(nr)}.html",\n      ichKann: {ik} }}')
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{EINHEIT_NAME} – Meine Lernlandkarte</title>
<link rel="stylesheet" href="{WURZEL}schueler.css">
</head>
<body>
<header><div class="inner">
  <div class="pfad"><a href="{WURZEL}">Start</a> › <a href="../../../">Klasse 8</a> › <a href="../../">Hauptschule</a> › <a href="../">{EINHEIT_NAME}</a> › Schülerseite</div>
  <h1>🗺️ Meine Lernlandkarte: {EINHEIT_NAME}</h1>
  <p class="untertitel">Hier siehst du, was du in dieser Einheit lernst, und wie sicher du schon bist.</p>
</div></header>
<main>
  <div class="weg">
    <div><b>1 · Planen</b>Schau dir an, was du können sollst.</div>
    <div><b>2 · Üben</b>Übe auf deinem Niveau – am Bildschirm oder auf dem Zettel. Die Nummern sind gleich.</div>
    <div><b>3 · Einschätzen</b>Setze deine Ampel. Bei 🔴 oder 🟡: noch einmal üben oder nachfragen.</div>
  </div>
  <p><a href="../zettel/">📄 Alle Übungszettel zum Ausdrucken</a></p>
  <div id="karte"></div>
</main>
<footer>Deine Ampel wird nur auf diesem Gerät gespeichert.</footer>
<script>
window.KARTE = {{
  speicher: "{SPEICHER}",
  stunden: [
''' + ",\n".join(zeilen) + f'''
  ]
}};
</script>
<script src="{WURZEL}schueler.js"></script>
</body>
</html>
'''

def zettel_index():
    fertig = lade_stunden()
    kacheln = "".join(
        f'      <a class="kachel" href="stunde-{nn(nr)}.pdf" target="_blank" style="--farbe: var(--k8)"><div class="nr">Stunde {nr}</div>'
        f'<div class="titel">{esc(S["zettel"]["titel"])}</div><div class="info">{esc(S["titel"])} · 6 Seiten</div></a>\n'
        for nr, S in sorted(fertig.items()))
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Übungszettel – {EINHEIT_NAME}</title>
  <link rel="stylesheet" href="../../../../style.css">
</head>
<body style="--accent: var(--k8)">
  <header><div class="inner">
    <div class="pfad"><a href="../../../../">Start</a> › <a href="../../../">Klasse 8</a> › <a href="../../">Hauptschule</a> › <a href="../">{EINHEIT_NAME}</a> › Übungszettel</div>
    <h1>📄 Übungszettel</h1>
    <p class="untertitel">Je 6 Seiten A4 · druckbar in Schwarz-Weiß · gleiche Aufgaben und Nummern wie auf der Schülerseite</p>
  </div></header>
  <main>
    <p class="legende">Aufbau: 1 Einführung · 2 Musterbeispiel · 3–4 Aufgaben (★ Basis, ★★ Standard, ★★★ Knobeln) · 5 Hilfekarten und Selbsteinschätzung · 6 Lösungen.<br>Bitte in <strong>Originalgröße (100 %)</strong> drucken – in Stunde 5 wird in den Dreiecken gemessen.</p>
    <div class="kacheln">
{kacheln}    </div>
  </main>
  <footer>Mathematik · Klasse 8 · Hauptschule · {EINHEIT_NAME}</footer>
</body>
</html>
'''
