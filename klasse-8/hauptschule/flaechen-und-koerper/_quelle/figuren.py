"""Kleine SVG-Bausteine für Präsentation, Schülerseite und Zettel (schwarz-weiß tauglich)."""

NAVY, BLAU, GRUEN, ORANGE, ROT = "#1b3a8a", "#1f5fd1", "#2e9b4f", "#ef7d1a", "#d9480f"
FLAECHE = "#eaf3fe"

def _z(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s

def gitter(b, h, inhalt, k=22, rand=1, klasse="", breite=None):
    """Karoraster b × h Kästchen. inhalt = Liste von SVG-Schnipseln in Kästchen-Koordinaten
    (x nach rechts, y nach OBEN, Ursprung links unten). Hilfsfunktion P() rechnet um."""
    W, H = (b + 2 * rand) * k, (h + 2 * rand) * k
    linien = []
    for i in range(b + 2 * rand + 1):
        linien.append(f'<line x1="{i*k}" y1="0" x2="{i*k}" y2="{H}"/>')
    for j in range(h + 2 * rand + 1):
        linien.append(f'<line x1="0" y1="{j*k}" x2="{W}" y2="{j*k}"/>')
    g = f'<g stroke="#d5dbe3" stroke-width="1">{"".join(linien)}</g>'
    body = "".join(f(lambda x, y: ((x + rand) * k, (h + rand - y) * k), k) for f in inhalt)
    st = f' style="max-width:{breite}"' if breite else ""
    return f'<svg class="{klasse}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Inter, system-ui, sans-serif"{st}><rect width="{W}" height="{H}" fill="#fff"/>{g}{body}</svg>'

def poly(punkte, fill=FLAECHE, stroke=BLAU, sw=3, dash=None):
    def f(P, k):
        pts = " ".join(f"{_z(P(x,y)[0])},{_z(P(x,y)[1])}" for x, y in punkte)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{d}/>'
    return f

def linie(a, b, stroke=ROT, sw=3, dash="7 4"):
    def f(P, k):
        (x1, y1), (x2, y2) = P(*a), P(*b)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return f'<line x1="{_z(x1)}" y1="{_z(y1)}" x2="{_z(x2)}" y2="{_z(y2)}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
    return f

def txt(p, s, farbe="#18222f", gr=15, fett=True, anker="middle"):
    def f(P, k):
        x, y = P(*p)
        return f'<text x="{_z(x)}" y="{_z(y+gr*0.35)}" font-size="{gr}" fill="{farbe}" text-anchor="{anker}" font-weight="{700 if fett else 400}">{s}</text>'
    return f

def winkel(ecke, richtung_x=1, richtung_y=1, gr=0.55, farbe=ROT):
    """Rechter Winkel an ecke (Kästchen-Koordinaten): Kreisbogen mit Punkt."""
    def f(P, k):
        x, y = ecke
        c = P(x, y); a = P(x + richtung_x * gr, y); b = P(x, y + richtung_y * gr)
        r = gr * k
        kreuz = (a[0]-c[0])*(b[1]-c[1]) - (a[1]-c[1])*(b[0]-c[0])
        d = P(x + richtung_x * gr * 0.4, y + richtung_y * gr * 0.4)
        return (f'<path d="M{_z(a[0])},{_z(a[1])} A{_z(r)},{_z(r)} 0 0 {1 if kreuz > 0 else 0} {_z(b[0])},{_z(b[1])}" fill="none" stroke="{farbe}" stroke-width="2"/>'
                f'<circle cx="{_z(d[0])}" cy="{_z(d[1])}" r="{_z(max(2, k*0.09))}" fill="{farbe}"/>')
    return f

def winkel_mm(cx, cy, rx=1, ry=-1, r=4, farbe="#18222f"):
    """Rechter Winkel für Figuren in echter Größe (mm, y nach unten): Kreisbogen mit Punkt."""
    ax, ay, bx, by = cx + rx * r, cy, cx, cy + ry * r
    kreuz = (ax-cx)*(by-cy) - (ay-cy)*(bx-cx)
    return (f'<path d="M{_z(ax)},{_z(ay)} A{_z(r)},{_z(r)} 0 0 {1 if kreuz > 0 else 0} {_z(bx)},{_z(by)}" fill="none" stroke="{farbe}" stroke-width="0.4"/>'
            f'<circle cx="{_z(cx + rx*r*0.4)}" cy="{_z(cy + ry*r*0.4)}" r="0.45" fill="{farbe}"/>')

# ---------- Figuren in echter Größe (mm) für den Zettel: zum Nachmessen mit dem Geodreieck ----------
def dreieck_mm(g, h, v, beschr=None, hoehe=False, verlaengern=False, rand=6, extra=""):
    """Dreieck mit Grundseite g (cm) unten, Spitze bei x = v (cm), Höhe h (cm). Ausgabe in echter Größe."""
    xs = [0, g, v]
    xmin, xmax = min(xs + [0]), max(xs + [g])
    W = (xmax - xmin) * 10 + 2 * rand
    H = h * 10 + 2 * rand + 6
    ox = rand - xmin * 10
    A = (ox, rand + h * 10); B = (ox + g * 10, rand + h * 10); C = (ox + v * 10, rand)
    s = [f'<polygon points="{_z(A[0])},{_z(A[1])} {_z(B[0])},{_z(B[1])} {_z(C[0])},{_z(C[1])}" fill="{FLAECHE}" stroke="#18222f" stroke-width="0.5" stroke-linejoin="round"/>']
    if verlaengern:
        x0 = min(A[0], C[0]) - 3; x1 = max(B[0], C[0]) + 3
        s.append(f'<line x1="{_z(x0)}" y1="{_z(A[1])}" x2="{_z(x1)}" y2="{_z(A[1])}" stroke="#18222f" stroke-width="0.3" stroke-dasharray="1.5 1"/>')
    if hoehe:
        s.append(f'<line x1="{_z(C[0])}" y1="{_z(C[1])}" x2="{_z(C[0])}" y2="{_z(A[1])}" stroke="{ROT}" stroke-width="0.5" stroke-dasharray="1.5 1"/>')
    for (x, y), t in (beschr or []):
        s.append(f'<text x="{_z(x)}" y="{_z(y)}" font-size="3.6" font-weight="700" text-anchor="middle" fill="#18222f">{t}</text>')
    s.append(extra)
    return (f'<svg width="{_z(W)}mm" height="{_z(H)}mm" viewBox="0 0 {_z(W)} {_z(H)}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="Inter, sans-serif">{"".join(s)}</svg>'), (A, B, C)
