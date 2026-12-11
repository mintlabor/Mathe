#!/usr/bin/env python3
"""
Generator für die Einheit „Flächen- und Körperberechnung“ (Klasse 8 HS).

Aus EINER Quelle je Stunde (inhalt_sNN.py) entstehen:
  ../stunde-NN/index.html        Präsentation (Beamer)
  ../schueler/stunde-NN.html     Schülerseite: dieselben Aufgaben wie der Zettel, mit Selbstkontrolle
  ../schueler/exit-NN.html       Exit-Ticket
  ../zettel/stunde-NN.pdf        Übungszettel (6 Seiten, Designvorlage Mathe 8)
So stehen auf GitHub und auf dem Zettel immer dieselben Aufgaben mit denselben Nummern.

Aufruf:  python3 bauen.py            (alle Stunden)
         python3 bauen.py 4 5        (nur Stunde 4 und 5)
Für die PDFs wird Google Chrome (headless) gebraucht.
"""
import html, importlib, json, os, re, subprocess, sys, tempfile

HIER = os.path.dirname(os.path.abspath(__file__))
EINHEIT = os.path.dirname(HIER)
WURZEL = "../../../../"           # von stunde-NN/ und schueler/ aus zur Repo-Wurzel
SPEICHER = "mathe-k8-hs-fk"
EINHEIT_NAME = "Flächen- und Körperberechnung"
KAPITEL = "Dreiecke und Vierecke berechnen"   # Kapitelname aus Parallelo 8 (Kopfband der Zettel)
CHROME = os.environ.get("CHROME", "google-chrome")

def nn(n): return f"{n:02d}"
def esc(t): return html.escape(str(t), quote=True)
def ohne_luecke(t): return re.sub(r"<span class=['\"]luecke['\"][^>]*></span>", "___", str(t))
def text(t): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", str(t))).replace("&nbsp;", " ").strip()
def js(o): return json.dumps(o, ensure_ascii=False, indent=2)

BRUCH_DREIECK = '<span class="bruch"><span>g · h</span><span>2</span></span>'

# ---------------------------------------------------------------- Aufgaben flach machen
def teilaufgaben(S):
    """Liefert alle Teilaufgaben mit Nummer, Stufe und Text – Grundlage für Schülerseite und Folie."""
    out = []
    for a in S["aufgaben"]:
        mehrere = len(a["subs"]) > 1
        for i, s in enumerate(a["subs"]):
            b = "abcdefgh"[i] if mehrere else ""
            out.append(dict(s, nr=a["nr"], b=b, ref=f'{a["nr"]}{b}', stufe=a["stufe"], aufgabe=a))
    return out

def hilfe_tipps(S, a):
    if not a.get("hilfe"):
        return ["Schau dir das Musterbeispiel im Merkkasten an."]
    t = S["hilfekarten"][a["hilfe"]]
    teile = [x.strip() for x in re.split(r"<br\s*/?>", t) if text(x)]
    return teile or [t]

# ---------------------------------------------------------------- Schülerseite
def schuelerseite(S):
    n = S["nr"]
    aufgaben = []
    flach = []
    for t in teilaufgaben(S):
        flach.append(t)
        for m in t.get("mehr", []):
            flach.append(dict(t, **m, mehr=[], bild_immer=False))
    for t in flach:
        if not t.get("typ"):
            continue
        a = t["aufgabe"]
        intro = a.get("text", "")
        bild = a.get("bild_online", a.get("bild", ""))
        if t.get("online"):
            frage = t["online"]
        else:
            frage = (intro + " " if intro else "") + (f'<b>{t["b"]})</b> ' if t["b"] else "") + t.get("zettel", "")
        if bild and (t["b"] in ("", "a") or t.get("bild_immer")):
            frage += f'<div class="bild">{bild}</div>'
        if a.get("mix"):
            frage = "🔀 Fit bleiben: " + frage
        frage = ohne_luecke(frage)
        frage = f'<span class="zref">📄 Zettel {t["ref"]} · {esc(a["titel"])}</span><br>' + frage
        e = {"niveau": t["stufe"], "typ": t["typ"], "frage": frage, "loesung": t["loesung"],
             "tipps": t.get("tipps") or hilfe_tipps(S, a), "erklaerung": t["weg"]}
        for k in ("optionen", "einheit", "toleranz"):
            if k in t: e[k] = t[k]
        aufgaben.append(e)
    seite = {"speicher": SPEICHER, "stunde": n, "lernziele": S["lernziele_kurz"],
             "ichKann": [l["text"] for l in S["exit"]["lernziele"]], "aufgaben": aufgaben}
    m = S["merk_online"]
    buch = "".join(f"<li>{x}</li>" for x in S["buch"])
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Üben: {esc(S["titel"])} – Stunde {n}</title>
<link rel="stylesheet" href="{WURZEL}schueler.css">
<style>
  .zref {{ display: inline-block; font-size: .8em; font-weight: 700; color: #1b3a8a; background: #eaf3fe; border: 1px solid #b9d5f5; border-radius: 8px; padding: 0 .45em; margin-bottom: .25em; }}
  .bild svg {{ width: min(100%, 420px); height: auto; display: block; margin: .4rem 0; }}
  .zettel-link {{ display: inline-block; background: #fff8d6; border: 1.5px solid #e0b000; border-radius: 10px; padding: .35rem .8rem; font-weight: 700; text-decoration: none; color: #4d3d00; }}
</style>
</head>
<body>
<header><div class="inner">
  <div class="pfad"><a href="./">🗺️ Lernlandkarte</a> › Stunde {n}</div>
  <h1>Üben: {esc(S["titel"])}</h1>
  <p class="untertitel">Stunde {n} · {esc(S["untertitel"])}</p>
</div></header>
<main>
  <div class="box">
    <strong>📚 Wörter für heute:</strong> {" · ".join(esc(w) for w in S["woerter"])}<br>
    <span class="klein">💬 So kannst du es aufschreiben: „Gegeben ist …, gesucht ist … . Ich rechne …“</span>
  </div>
  <p><a class="zettel-link" href="../zettel/stunde-{nn(n)}.pdf" target="_blank">📄 Übungszettel zum Ausdrucken (PDF)</a>
     <span class="klein">Auf dem Zettel stehen dieselben Aufgaben mit denselben Nummern – mit Platz zum Rechnen, Hilfekarten und Lösungen.</span></p>
  <div id="ziele"></div>

  <h2>✏️ Aufgaben</h2>
  <div class="box merkkasten">
    <h3>📘 Merke</h3>
    <p>{m["satz"]}</p>
    <div class="formel">{m["formel"]}</div>
    <div class="beispielaufgabe">
      <strong>Beispiel:</strong> {m["bsp"]}
      <div class="schritte">{"<br>".join(m["schritte"])}</div>
    </div>
  </div>
  <p class="klein">Rechne jede Aufgabe zuerst im Heft oder auf dem Zettel. Trage dann dein Ergebnis ein und prüfe es. Nur die Zahl eintragen, die Einheit steht schon da.</p>
  <div id="niveaus"></div>
  <div id="fortschritt"></div>
  <div id="aufgaben"></div>

  <h2>📖 Weiterarbeit im Buch</h2>
  <div class="box buch">
    <h3>Parallelo 8</h3>
    <ul>{buch}</ul>
    <p class="klein">Fertig mit den Aufgaben oben? Dann rechne im Buch weiter.</p>
  </div>

  <h2>Wie sicher bist du jetzt?</h2>
  <div id="ampel"></div>
  <p><a href="exit-{nn(n)}.html">🎫 Weiter zum Exit-Ticket →</a> · <a href="./">← Lernlandkarte</a></p>
</main>
<script>
// Erzeugt mit _quelle/bauen.py – Aufgaben = Übungszettel stunde-{nn(n)}.pdf (gleiche Nummern)
window.SEITE = {js(seite)};
</script>
<script src="{WURZEL}schueler.js"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- Exit-Ticket
def exitticket(S):
    n = S["nr"]
    d = dict(S["exit"], titel=S["titel"], stunde=n)
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Exit-Ticket: {esc(S["titel"])} – Stunde {n}</title>
<link rel="stylesheet" href="{WURZEL}schueler.css">
<style>.frage svg {{ width: min(100%, 380px); height: auto; display: block; margin: .4rem 0; }}</style>
</head>
<body>
<header><div class="inner">
  <div class="pfad"><a href="./">🗺️ Lernlandkarte</a> › <a href="stunde-{nn(n)}.html">Stunde {n}</a> › Exit-Ticket</div>
  <h1>🎫 Exit-Ticket</h1>
  <p class="untertitel">Stunde {n} · {esc(S["titel"])}</p>
</div></header>
<main>
  <div id="exit"></div>
</main>
<script type="application/json" id="exit-daten">
{js(d)}
</script>
<script src="{WURZEL}qr.js"></script>
<script src="{WURZEL}exit-ticket.js"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- Präsentation
def folie_aufgaben(S):
    lis = []
    for t in teilaufgaben(S):
        if t["ref"] not in S["folie_aufgaben"]:
            continue
        a = t["aufgabe"]
        niv = "mix" if a.get("mix") else str(t["stufe"])
        frage = ohne_luecke(t.get("folie") or t.get("online") or ((a.get("text", "") + " ") + (f'<b>{t["b"]})</b> ' if t["b"] else "") + t.get("zettel", "")))
        lis.append(f'      <li data-niveau="{niv}" data-loesung="{esc(text(t["weg"]))}"><span class="klein">Zettel {t["ref"]}:</span> {frage}</li>')
    return "\n".join(lis)

def praesentation(S):
    n = S["nr"]; P = S["folien"]
    def tipps(lst): return "\n".join(f'      <div class="tipp">{t}</div>' for t in lst)
    def li(lst): return "".join(f"<li>{x}</li>" for x in lst)
    E = P["erarbeitung_e"]
    wahl = ""
    if E.get("wahlkarten"):
        wahl = '<div class="wahlkarten">' + "".join(
            f'<div class="wahlkarte"><div class=icon>{i}</div><b>{b}</b>{t}</div>' for i, b, t in E["wahlkarten"]) + "</div>"
    I = P["erarbeitung_is"]
    V = P["vergleichen"]
    if V.get("fehlerkarte"):
        fk = V["fehlerkarte"]
        vergleichen = f'''  <section class="folie" data-sozialform="PA" data-phase="Ideen vergleichen">
    <div class="kennung">Ideen vergleichen</div>
    <h2>Wer hat recht?</h2>
    <div class="fehlerkarte" data-wer="{esc(fk["wer"])}">
      <div class="rechnung">{fk["rechnung"]}</div>
      <div class="erklaerung">{fk["erklaerung"]}</div>
    </div>
    <div class="karten">
      <div class="karte ja">{fk["ja"][0]}<span class="loesung">{fk["ja"][1]}</span></div>
      <div class="karte nein">{fk["nein"][0]}<span class="loesung">{fk["nein"][1]}</span></div>
    </div>
    <p class="satzhilfe">Ich stimme zu / nicht zu, weil … · Der Fehler ist …</p>
    <div class="hinweis">{V.get("hinweis","Erst Karten hoch (ABCD/Daumen), dann per 🎲 begründen lassen.")}</div>
  </section>'''
    elif V.get("methode"):
        vergleichen = f'''  <section class="folie" data-sozialform="GA" data-phase="Ideen vergleichen" data-minuten="{V.get("minuten",5)}">
    <div class="kennung">Ideen vergleichen · {esc(V["kennung"])}</div>
    <h2>{V["titel"]}</h2>
    <p class="auftrag">{V["auftrag"]}</p>
    <div data-methode="{V["methode"]}"{(' data-minuten="'+V["methode_minuten"]+'"') if V.get("methode_minuten") else ""}></div>
    <p class="satzhilfe">{V.get("satzhilfe","Uns ist aufgefallen, dass … · Wir haben eine Frage zu …")}</p>
    <div class="hinweis">{V["hinweis"]}</div>
  </section>'''
    else:
        vergleichen = f'''  <section class="folie" data-phase="Ideen vergleichen" data-layout="einspaltig">
    <div class="kennung">Ideen vergleichen · Eure Lösungen</div>
    <h2>Was ist gleich, was ist anders?</h2>
    <p class="auftrag">{V["auftrag"]}</p>
    <div data-loesungswand="4"></div>
    <p class="satzhilfe">Lösung … ist richtig, weil … · Bei Lösung … ist der Fehler …</p>
    <div class="hinweis">„Freischalten“ erst hier. {V["hinweis"]} Fotos werden nicht gespeichert.</div>
  </section>'''
    Si = P["sicherung"]
    U = P["uebung"]
    R = P["reflexion"]
    modell = I.get("modell")
    is_inhalt = f"<div data-figur='{json.dumps(modell, ensure_ascii=False)}'></div>" if modell else I.get("bild", "")
    eigene_material = f'\n    <div class="material-wiederholt">{P["situation"]["bild"]}</div>' if P["situation"].get("bild") and len(text(P["situation"]["text"])) < 170 else ""
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Stunde {n}: {esc(S["titel"])} – {EINHEIT_NAME}</title>
<link rel="stylesheet" href="{WURZEL}praesentation.css?v=15">
<style>
  .exit-qr {{ display: flex; gap: 1.5rem; align-items: center; }}
  .exit-qr [data-qr] svg {{ width: 200px; height: 200px; display: block; border-radius: 8px; }}
  .skizze {{ width: min(100%, 560px); height: auto; max-height: 30vh; display: block; margin: .3rem auto; flex-shrink: 0; }}
  .skizze-gross {{ width: min(100%, 760px); height: auto; max-height: 42vh; display: block; margin: .3rem auto; }}
  .material-wiederholt .skizze {{ max-height: 19vh; }}
  ol.aufgaben .klein {{ font-size: .75em; color: #5b6475; }}
  .platzhalter {{ background: #fff3bf; border-radius: 4px; padding: 0 .3rem; font-family: ui-monospace, monospace; font-size: .9em; }}
</style>
</head>
<!-- Erzeugt mit _quelle/bauen.py aus inhalt_s{nn(n)}.py – Änderungen bitte dort machen. -->
<body data-problemfrage="{esc(S["problemfrage"])}"
      data-phasen='{json.dumps(S.get("phasen", [["Abrufen",3],["Problem",7],["Erarbeitung",11],["Ideen vergleichen",5],["Sicherung",6],["Übung",7],["Reflexion",6]]), ensure_ascii=False)}'>

<div class="leiste">
  <div class="pfad"><a href="{WURZEL}">Start</a> › <a href="../../../">Klasse 8</a> › <a href="../../">Hauptschule</a> › <a href="../">{EINHEIT_NAME}</a> › Stunde {n}</div>
</div>

<aside class="wortspeicher"
  data-woerter='{json.dumps(S["woerter"], ensure_ascii=False)}'
  data-saetze='["Ich vermute, dass …", "Ich habe so gerechnet: …", "Das sieht man daran, dass …", "Ich stimme zu / nicht zu, weil …"]'></aside>

<div class="buehne">

  <section class="folie" data-phase="Abrufen" data-sozialform="EA" data-ipad="rot">
    <div class="kennung">{EINHEIT_NAME} · Stunde {n} · Warm-up</div>
    <h2>Was weißt du noch?</h2>
    <p class="auftrag">{P["abrufen"]["frage"]}</p>
    <div data-abstimmung='{json.dumps(P["abrufen"]["optionen"], ensure_ascii=False)}' data-loesung="{P["abrufen"]["loesung"]}"></div>
    <div class="hinweis">{P["abrufen"].get("hinweis", "Alle halten gleichzeitig die ABCD-Karte hoch. Begründungen per 🎲 einholen, nicht per Melden.")}</div>
  </section>

  <section class="folie" data-phase="Problem" data-minuten="2">
    <div class="kennung">Problem<span class="leitmodell">Leitmodell: Rechteck-Trick</span></div>
    <h2>{P["situation"]["titel"]}</h2>
    <div class="problem">
      <div class="label">Situation</div><br>
      {P["situation"]["text"]}
    </div>
    <div class="frage-gross">{esc(S["problemfrage"])}</div>
    {P["situation"].get("bild","")}
    <div class="hinweis">{P["situation"].get("hinweis","Frage vorlesen lassen. Vermutung per Handzeichen an der Tafel festhalten – Auflösung am Ende.")}</div>
  </section>

  <section class="folie" data-phase="Problem" data-minuten="2">
    <div class="kennung">Problem · Was fehlt uns?</div>
    <h2>Können wir das schon?</h2>
    <div class="bekannt-gesucht">
      <div class="bekannt">{P["problem_b"]["bekannt"]}</div>
      <div class="gesucht">{P["problem_b"]["gesucht"]}</div>
    </div>
    <div class="luecke schritt">{P["problem_b"]["luecke"]}</div>
    <div class="lernziele schritt">
      <div class="titel">🎯 Heute lernst du …</div>
      <ul>{li(l["text"] for l in S["exit"]["lernziele"])}</ul>
    </div>
    <div class="hinweis">„Was fehlt uns noch?“ erst von Schülern formulieren lassen (🎲), dann aufdecken.</div>
  </section>

  <section class="folie" data-phase="Problem" data-minuten="3" data-sozialform="PA">
    <div class="kennung">Eigene Lösung</div>
    <h2>Was meinst du?</h2>
    <div class="auftrag aufgabe-wiederholt"><strong>Die Aufgabe:</strong> {P["situation"]["text"]}<br><strong>Frage:</strong> {esc(S["problemfrage"])}</div>{eigene_material}
    <div data-denkzeit="60" data-text="{esc(P["eigene"]["auftrag"])}"></div>
    <div data-methode="tps" data-minuten="1,1,1"></div>
    <div data-tipps>
{tipps(P["eigene"]["tipps"])}
    </div>
    <div class="hinweis">{P["eigene"]["hinweis"]}</div>
  </section>

  <section class="folie" data-phase="Erarbeitung" data-minuten="6" data-sozialform="{E.get("sozialform","GA")}">
    <div class="kennung">Erarbeitung · {"Gruppen" if E.get("sozialform","GA")=="GA" else "Partner"}<span class="eis" data-eis="E"></span></div>
    <h2>{E["titel"]}</h2>
    <p class="auftrag">{E["auftrag"]}</p>
    {wahl}{E.get("extra","")}
    <div class="hinweis">{E["hinweis"]}</div>
  </section>

  <section class="folie" data-phase="Erarbeitung" data-minuten="5">
    <div class="kennung">Erarbeitung · Was passiert, wenn …?<span class="eis" data-eis="IS"></span></div>
    <h2>{I["titel"]}</h2>
    <p class="auftrag">{I["auftrag"]}</p>
    {is_inhalt}
    <div class="vernetzen schritt">{I["vernetzen"]}</div>
  </section>

{vergleichen}

  <section class="folie" data-sozialform="EA" data-phase="Sicherung">
    <div class="kennung">Sicherung<span class="eis" data-eis="EIS"></span></div>
    <h2>{Si["titel"]}</h2>
    <p class="auftrag">Schreibe den Merkkasten ins Heft. Löse dann das Lückenbeispiel.</p>
    <div class="merk">
      <h3>Merke</h3>
      <ul>{li(Si["merksaetze"])}</ul>
      <div class="formel">{Si["formel"]}</div>
      <div class="beispielaufgabe schritt"><b>Musterbeispiel:</b> {Si["bsp"]}
        <div class="schritte">{"<br>".join(Si["schritte"])}</div>
      </div>
    </div>
    <div class="lueckenbeispiel schritt"><strong>Jetzt du:</strong> {Si["luecke"]}</div>
    <div class="hinweis">{Si["hinweis"]}</div>
  </section>

  <section class="folie" data-ipad="gruen" data-phase="Übung">
    <div class="kennung">Übung<span class="eis" data-eis="S"></span></div>
    <h2>Jetzt rechnest du!</h2>
    <p class="auftrag">Rechne auf dem Zettel oder im Heft – so weit du kommst. Die Nummern sind dieselben wie auf dem Zettel.</p>
    <ol class="aufgaben">
{folie_aufgaben(S)}
    </ol>
    <p class="klein">Weiter: 📄 <a href="../zettel/stunde-{nn(n)}.pdf" target="_blank">Übungszettel (PDF)</a> · <a class="schuelerlink" href="../schueler/stunde-{nn(n)}.html" target="_blank">📱 Schülerseite</a> · 📖 Parallelo 8 {U["buch"]}</p>
    <div class="merk kompakt">
      <h3>Merke</h3>
      <div class="formel">{U["formel"]}</div>
      {U.get("zusatz","")}
      <div class="beispielaufgabe"><b>Beispiel:</b> {U["bsp"]}
        <div class="schritte">{"<br>".join(U["schritte"])}</div>
      </div>
    </div>
    <div class="hinweis">Lösungen einzeln aufdecken oder „Alle Lösungen zeigen“. Wer fertig ist: Zettel, Schülerseite oder Buch.</div>
  </section>

  <section class="folie" data-phase="Reflexion">
    <div class="kennung">Zurück zum Problem · Reflexion</div>
    <h2>Jetzt können wir es!</h2>
    <div class="frage-gross">{esc(S["problemfrage"])}</div>
    <p class="schritt"><strong>Antwort:</strong> {R["antwort"]}</p>
    <div class="exit-qr">
      <div data-qr="../schueler/exit-{nn(n)}.html"></div>
      <div>
        <p style="margin-top:0;font-size:1.4rem"><strong>🎫 Exit-Ticket</strong></p>
        <p>Scanne den Code. Gib dein <strong>Kürzel</strong> ein. Zeig mir am Ende deinen QR-Code.</p>
        <p class="klein">Nächste Stunde: {R["naechste"]}</p>
      </div>
    </div>
    <div class="hinweis">Vermutung vom Anfang zeigen: Wer lag richtig? Dann 4 Min. Exit-Ticket. „Ticket an der Tür“: QR-Codes beim Rausgehen scannen → Auswertung.</div>
  </section>

</div>
<script src="{WURZEL}praesentation.js?v=15"></script>
<script src="{WURZEL}qr.js"></script>
<script src="../modelle.js?v=16"></script>
</body>
</html>
'''

# ---------------------------------------------------------------- Übungszettel (6 Seiten)
ICO_BIRNE = '<span class="ico"><svg width="14" height="14" viewBox="0 0 14 14"><path d="M7 1.5a4 4 0 0 0-2.3 7.3V10.5h4.6V8.8A4 4 0 0 0 7 1.5z" fill="none" stroke="#1f5fd1" stroke-width="1.5"/><line x1="5" y1="12.5" x2="9" y2="12.5" stroke="#1f5fd1" stroke-width="1.5"/></svg></span>'
ICO_LISTE = '<span class="ico"><svg width="14" height="14" viewBox="0 0 14 14"><rect x="2" y="2" width="10" height="10" rx="2" fill="none" stroke="#1f5fd1" stroke-width="1.5"/><line x1="4.5" y1="5.5" x2="9.5" y2="5.5" stroke="#1f5fd1" stroke-width="1.3"/><line x1="4.5" y1="8.5" x2="8" y2="8.5" stroke="#1f5fd1" stroke-width="1.3"/></svg></span>'
ICO_HAKEN = '<span class="ico"><svg width="14" height="14" viewBox="0 0 14 14"><path d="M2.5 7.5l3 3 6-7" fill="none" stroke="#1f5fd1" stroke-width="1.8"/></svg></span>'
POKAL = '<svg width="32" height="32" viewBox="0 0 32 32"><path d="M9 4h14v7a7 7 0 0 1-14 0z" fill="#ffe45c" stroke="#1b3a8a" stroke-width="2"/><path d="M9 7H5a4 4 0 0 0 4 6M23 7h4a4 4 0 0 1-4 6" fill="none" stroke="#1b3a8a" stroke-width="2"/><rect x="14" y="18" width="4" height="5" fill="#1b3a8a"/><rect x="10" y="23" width="12" height="4" rx="1" fill="#1b3a8a"/></svg>'
GESICHTER = ('<th class="f f1"><svg width="20" height="20" viewBox="0 0 20 20"><circle cx="10" cy="10" r="8.5" fill="#fff"/><circle cx="7" cy="8" r="1.2" fill="#18222f"/><circle cx="13" cy="8" r="1.2" fill="#18222f"/><path d="M6 12 Q10 16 14 12" fill="none" stroke="#18222f" stroke-width="1.5"/></svg></th>'
             '<th class="f f2"><svg width="20" height="20" viewBox="0 0 20 20"><circle cx="10" cy="10" r="8.5" fill="#fff"/><circle cx="7" cy="8" r="1.2" fill="#18222f"/><circle cx="13" cy="8" r="1.2" fill="#18222f"/><line x1="6" y1="13" x2="14" y2="13" stroke="#18222f" stroke-width="1.5"/></svg></th>'
             '<th class="f f3"><svg width="20" height="20" viewBox="0 0 20 20"><circle cx="10" cy="10" r="8.5" fill="#fff"/><circle cx="7" cy="8" r="1.2" fill="#18222f"/><circle cx="13" cy="8" r="1.2" fill="#18222f"/><path d="M6 14.5 Q10 10.5 14 14.5" fill="none" stroke="#18222f" stroke-width="1.5"/></svg></th>')

def band(S, erste=False, loes=False):
    if loes:
        return '<div class="band"><div class="links"><div class="logo">✔</div><div><div class="fach">Mathematik · Klasse 8</div><div class="thema">Selbstkontrolle</div></div></div><div class="felder"></div></div>'
    felder = '<div>Name:<span></span></div>' + ('<div>Datum:<span class="kurz"></span> Klasse:<span class="kurz"></span></div>' if erste else "")
    return f'<div class="band"><div class="links"><div class="logo">x</div><div><div class="fach">Mathematik · Klasse 8</div><div class="thema">{KAPITEL}</div></div></div><div class="felder">{felder}</div></div>'

def fuss(S, art, seite):
    return f'<div class="foot"><span class="spruch">Schritt für Schritt zum x!</span><span>{esc(S["zettel"]["kurztitel"])} · {art}</span><span class="seite" style="margin-left:10px;">{seite} / 6</span></div>'

STERNE = {1: "★", 2: "★★", 3: "★★★"}
STUFEN = {1: '<div class="stufe"><span class="badge s1">★ Basis</span></div>',
          2: '<div class="stufe"><span class="badge s2">★★ Standard</span></div>',
          3: '<div class="stufe"><span class="badge s3">★★★ Knobeln</span><span class="txt">für schnelle Rechnerinnen und Rechner</span></div>'}

def aufgabe_html(S, a):
    hilfe = f'<span class="hilfe">Hilfekarte {a["hilfe"]}</span>' if a.get("hilfe") else ""
    titel = ("🔁 " if a.get("mix") else "") + a["titel"]
    teile = [f'<div class="aufgabe"><div class="kopf"><span class="nr">{a["nr"]}</span><span class="titel">{titel}</span><span class="stern">{STERNE[a["stufe"]]}</span>{hilfe}</div>']
    if a.get("text"):
        teile.append(f'<p>{a["text"]}</p>')
    inhalt = []
    mehrere = len(a["subs"]) > 1
    for i, s in enumerate(a["subs"]):
        z = s.get("zettel", "")
        if not z: continue
        if mehrere:
            inhalt.append(f'<div class="sub"><span class="b">{"abcdefgh"[i]})</span><span>{z}</span></div>')
        else:
            inhalt.append(f'<div class="sub"><span class="b"></span><span>{z}</span></div>' if not a.get("text") else f'<p>{z}</p>')
    if a.get("bild"):
        teile.append(f'<div class="zwei" style="align-items:center;"><div>{"".join(inhalt)}</div><div style="flex:0 0 {a.get("bild_breite","62mm")};">{a["bild"]}</div></div>')
    else:
        teile.extend(inhalt)
    if a.get("zusatz"):
        teile.append(a["zusatz"])
    if a.get("karo", 18):
        teile.append(f'<div class="karo" style="height:{a.get("karo",18)}mm;"></div>')
    if a.get("antwortzeile"):
        teile.append('<p style="margin-top:4px;"><b>Antwort:</b> <span class="luecke" style="min-width:140mm;"></span></p>')
    teile.append("</div>")
    return "".join(teile)

def aufgaben_seite(S, seite_nr, aufgaben, mit_titel):
    teile = [band(S)]
    if mit_titel:
        teile.append('<h1 style="font-size:21pt;">Übungsaufgaben</h1>')
        teile.append(f'<div class="unter">{S["zettel"]["aufgaben_hinweis"]}</div>')
    letzte = None
    for a in aufgaben:
        if a["stufe"] != letzte:
            teile.append(STUFEN[a["stufe"]]); letzte = a["stufe"]
        teile.append(aufgabe_html(S, a))
    teile.append(fuss(S, "Aufgaben", seite_nr))
    return '<section class="page">' + "\n".join(teile) + "</section>"

def zettel(S):
    Z = S["zettel"]
    css = os.path.join(HIER, "Vorlage_Mathe8.css")
    seiten = []
    # Seite 1 – Einführung
    b = Z["banner"]
    wort = ""
    if Z.get("wortspeicher"):
        rows = "".join("<tr>" + "".join(f'<td>{c}</td>' for c in r) + "</tr>" for r in Z["wortspeicher"])
        wort = f'<h2>{ICO_LISTE}Wortspeicher</h2><table class="wort"><tr><th>Wort</th><th>Das bedeutet …</th><th>Wort</th><th>Das bedeutet …</th></tr>{rows}</table>'
    seiten.append(f'''<section class="page">{band(S, erste=True)}
  <h1>{Z["titel"]}</h1>
  <div class="unter">{Z["unter"]}</div>
  <div class="banner">
    <div class="notiz gelb" style="flex:0 0 52mm;">Heute lernst du:<span class="klein">{b["ziel"]}</span></div>
    <div class="karte-weiss" style="flex:1;">{b["karte"]}</div>
    <div class="notiz rosa" style="flex:0 0 38mm;">{b["rosa"]}</div>
  </div>
  <h2>{ICO_BIRNE}Worum geht es?</h2>
  {Z["worum"]}
  <div class="merk"><div class="tab">{Z["merk_tab"]}</div>{Z["merk"]}</div>
  {wort}
  {fuss(S, "Einführung", 1)}
</section>''')
    # Seite 2 – Musterbeispiel
    B = Z["beispiel"]
    steps = "".join(f'<div class="step"><div class="k">{i+1}</div><div class="t"><b class="st">{st}</b>{t}</div></div>' for i, (st, t) in enumerate(B["schritte"]))
    tipps = "".join(f"<p>✔ {t}</p>" for t in Z["tipps"])
    seiten.append(f'''<section class="page">{band(S)}
  <h1 style="font-size:21pt;">Musterbeispiel: So geht’s</h1>
  <div class="unter">Lies das Beispiel genau. Bei den Aufgaben kannst du immer wieder hier nachsehen.</div>
  <div class="bsp"><div class="aufg"><div class="lbl">Beispielaufgabe · {B["lbl"]}</div>{B["aufgabe"]}</div>
    <div class="koerper">{steps}</div></div>
  <div class="tipps"><div class="tab">TIPPS FÜR DICH</div>{tipps}</div>
  <h2 style="margin-top:12px;">So arbeitest du</h2>
  <div class="legende">
    <div class="s1"><b>★ Basis</b><br>Fast wie das Beispiel. Das schaffen alle.</div>
    <div class="s2"><b>★★ Standard</b><br>Etwas verändert. Genau lesen!</div>
    <div class="s3"><b>★★★ Knobeln</b><br>Für Profis. Früher fertig? Los!</div>
  </div>
  <p class="hinweis" style="margin-top:8px;">💻 Alle Aufgaben gibt es auch online auf der Schülerseite (Stunde {S["nr"]}) – dort kannst du dein Ergebnis eintippen und sofort prüfen.</p>
  {fuss(S, "Musterbeispiel", 2)}
</section>''')
    # Seiten 3 und 4 – Aufgaben
    s3 = [a for a in S["aufgaben"] if a.get("seite", 3) == 3]
    s4 = [a for a in S["aufgaben"] if a.get("seite", 3) == 4]
    seiten.append(aufgaben_seite(S, 3, s3, True))
    seiten.append(aufgaben_seite(S, 4, s4, False))
    # Seite 5 – Hilfekarten, gelernt, Selbsteinschätzung
    nr_von = {}
    for a in S["aufgaben"]:
        if a.get("hilfe"):
            nr_von.setdefault(a["hilfe"], []).append(str(a["nr"]))
    nr_von = {k: " + ".join(v) for k, v in nr_von.items()}
    karten = "".join(f'<div class="karte"><div class="vorne"><span class="h">?</span>Hilfekarte {k} · Aufgabe {nr_von.get(k,"?")}</div><div class="knick"><span>knicken</span></div><div class="tipp">{t}</div></div>'
                     for k, t in S["hilfekarten"].items())
    zeilen = "".join(f'<tr><td>… {x}</td><td class="f"><span class="kreis"></span></td><td class="f"><span class="kreis"></span></td><td class="f"><span class="kreis"></span></td></tr>' for x in Z["selbst"])
    seiten.append(f'''<section class="page">{band(S)}
  <h1 style="font-size:21pt;">Hilfekarten</h1>
  <div class="unter">✂ Ausschneiden und an der gepunkteten Linie nach hinten knicken. Schau erst nach, wenn du allein nicht weiterkommst.</div>
  <div class="karten">{karten}</div>
  <div class="gelernt" style="margin-top:9px;"><div class="ico">{POKAL}</div><div style="flex:1;"><h3>Das habe ich heute gelernt:</h3><div class="inner">{Z["gelernt"]}</div></div></div>
  <h2 style="margin-top:8px;">{ICO_HAKEN}Das kann ich schon</h2>
  <div class="hinweis" style="margin-bottom:5px;">Kreuze ehrlich an. Wo du das traurige Gesicht ankreuzt: Schau dir das Musterbeispiel noch einmal an oder frage nach.</div>
  <table class="selbst"><tr><th>Ich kann …</th>{GESICHTER}</tr>{zeilen}</table>
  {fuss(S, "Hilfekarten und Selbsteinschätzung", 5)}
</section>''')
    # Seite 6 – Lösungen
    bl = []
    for a in S["aufgaben"]:
        mehrere = len(a["subs"]) > 1
        wege = "<br>".join((f'<b>{"abcdefgh"[i]})</b> ' if mehrere else "") + s["weg"] for i, s in enumerate(a["subs"]))
        bl.append(f'<div class="block"><div class="nr">{a["nr"]}</div><div class="inh">{wege}</div></div>')
    seiten.append(f'''<section class="page loes">{band(S, loes=True)}
  <h1 style="font-size:21pt;">Lösungen</h1>
  <div class="unter">Vergleiche erst, wenn du fertig bist. Ein Fehler? Finde heraus, in welchem Schritt er passiert ist.</div>
  {"".join(bl)}
  {fuss(S, "Lösungen", 6)}
</section>''')
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>{esc(Z["titel"])} – Klasse 8</title>
<link rel="stylesheet" href="file://{css}">
<style>
.bruch {{ display:inline-flex; flex-direction:column; vertical-align:middle; text-align:center; line-height:1.1; margin:0 .15em; }}
.bruch > span:first-child {{ border-bottom:1.4px solid currentColor; padding:0 .2em; }}
.formelzeile {{ display:flex; gap:10px; flex-wrap:wrap; align-items:center; margin:4px 0; }}
.formelzeile .f {{ background:#fff; border:1.5px solid var(--gruen); border-radius:8px; padding:3px 10px; font-family:"DejaVu Sans",sans-serif; font-weight:700; font-size:12.5pt; }}
.ok {{ color: var(--gruen); font-weight:700; }}
</style></head><body>
{"".join(seiten)}
</body></html>'''

FUELLEN_JS = """
() => {
  const mm = v => v * 96 / 25.4;
  const bericht = [];
  document.querySelectorAll('.page').forEach((pg, i) => {
    const foot = pg.querySelector('.foot');
    const kinder = [...pg.children].filter(e => e !== foot);
    const unten = () => Math.max(...kinder.map(e => e.getBoundingClientRect().bottom));
    const grenze = foot.getBoundingClientRect().top - mm(5);
    let frei = grenze - unten();
    const karos = [...pg.querySelectorAll('.karo')];
    if (karos.length && Math.abs(frei) > 2) {
      const plus = frei / karos.length;
      karos.forEach(k => { const h = k.getBoundingClientRect().height; k.style.height = Math.max(mm(9), h + plus) + 'px'; });
      frei = grenze - unten();
    }
    bericht.push([i + 1, Math.round(frei * 25.4 / 96)]);
  });
  return bericht;
}
"""

def pdf_aus_html(h, ziel):
    """Rendert den Zettel, verteilt freien Platz auf die Rechenkästchen und schreibt das PDF."""
    from playwright.sync_api import sync_playwright
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(h); pfad = f.name
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.popen("which " + CHROME).read().strip() or None)
        pg = b.new_page()
        pg.goto("file://" + pfad); pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        bericht = pg.evaluate(FUELLEN_JS)
        pg.pdf(path=ziel, format="A4", print_background=True, margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}, prefer_css_page_size=True)
        b.close()
    zuvoll = [s for s, frei in bericht if frei < 0]
    if zuvoll:
        print("  ⚠️  Inhalt ragt in die Fußzeile auf Seite(n):", zuvoll, bericht)
    return pfad

# ---------------------------------------------------------------- Hauptprogramm
def schreibe(pfad, inhalt):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(inhalt)

def baue(n, pdf=True):
    S = importlib.import_module(f"inhalt_s{nn(n)}").S
    assert S["nr"] == n
    schreibe(os.path.join(EINHEIT, f"stunde-{nn(n)}", "index.html"), praesentation(S))
    schreibe(os.path.join(EINHEIT, "schueler", f"stunde-{nn(n)}.html"), schuelerseite(S))
    schreibe(os.path.join(EINHEIT, "schueler", f"exit-{nn(n)}.html"), exitticket(S))
    zh = zettel(S)
    schreibe(os.path.join("/tmp/zettel-html", f"stunde-{nn(n)}.html"), zh)
    if pdf:
        os.makedirs(os.path.join(EINHEIT, "zettel"), exist_ok=True)
        pdf_aus_html(zh, os.path.join(EINHEIT, "zettel", f"stunde-{nn(n)}.pdf"))
    print("Stunde", n, "fertig")

if __name__ == "__main__":
    sys.path.insert(0, HIER)
    nummern = [int(x) for x in sys.argv[1:] if x.isdigit()] or sorted(
        int(m.group(1)) for m in (re.match(r"inhalt_s(\d+)\.py$", f) for f in os.listdir(HIER)) if m)
    for n in nummern:
        baue(n, pdf="--ohne-pdf" not in sys.argv)
    import seiten
    schreibe(os.path.join(EINHEIT, "index.html"), seiten.uebersicht())
    schreibe(os.path.join(EINHEIT, "schueler", "index.html"), seiten.lernlandkarte())
    schreibe(os.path.join(EINHEIT, "zettel", "index.html"), seiten.zettel_index())
    print("Übersicht, Lernlandkarte und Zettel-Seite aktualisiert")
