"""Generate the README figures in docs/images/.

Run from the repository root:  python docs/build_figures.py
Standard library only. The figures are plain SVG text, so changes show up in git diff.
"""
from pathlib import Path
from xml.sax.saxutils import escape
import csv
from textwrap import wrap

OUT = Path(__file__).resolve().parent / "images"
CATALOG = Path(__file__).resolve().parents[1] / "effects" / "effects.csv"
SANS = "Inter, 'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Mono', Consolas, Menlo, monospace"
P = dict(
    bg0="#0C121B", bg1="#172131", card="#101A26", line="#26364A", line2="#38506A",
    text="#F5F1E8", sub="#AEB9C8", mute="#73839A",
    amber="#F2B544", orange="#F28C38", coral="#EC7A5C", teal="#4FC1A6",
    blue="#79A6DA", violet="#A68AD6", grey="#8D9AAC", slate="#5F7088",
)
ARROWS = ("amber", "orange", "coral", "teal", "blue", "violet", "grey", "line2", "mute")


def tw(s, size, bold=False, mono=False):
    """Estimate text width (no font engine available)."""
    return len(s) * size * (0.61 if mono else 0.58 if bold else 0.53)


class Svg:
    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.body, self.defs = [], []

    def add(self, s):
        self.body.append(s)

    # primitives ---------------------------------------------------------
    def rect(self, x, y, w, h, rx=10, fill="none", stroke=None, sw=1.2, op=None,
             sop=None, shadow=False, dash=None):
        a = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"'
        if op is not None:
            a += f' fill-opacity="{op}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if sop is not None:
            a += f' stroke-opacity="{sop}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if shadow:
            a += ' filter="url(#sh)"'
        self.add(a + "/>")

    def text(self, x, y, s, size=13, weight=400, fill=None, anchor="start", ls=0,
             mono=False, op=None, rotate=None):
        fam = MONO if mono else SANS
        a = (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" '
             f'font-weight="{weight}" fill="{fill or P["text"]}" text-anchor="{anchor}"')
        if ls:
            a += f' letter-spacing="{ls}"'
        if op is not None:
            a += f' fill-opacity="{op}"'
        if rotate is not None:
            a += f' transform="rotate({rotate} {x:.1f} {y:.1f})"'
        self.add(a + ">" + escape(s) + "</text>")

    def line(self, x1, y1, x2, y2, color, w=1.6, dash=None, arrow=False, op=None):
        a = (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
             f'stroke="{P.get(color, color)}" stroke-width="{w}" stroke-linecap="round"')
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if op is not None:
            a += f' stroke-opacity="{op}"'
        if arrow:
            a += f' marker-end="url(#a-{color})"'
        self.add(a + "/>")

    def path(self, d, color, w=1.6, dash=None, arrow=False, fill="none", op=None):
        a = (f'<path d="{d}" fill="{fill}" stroke="{P.get(color, color)}" stroke-width="{w}" '
             'stroke-linecap="round" stroke-linejoin="round"')
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if op is not None:
            a += f' stroke-opacity="{op}"'
        if arrow:
            a += f' marker-end="url(#a-{color})"'
        self.add(a + "/>")

    def poly(self, pts, fill, op=None, stroke=None, sw=1):
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        a = f'<polygon points="{p}" fill="{fill}"'
        if op is not None:
            a += f' fill-opacity="{op}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.add(a + "/>")

    def circle(self, cx, cy, r, fill, stroke=None, sw=1.2, op=None):
        a = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}"'
        if op is not None:
            a += f' fill-opacity="{op}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.add(a + "/>")

    # components ---------------------------------------------------------
    def chip(self, x, y, label, color, size=11, h=22, mono=False, anchor="start", bold=True):
        w = tw(label, size, bold, mono) + 18
        x0 = x - w if anchor == "end" else x
        c = P[color]
        self.rect(x0, y, w, h, rx=h / 2, fill=c, op=0.13, stroke=c, sw=1, sop=0.55)
        self.text(x0 + w / 2, y + h / 2 + size * 0.36, label, size, 700 if bold else 500, c,
                  "middle", mono=mono)
        return w

    def diamond(self, cx, cy, r, color, stroke=None):
        self.poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], P[color],
                  stroke=stroke or P["bg0"], sw=2)

    def header(self, eyebrow, title, sub=None):
        self.rect(32, 30, 22, 3, rx=1.5, fill=P["amber"])
        self.text(64, 36, eyebrow, 11.5, 700, P["amber"], ls=1.6)
        self.text(32, 66, title, 20, 700)
        if sub:
            self.text(32, 90, sub, 13, 400, P["sub"])

    def save(self, name):
        marks = "".join(
            f'<marker id="a-{k}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="{P[k]}"/></marker>'
            for k in ARROWS)
        label = escape(self.label, {'"': "&quot;"})
        head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{label}">\n'
            f"<title>{escape(self.label)}</title>\n<defs>\n"
            f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P["bg0"]}"/>'
            f'<stop offset="1" stop-color="{P["bg1"]}"/></linearGradient>\n'
            '<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
            '<circle cx="1.5" cy="1.5" r="1" fill="#FFFFFF" fill-opacity="0.045"/></pattern>\n'
            '<filter id="sh" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="3" '
            'stdDeviation="4" flood-color="#000000" flood-opacity="0.32"/></filter>\n'
            f'<radialGradient id="glow"><stop offset="0" stop-color="{P["amber"]}" stop-opacity="0.13"/>'
            f'<stop offset="1" stop-color="{P["amber"]}" stop-opacity="0"/></radialGradient>\n'
            + marks + "\n" + "\n".join(self.defs) + "\n</defs>\n"
            f'<rect width="{self.w}" height="{self.h}" rx="18" fill="url(#bg)"/>\n'
            f'<rect width="{self.w}" height="{self.h}" rx="18" fill="url(#dots)"/>\n')
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(head + "\n".join(self.body) + "\n</svg>\n", encoding="utf-8")
        print("wrote", name)


def box(s, x, y, w, h, d, front, side, top):
    """Box in pseudo-perspective for the blockout scenes."""
    k = 0.6
    s.rect(x, y, w, h, rx=1.5, fill=front)
    s.poly([(x + w, y), (x + w + d, y - d * k), (x + w + d, y + h - d * k), (x + w, y + h)], side)
    s.poly([(x, y), (x + d, y - d * k), (x + w + d, y - d * k), (x + w, y)], top)


BUILD = ("#2A3A50", "#1E2B3C", "#3A4E66")
CAR = ("#79A6DA", "#557FB0", "#A2C3EA")


def blockout(s, x0, y0, w, h, scale=1.0, people=True):
    """Small low-poly scene: buildings, orange lead, grey extras, blue car."""
    hz = y0 + h * 0.52
    s.rect(x0, y0, w, h, rx=0, fill="#121C29")
    s.poly([(x0, hz), (x0 + w, hz), (x0 + w, y0 + h), (x0, y0 + h)], "#1A2738")
    vx = x0 + w / 2
    for i in range(-7, 8):
        xb = vx + i * w / 7
        t = 0.08
        s.line(vx + (xb - vx) * t, hz, xb, y0 + h, P["line"], 1, op=0.8)
    for f in (0.1, 0.27, 0.52, 0.85):
        yy = hz + (y0 + h - hz) * f
        s.line(x0, yy, x0 + w, yy, P["line"], 1, op=0.6)
    g = scale
    for bx, bw, bh in ((0.05, 0.13, 0.32), (0.22, 0.12, 0.42), (0.68, 0.14, 0.37), (0.86, 0.1, 0.26)):
        box(s, x0 + w * bx, hz - h * bh, w * bw, h * bh, 16 * g, *BUILD)
    if people:
        px, py = x0 + w * 0.49, hz + h * 0.06
        s.add(f'<ellipse cx="{px + 9 * g:.1f}" cy="{py + 54 * g:.1f}" rx="{16 * g:.1f}" ry="{4 * g:.1f}" fill="#000" fill-opacity="0.35"/>')
        s.rect(px, py, 18 * g, 54 * g, rx=9 * g, fill=P["orange"])
        s.circle(px + 9 * g, py - 10 * g, 9.5 * g, P["orange"])
        for qx, qy, qh in ((0.67, 0.02, 42), (0.3, 0.1, 38)):
            gx, gy = x0 + w * qx, hz + h * qy
            s.rect(gx, gy, 13 * g, qh * g, rx=6.5 * g, fill=P["grey"])
            s.circle(gx + 6.5 * g, gy - 8 * g, 7.2 * g, P["grey"])
        box(s, x0 + w * 0.74, y0 + h * 0.8, 72 * g, 24 * g, 14 * g, *CAR)


def lit(s, x0, y0, w, h):
    """The same scene as blockout(), finished: night street, lit windows, wet ground."""
    hz = y0 + h * 0.52
    s.defs.append('<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101B33"/>'
                  '<stop offset="0.7" stop-color="#5A3B5E"/><stop offset="1" stop-color="#E58A4E"/></linearGradient>')
    s.defs.append('<linearGradient id="wet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A553F"/>'
                  '<stop offset="0.35" stop-color="#2B2438"/><stop offset="1" stop-color="#0D121D"/></linearGradient>')
    s.defs.append('<radialGradient id="sun"><stop offset="0" stop-color="#FFE3AE" stop-opacity="0.95"/>'
                  '<stop offset="0.25" stop-color="#F7A95B" stop-opacity="0.55"/><stop offset="1" stop-color="#F28C38" stop-opacity="0"/></radialGradient>')
    s.defs.append('<linearGradient id="beam" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#FFE9B8" stop-opacity="0.55"/>'
                  '<stop offset="1" stop-color="#FFE9B8" stop-opacity="0"/></linearGradient>')
    s.rect(x0, y0, w, h * 0.53, rx=0, fill="url(#sky)")
    s.rect(x0, hz, w, h * 0.48, rx=0, fill="url(#wet)")
    s.circle(x0 + w * 0.5, hz - 6, 120, "url(#sun)")
    for bi, (bx, bw, bh) in enumerate(((0.05, 0.13, 0.32), (0.22, 0.12, 0.42), (0.68, 0.14, 0.37), (0.86, 0.1, 0.26))):
        X, B, T = x0 + w * bx, w * bw, h * bh
        box(s, X, hz - T, B, T, 16, "#1B1D30", "#4A3340" if bi < 2 else "#11131F", "#2B2A42")
        for r in range(int(T // 17)):
            for c in range(4):
                on = (r * 3 + c * 5 + bi * 2) % 4 != 0
                s.rect(X + 6 + c * (B - 10) / 4, hz - T + 8 + r * 17, 7, 9, rx=1,
                       fill="#FFD27A" if on else "#2A2C44", op=0.9 if on else 1)
        s.rect(X, hz, B, T * 0.5, rx=0, fill="#0B0E18", op=0.3)
    s.rect(x0 + w * 0.46, hz, w * 0.09, h * 0.4, rx=0, fill="#F7B469", op=0.2)
    px, py = x0 + w * 0.49, hz + h * 0.06
    s.poly([(px + 2, py + 54), (px + 16, py + 54), (px + 26, py + 100), (px - 8, py + 100)], "#000000", op=0.35)
    s.path(f"M {px + 3} {py + 54} L {px + 5} {py + 26} L {px + 1} {py + 8} Q {px + 9} {py - 2} {px + 17} {py + 8} "
           f"L {px + 13} {py + 26} L {px + 15} {py + 54} L {px + 10} {py + 54} L {px + 9} {py + 32} L {px + 8} {py + 54} Z",
           "#F7A95B", 1.2, fill="#1A1420")
    s.circle(px + 9, py - 9, 7.5, "#1A1420", stroke="#F7A95B")
    for qx, qy, qh in ((0.67, 0.02, 42), (0.3, 0.1, 38)):
        gx, gy = x0 + w * qx, hz + h * qy
        s.rect(gx + 1, gy, 11, qh, rx=5, fill="#141624", stroke="#8E5A4A", sw=0.8)
        s.circle(gx + 6.5, gy - 7, 6, "#141624", stroke="#8E5A4A", sw=0.8)
    cx, cy = x0 + w * 0.74, y0 + h * 0.8
    s.poly([(cx, cy + 8), (cx - 150, cy - 6), (cx - 150, cy + 40), (cx, cy + 16)], "url(#beam)")
    s.path(f"M {cx} {cy + 22} L {cx} {cy + 6} Q {cx + 10} {cy + 1} {cx + 20} {cy} L {cx + 30} {cy - 12} L {cx + 58} {cy - 12} "
           f"L {cx + 70} {cy} L {cx + 84} {cy + 3} L {cx + 86} {cy + 22} Z", "#8FB4E6", 1.2, fill="#1D3557")
    s.poly([(cx + 23, cy - 1), (cx + 32, cy - 10), (cx + 56, cy - 10), (cx + 66, cy - 1)], "#F0B270", op=0.55)
    for wx in (16, 68):
        s.circle(cx + wx, cy + 22, 7.5, "#05070B", stroke="#5F7088", sw=2)
    s.circle(cx + 2, cy + 10, 3, "#FFF3CF")
    s.circle(cx + 85, cy + 9, 2.2, "#FF5B45")


# ----------------------------------------------------------------------------
def banner():
    s = Svg(1280, 400, "Cinema Studio, a filmmaking skill for Claude Code: the same shot as a grey box and as a finished frame")
    s.circle(985, 200, 320, "url(#glow)")
    s.rect(64, 84, 24, 3, rx=1.5, fill=P["amber"])
    s.text(98, 90, "A SKILL FOR CLAUDE CODE", 12, 700, P["amber"], ls=2)
    s.text(60, 166, "Cinema Studio", 66, 800, ls=-1)
    s.text(64, 212, "Test the shot in grey. Render once.", 24, 600)
    s.text(64, 242, "A film crew that takes your idea to a checked video.", 18, 400, P["sub"])
    x = 64
    for label, c in (("11 roles", "amber"), ("5 approval gates", "orange"), ("100 techniques", "violet"),
                     ("Measured QA", "teal")):
        x += s.chip(x, 272, label, c, size=13, h=30) + 10
    s.text(64, 350, "BLENDER · PYTHON · FFMPEG · OPEN SOURCE", 11.5, 700, P["mute"], ls=1.5)

    vx, vy, vw, vh = 730, 64, 490, 262
    # the wipe: grey box on the left, finished frame on the right; without animation it rests in the middle
    mid = vx + vw / 2
    ease = 'calcMode="spline" keyTimes="0;0.12;0.44;0.56;0.88;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1;.45 0 .55 1;.45 0 .55 1"'
    stops = (mid, mid, vx + 34, vx + 34, vx + vw - 34, mid)

    def anim(attr, vals):
        v = ";".join(f"{a:.0f}" for a in vals)
        return f'<animate attributeName="{attr}" dur="12s" repeatCount="indefinite" {ease} values="{v}"/>'

    s.defs.append(f'<clipPath id="vf"><rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="8"/></clipPath>')
    s.defs.append(f'<clipPath id="fin"><rect x="{mid}" y="{vy}" width="{vw}" height="{vh}">{anim("x", stops)}</rect></clipPath>')
    s.add('<g clip-path="url(#vf)">')
    blockout(s, vx, vy, vw, vh)
    s.path("M 752 306 C 840 252, 905 312, 985 292 S 1135 236, 1196 252", "amber", 2, dash="6 6")
    for (cx, cy), lab in (((752, 306), "F001"), ((985, 292), "F045"), ((1196, 252), "F090")):
        s.diamond(cx, cy, 6, "amber")
        s.text(cx + (4 if lab == "F001" else 0), cy + (22 if lab == "F045" else -13), lab, 10.5, 700, P["amber"], "middle", mono=True)
    s.add('<g clip-path="url(#fin)">')
    lit(s, vx, vy, vw, vh)
    s.add("</g>")
    s.add(f'<g><animateTransform attributeName="transform" type="translate" dur="12s" repeatCount="indefinite" {ease} '
          f'values="{";".join(f"{a - mid:.0f} 0" for a in stops)}"/>')
    s.line(mid, vy, mid, vy + vh, "amber", 2)
    s.circle(mid, vy + vh / 2, 13, P["bg0"], stroke=P["amber"], sw=2)
    s.path(f"M {mid - 3} {vy + vh / 2 - 5} l -5 5 l 5 5 M {mid + 3} {vy + vh / 2 - 5} l 5 5 l -5 5", "amber", 1.8)
    s.add("</g></g>")
    s.rect(vx, vy, vw, vh, rx=8, stroke=P["line2"], sw=1.5)
    for i in (1, 2):
        s.line(vx + vw * i / 3, vy, vx + vw * i / 3, vy + vh, "#FFFFFF", 1, dash="2 6", op=0.12)
        s.line(vx, vy + vh * i / 3, vx + vw, vy + vh * i / 3, "#FFFFFF", 1, dash="2 6", op=0.12)
    L = 18
    for cx, cy, dx, dy in ((vx, vy, 1, 1), (vx + vw, vy, -1, 1), (vx, vy + vh, 1, -1), (vx + vw, vy + vh, -1, -1)):
        s.path(f"M {cx + dx * 6} {cy + dy * (6 + L)} L {cx + dx * 6} {cy + dy * 6} L {cx + dx * (6 + L)} {cy + dy * 6}",
               "amber", 2.5)
    for tx, lab, anchor in ((750, "GREY BOX", "start"), (1200, "FINAL", "end")):
        w = tw(lab, 11, True, True) + 14
        s.rect(tx if anchor == "start" else tx - w, 78, w, 20, rx=5, fill="#090E15", op=0.72)
        s.text(tx + (7 if anchor == "start" else -7), 92, lab, 11, 700, P["text"], anchor, mono=True)
    # film strip: one frame per crew stage
    s.rect(730, 342, 490, 38, rx=6, fill="#090E15", stroke=P["line"])
    for i in range(34):
        s.rect(736 + i * 14.3, 346, 7, 4, rx=1, fill=P["line2"])
        s.rect(736 + i * 14.3, 372, 7, 4, rx=1, fill=P["line2"])
    for i, (lab, c) in enumerate((("BRIEF", "amber"), ("SHOTS", "orange"), ("PREVIS", "coral"), ("RENDER", "violet"),
                                  ("EDIT", "blue"), ("QA", "teal"))):
        fx = 736 + i * 81
        s.rect(fx, 353, 74, 16, rx=2, fill=P[c], op=0.16, stroke=P[c], sw=1, sop=0.5)
        s.text(fx + 37, 364.5, lab, 9.5, 700, P[c], "middle", ls=0.8)
    s.save("banner.svg")


def skill():
    """What a session looks like: the request on the left, the five approval gates on the right."""
    s = Svg(1000, 520, "How the skill works: one request, a short interview, five approval gates, a checked film")
    s.header("THE SKILL", "One sentence in, a checked film out",
             "It works on its own between gates, and stops at each one until you say yes.")
    x, y, w, h = 24, 116, 430, 380
    s.rect(x, y, w, h, 12, fill="#0A1018", stroke=P["line2"], shadow=True)
    s.line(x, y + 34, x + w, y + 34, P["line"], 1)
    for i, c in enumerate(("coral", "amber", "teal")):
        s.circle(x + 20 + i * 16, y + 17, 4.5, P[c], op=0.8)
    s.text(x + w / 2, y + 21.5, "example session", 11, 500, P["mute"], "middle", mono=True)
    talk = [("you", ["Make a 15-second reel of our", "espresso machine."]),
            ("skill", ["Who is it for, and what should they do?", "Is the machine at rest, or pulling a shot?"]),
            ("you", ["Café owners. It pulls a shot.", "They should book a demo."]),
            ("skill", ["Story and shot table ready. Is this the film?"]),
            ("you", ["Yes."]),
            ("skill", ["Grey-box playblast ready, 450 frames.", "Camera and timing right?"])]
    yy = y + 62
    for who, lines in talk:
        c = "amber" if who == "you" else "teal"
        s.text(x + 20, yy, who, 12, 700, P[c], mono=True)
        for l in lines:
            s.text(x + 74, yy, l, 12.8, 500 if who == "you" else 400, P["text"] if who == "you" else P["sub"])
            yy += 19
        yy += 17
    s.rect(x + 74, yy - 14, 8, 15, rx=1, fill=P["amber"])
    gates = [("1", "Story", "treatment and shot table", "Is this the film?", "amber"),
             ("2", "Grey box", "playblast with frame numbers", "Camera and timing right?", "coral"),
             ("3", "Look", "one finished still per key shot", "Light, materials, brand right?", "violet"),
             ("4", "Spend", "exact cost, model and takes", "Worth paying for?", "blue"),
             ("5", "Release", "final file and QA report", "Does it go out?", "teal")]
    gx, gw, gh = 540, 436, 66
    s.path(f"M {x + w + 4} {y + h / 2} C {x + w + 34} {y + h / 2}, {x + w + 14} {y + gh / 2}, {gx - 36} {y + gh / 2}", "line2", 1.8)
    s.line(gx - 22, y + gh / 2, gx - 22, y + 4 * 78.5 + gh / 2, "line2", 1.8)
    for i, (n, name, show, ask, c) in enumerate(gates):
        gy = y + i * 78.5
        s.rect(gx, gy, gw, gh, 12, fill=P["card"], stroke=P["line2"], shadow=True)
        s.rect(gx, gy + 14, 3, gh - 28, rx=1.5, fill=P[c])
        s.diamond(gx - 22, gy + gh / 2, 14, c)
        s.text(gx - 22, gy + gh / 2 + 4.5, n, 12, 800, P["bg0"], "middle", mono=True)
        s.text(gx + 20, gy + 28, name, 16, 700)
        s.text(gx + 20, gy + 49, show, 12.5, 400, P["sub"])
        s.text(gx + gw - 18, gy + gh / 2 + 4.5, ask, 12.5, 600, P[c], "end")
    s.save("diagram-skill.svg")


def stage(s, x, y, w, h, num, label, title, lines, chips, accent):
    s.rect(x, y, w, h, 12, fill=P["card"], stroke=P["line2"], shadow=True)
    s.rect(x, y + 14, 3, 26, rx=1.5, fill=P[accent])
    s.text(x + 18, y + 31, num, 12, 700, P["amber"], mono=True)
    s.text(x + 46, y + 31, label, 11, 700, P["mute"], ls=1.6)
    s.text(x + 18, y + 59, title, 17, 700)
    for i, t in enumerate(lines):
        yy = y + 86 + i * 21
        s.circle(x + 22, yy - 4.5, 2.5, P[accent])
        s.text(x + 32, yy, t, 13, 400, P["sub"])
    cx = x + 18
    for c in chips:
        cx += s.chip(cx, y + h - 36, c, accent, size=11, mono=True, bold=False) + 6


def process():
    s = Svg(1000, 640, "Six-step process: brief, direction, previs, render, edit, QA")
    s.header("PROCESS", "From the brief to delivery, one verified step at a time")
    W, H = 290, 186
    X = (32, 355, 678)
    Y = (104, 362)
    data = [
        ("01", "BRIEF", "Understand the film", ["The story as the viewer feels it", "One to three questions at a time",
                                                "Decisions and assumptions apart"], ["director"], "amber"),
        ("02", "DIRECTION", "Treatment and shot list", ["Observable actions and ending", "Axis, lens and frame per cut",
                                                         "Silent animatic"], ["shotlist.json"], "orange"),
        ("03", "PREVIS", "Grey-box test", ["Cubes, silhouettes and a camera", "Timing locked with markers",
                                          "Playblast before rendering"], ["timeline.py", "blender"], "coral"),
        ("04", "RENDER", "The shortest path", ["Film, capture, render or guided AI", "One main technique per scene",
                                               "Sources and licenses logged"], ["look", "live-action", "web-capture"], "violet"),
        ("05", "EDIT", "Pacing, graphics and sound", ["Events realigned at every cut", "9:16 recomposed, never cropped",
                                                      "Separate stems at 48 kHz"], ["editor", "sound"], "blue"),
        ("06", "QA", "Delivery check", ["Format, cadence and audio measured", "−14 LUFS, −1.5 dBTP peak",
                                        "Expected, observed, evidence"], ["check_export.py", "qa"], "teal"),
    ]
    pos = [(X[0], Y[0]), (X[1], Y[0]), (X[2], Y[0]), (X[2], Y[1]), (X[1], Y[1]), (X[0], Y[1])]
    for (x, y), d in zip(pos, data):
        stage(s, x, y, W, H, *d)
    my = Y[0] + H / 2
    s.line(X[0] + W + 3, my, X[1] - 4, my, "line2", 1.8, arrow=True)
    s.line(X[1] + W + 3, my, X[2] - 4, my, "amber", 1.8, arrow=True)
    s.diamond((X[1] + W + X[2]) / 2 - 2, my, 6, "amber")
    cx = X[2] + W / 2 - 30
    mid = (Y[0] + H + Y[1]) / 2
    s.line(cx, Y[0] + H + 3, cx, Y[1] - 4, "amber", 1.8, arrow=True)
    s.diamond(cx, mid, 6, "amber")
    s.text(cx - 16, mid + 4, "movement, look and budget approved", 11.5, 500, P["sub"], "end")
    s.line(cx + 60, Y[1] - 3, cx + 60, Y[0] + H + 4, "coral", 1.6, dash="5 5", arrow=True)
    s.text(cx + 72, mid - 3, "wrong movement:", 11, 600, P["coral"])
    s.text(cx + 72, mid + 12, "back to the set", 11, 600, P["coral"])
    my2 = Y[1] + H / 2
    s.line(X[2] - 3, my2, X[1] + W + 4, my2, "line2", 1.8, arrow=True)
    s.line(X[1] - 3, my2, X[0] + W + 4, my2, "line2", 1.8, arrow=True)
    x0 = X[0] + W / 2
    s.line(x0, Y[1] + H + 3, x0, 574, "amber", 1.8, arrow=True)
    s.rect(32, 578, 936, 40, rx=10, fill=P["amber"], op=0.08, stroke=P["amber"], sw=1, sop=0.45)
    s.diamond(56, 598, 6, "amber")
    s.text(72, 603, "The owner decides: story, movement, look, budget and release.", 13, 600, P["text"])
    s.text(952, 603, "delivery: master, versions, sources, licenses, limits", 12, 400, P["sub"], "end")
    s.save("diagram-process.svg")


def roles():
    s = Svg(1000, 610, "Team: the owner coordinates eleven roles grouped into story, scene, image and delivery")
    s.header("TEAM", "Eleven roles, coordinated by the owner")
    s.rect(330, 92, 340, 72, 12, fill=P["card"], stroke=P["amber"], sw=1.5, shadow=True)
    s.text(500, 120, "Owner", 18, 700, anchor="middle")
    s.text(500, 140, "decides, assigns files and approves", 12.5, 400, P["sub"], "middle")
    s.text(500, 156, "team.json", 10.5, 400, P["amber"], "middle", mono=True)
    groups = [
        ("STORY", "amber", [("director", "Direction", "Creative interview, scenes", "and camera movement",
                             "shotlist · animatic"),
                            ("creative", "Concept and copy", "Guards the idea, writes", "copy and call to action",
                             "concepts · copy"),
                            ("social", "Social research", "Studies references and", "drafts publishing posts",
                             "analysis · drafts")]),
        ("SCENE", "orange", [("blender", "Scene and animation", "Set to scale, proxies,", "weight, contacts, camera",
                              ".blend · playblast"),
                             ("native-previs", "C++ previs", "Fixed-step poses, only", "if the brief needs it",
                              "source · px error"),
                             ("web-capture", "Viewer capture", "Isolated Three.js/WebGPU,", "poses and UI from timeline",
                              "frames · pose log")]),
        ("IMAGE", "violet", [("look", "Light and materials", "Motivated light, PBR,", "separate passes, continuity",
                              "EXR · composite"),
                             ("live-action", "Shoots and AI video", "Permits, lenses, reference", "clips, provenance and cost",
                              "footage · records")]),
        ("DELIVERY", "teal", [("editor", "Editing", "Pacing, graphics, audio", "cues and formats",
                               "master · 9:16"),
                              ("sound", "Sound design", "Event list, voices, mix", "and licensed effects",
                               "mix · stems"),
                              ("qa", "Independent QA", "Reopens every export, flags", "the exact frame",
                               "expected · observed")]),
    ]
    W, G = 226, 16
    xs = [24 + i * (W + G) for i in range(4)]
    s.line(500, 164, 500, 186, "line2", 1.6)
    s.line(xs[0] + W / 2, 186, xs[3] + W / 2, 186, "line2", 1.6)
    for x, (name, c, members) in zip(xs, groups):
        s.line(x + W / 2, 186, x + W / 2, 202, "line2", 1.6, arrow=True)
        s.rect(x, 206, W, 34, 10, fill=P[c], op=0.12, stroke=P[c], sw=1.2, sop=0.6)
        s.text(x + W / 2, 228, name, 12, 700, P[c], "middle", ls=1.8)
        y = 254
        s.line(x + 10, 240, x + 10, y + (len(members) - 1) * 112 + 50, P[c], 1.4, op=0.5)
        for rid, title, l1, l2, out in members:
            s.line(x + 10, y + 50, x + 18, y + 50, P[c], 1.4, op=0.5)
            s.rect(x + 18, y, W - 18, 100, 10, fill=P["card"], stroke=P["line2"], shadow=True)
            s.text(x + 32, y + 22, rid, 11.5, 700, P[c], mono=True)
            s.text(x + 32, y + 42, title, 14, 700)
            s.text(x + 32, y + 61, l1, 12, 400, P["sub"])
            s.text(x + 32, y + 76, l2, 12, 400, P["sub"])
            s.text(x + 32, y + 92, "→ " + out, 11, 500, P["mute"], mono=True)
            y += 112
    s.save("diagram-roles.svg")


def paths():
    s = Svg(1000, 590, "Choosing the technique for each shot: five questions, five techniques")
    s.header("PATHS", "Which technique for each shot",
             "Pick the shortest path. One main technique per scene; the alternatives are optional.")
    rows = [
        ("Can the real subject be filmed?", "place, people or product, with permits",
         "Live action", "Permits, lens, white balance, scale and room sound", ["live-action"], "blue"),
        ("Is there already a 3D viewer in the browser?", "the product is web software",
         "Viewer capture", "Frozen clock, one pose per frame, live UI", ["web-capture"], "teal"),
        ("Do shapes, brand and materials matter?", "the machine must stay the real one",
         "Physical render in Blender", "Cycles, motivated light, depth of field, faithful model",
         ["blender", "look"], "orange"),
        ("Does it need people or places you cannot film?", "and nothing in it must stay exact",
         "Guided AI video", "Led by the grey-box clip; cost approved before every take",
         ["prompt library"], "violet"),
        ("Are you only testing timing and camera?", "before any final render",
         "Previs", "Workbench or EEVEE at 960×540, or fixed-step C++", ["native-previs"], "coral"),
    ]
    y = 116
    for i, (q, qs, t, d, chips, c) in enumerate(rows):
        s.rect(24, y, 420, 76, 12, fill=P["card"], stroke=P["line2"], shadow=True)
        s.circle(56, y + 38, 15, P["amber"], op=0.15)
        s.text(56, y + 43, str(i + 1), 14, 700, P["amber"], "middle", mono=True)
        s.text(84, y + 33, q, 14.5, 700)
        s.text(84, y + 54, qs, 12.5, 400, P["sub"])
        s.line(446, y + 38, 516, y + 38, c, 1.8, arrow=True)
        s.text(481, y + 31, "yes", 11.5, 700, P[c], "middle")
        s.rect(520, y, 456, 76, 12, fill=P[c], op=0.08, stroke=P[c], sw=1.3, sop=0.7, shadow=True)
        s.rect(520, y + 14, 3, 48, rx=1.5, fill=P[c])
        s.text(540, y + 33, t, 16, 700)
        s.text(540, y + 56, d, 12.5, 400, P["sub"])
        cx = 962
        for ch in reversed(chips):
            cx -= s.chip(cx, y + 15, ch, c, size=10.5, h=20, mono=True, bold=False, anchor="end") + 6
        if i < len(rows) - 1:
            s.line(56, y + 78, 56, y + 88, "mute", 1.5, arrow=True)
            s.text(66, y + 88, "no", 10.5, 600, P["mute"])
        y += 90
    s.save("diagram-paths.svg")


def effects():
    """Effects catalog: one card per category, counts read from effects/effects.csv."""
    with CATALOG.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    cats = {}
    for r in rows:
        cats.setdefault(r["category"], []).append(r)
    s = Svg(1000, 600, f"Effects catalog: {len(rows)} techniques in {len(cats)} categories, each with intent, direction and check")
    s.header("EFFECTS", f"{len(rows)} techniques in {len(cats)} categories",
             "Each entry has an intent, a direction to adapt and a check to run on the result.")
    colors = ("orange", "amber", "blue", "violet", "coral", "amber", "teal", "violet", "orange", "blue")
    W, H, G = 177.6, 150, 16
    for i, (name, items) in enumerate(cats.items()):
        c = colors[i % len(colors)]
        x, y = 24 + (i % 5) * (W + G), 116 + (i // 5) * (H + G)
        s.rect(x, y, W, H, 12, fill=P["card"], stroke=P["line2"], shadow=True)
        s.rect(x, y + 14, 3, 26, rx=1.5, fill=P[c])
        s.text(x + 16, y + 33, name, 15, 700)
        s.text(x + W - 14, y + 33, str(len(items)), 13, 700, P[c], "end", mono=True)
        for k, r in enumerate(items[:3]):
            yy = y + 64 + k * 21
            s.circle(x + 20, yy - 4.5, 2.5, P[c])
            s.text(x + 30, yy, r["technique"], 12, 400, P["sub"])
        s.text(x + 16, y + H - 14, f"+ {len(items) - 3} more", 11, 500, P["mute"], mono=True)

    # anatomy of one entry
    e = next(r for r in rows if r["technique"] == "Rack focus")
    y = 116 + 2 * (H + G) + 4
    s.rect(24, y, 952, 130, 12, fill=P["amber"], op=0.06, stroke=P["amber"], sw=1.2, sop=0.5)
    s.text(44, y + 28, "ONE ENTRY", 11, 700, P["mute"], ls=1.6)
    s.text(44, y + 56, e["technique"], 17, 700)
    s.chip(44, y + 70, e["category"].lower(), "amber", size=10.5, h=20, mono=True, bold=False)
    cols = ((250, "INTENT", wrap(e["intent"], 24)),
            (450, "DIRECTION TO ADAPT", wrap(e["direction"], 34)),
            (720, "CHECK", wrap(e["check"], 22)))
    for x, label, lines in cols:
        s.line(x - 16, y + 18, x - 16, y + 112, "line2", 1)
        s.text(x, y + 28, label, 11, 700, P["amber"], ls=1.4)
        for k, l in enumerate(lines):
            s.text(x, y + 56 + k * 19, l, 13, 400)
    s.text(958, y + 110, 'python scripts/search_effects.py "rack focus"', 11, 500, P["sub"], "end", mono=True)
    s.save("diagram-effects.svg")


STATUS = {"tested": "teal", "documented": "blue", "untested": "mute", "needs approval": "coral"}


def tools():
    cats = [
        ("3D and previs", "orange", [
            ("Blender 5.3", "scenes, camera and render", "GPL", "tested"),
            ("glTF-Blender-IO", "GLB exchange with the web", "Apache-2.0", "documented")]),
        ("Web and native", "teal", [
            ("three.js WebGPU", "viewer capture", "MIT", "documented"),
            ("raylib · raylib-cpp", "native C++ previs", "zlib", "untested"),
            ("Dawn", "WGSL shader parity", "BSD", "untested")]),
        ("Editing and analysis", "blue", [
            ("FFmpeg · ffprobe", "master and checks", "LGPL/GPL", "tested"),
            ("Remotion", "programmable graphics", "own license", "documented"),
            ("Whisper", "speech transcription", "MIT", "documented"),
            ("Filmsupply", "stock footage", "paid", "needs approval")]),
        ("Sound", "amber", [
            ("Mixkit", "effects for a first listen", "Mixkit", "documented")]),
        ("AI video and voice", "violet", [
            ("Seedance", "guided video clips", "paid", "needs approval"),
            ("ElevenLabs", "synthetic voices", "paid", "needs approval")]),
    ]
    RH, CG = 34, 18
    n = sum(len(c[2]) for c in cats)
    top = 132
    H = top + n * RH + (len(cats) - 1) * CG + 34
    s = Svg(1000, H, "Tool tree: categories, use, indicative license and test status")
    s.header("TOOLS", "The tools this project uses, with license and status")
    lx = 976
    for k in reversed(list(STATUS)):
        lx -= s.chip(lx, 80, k, STATUS[k], size=10.5, h=20, anchor="end") + 6
    y = top
    spans = []
    for name, c, items in cats:
        y_first = y + RH / 2
        y_last = y + (len(items) - 1) * RH + RH / 2
        cy = (y_first + y_last) / 2
        spans.append(cy)
        s.rect(150, cy - 18, 208, 36, 10, fill=P[c], op=0.12, stroke=P[c], sw=1.2, sop=0.65)
        s.text(166, cy + 5, name, 13.5, 700, P[c])
        s.line(372, y_first, 372, y_last, P[c], 1.4, op=0.6)
        s.line(358, cy, 372, cy, P[c], 1.4, op=0.6)
        for i, (tool, use, lic, st) in enumerate(items):
            yy = y + i * RH + RH / 2
            s.line(372, yy, 392, yy, P[c], 1.4, op=0.6)
            s.circle(396, yy, 3.5, P[c])
            s.rect(408, yy - 14, 568, 28, 8, fill=P["card"], stroke=P["line"], sw=1)
            s.text(420, yy + 4.5, tool, 13.5, 700)
            s.text(578, yy + 4.5, use, 12.5, 400, P["sub"])
            s.chip(758, yy - 10, lic, "grey", size=10.5, h=20, mono=True, bold=False)
            s.chip(970, yy - 10, st, STATUS[st], size=10.5, h=20, anchor="end")
        y += len(items) * RH + CG
    s.rect(24, (spans[0] + spans[-1]) / 2 - 22, 104, 44, 12, fill=P["card"], stroke=P["amber"], sw=1.5, shadow=True)
    s.text(76, (spans[0] + spans[-1]) / 2 + 5, "cinema-studio", 11.5, 700, P["amber"], "middle", mono=True)
    s.line(128, (spans[0] + spans[-1]) / 2, 140, (spans[0] + spans[-1]) / 2, "line2", 1.6)
    s.line(140, spans[0], 140, spans[-1], "line2", 1.6)
    for cy in spans:
        s.line(140, cy, 148, cy, "line2", 1.6)
    s.text(976, H - 14, "Licenses are indicative: confirm them against a pinned commit and version before importing.",
           11, 400, P["mute"], "end")
    s.save("diagram-tools.svg")


def checks():
    s = Svg(1000, 470, "Checks: timeline markers, camera crossing, export check")
    s.header("CHECKS", "Three runnable checks, with the expected result")
    W, Y, H = 304, 104, 340
    xs = (24, 348, 672)
    titles = (("timeline.py", "Timing markers", "amber"), ("check_camera.py", "Camera crossing", "orange"),
              ("check_export.py", "Export check", "teal"))
    for x, (f, t, c) in zip(xs, titles):
        s.rect(x, Y, W, H, 12, fill=P["card"], stroke=P["line2"], shadow=True)
        s.text(x + 18, Y + 30, f, 12.5, 700, P[c], mono=True)
        s.text(x + 18, Y + 54, t, 16, 700)

    # A: timeline
    x = xs[0]
    s.rect(x + 18, Y + 72, W - 36, 58, 8, fill="#0A1018", stroke=P["line"], sw=1)
    for k, l in enumerate(('{"fps":24, "duration":5,', ' "events":[[0,"Entry"],', '  [2.5,"Contact"],[4,"Exit"]]}')):
        s.text(x + 28, Y + 92 + k * 15, l, 10.5, 400, P["sub"], mono=True)
    rx0, rx1, ry = x + 28, x + W - 28, Y + 196
    s.line(rx0, ry, rx1, ry, "line2", 2)
    for f in range(0, 121, 12):
        xx = rx0 + (rx1 - rx0) * (max(f, 1) - 1) / 119
        s.line(xx, ry - 5, xx, ry + 5, "line2", 1)
        if f % 24 == 0:
            s.text(xx, ry + 20, str(max(f, 1)), 10, 400, P["mute"], "middle", mono=True)
    for fr, lab in ((1, "Entry"), (61, "Contact"), (97, "Exit")):
        xx = rx0 + (rx1 - rx0) * (fr - 1) / 119
        s.diamond(xx, ry - 18, 6, "amber")
        s.line(xx, ry - 12, xx, ry, "amber", 1.4)
        s.text(xx, ry - 30, lab, 10.5, 600, P["text"], "middle" if fr > 1 else "start")
    s.text(x + 18, Y + 248, "frame = 1 + round(t × fps)", 11.5, 600, P["amber"], mono=True)
    s.text(x + 18, Y + 268, "last frame = round(duration × fps)", 11.5, 400, P["sub"], mono=True)
    s.rect(x + 18, Y + 290, W - 36, 30, 8, fill=P["teal"], op=0.12, stroke=P["teal"], sw=1, sop=0.6)
    s.text(x + 30, Y + 310, "PASS 120 frames 3 markers", 11.5, 700, P["teal"], mono=True)

    # B: camera
    x = xs[1]
    px0, px1, py0, py1 = x + 40, x + W - 20, Y + 78, Y + 232
    s.line(px0, py1, px1, py1, "line2", 1.2)
    s.line(px0, py0, px0, py1, "line2", 1.2)

    def mx(f):
        return px0 + (px1 - px0) * f / 89

    def my(v):
        return py1 - (py1 - py0) * (v + 3) / 5

    s.line(px0, my(0), px1, my(0), "mute", 1, dash="3 4")
    s.text(px0 - 6, my(0) + 4, "0", 10, 400, P["mute"], "end", mono=True)
    s.text(px0 - 6, my(2) + 4, "+2", 10, 400, P["mute"], "end", mono=True)
    s.text(px0 - 6, my(-3) + 4, "−3", 10, 400, P["mute"], "end", mono=True)
    s.text(px0 - 26, (py0 + py1) / 2, "camera Y (m)", 10, 500, P["mute"], "middle", rotate=-90)
    m = 0.084
    pts = []
    for f in range(0, 90):
        if f <= 45:
            t = f / 45
            h00, h10, h01, h11 = 2 * t**3 - 3 * t**2 + 1, t**3 - 2 * t**2 + t, -2 * t**3 + 3 * t**2, t**3 - t**2
            v = h00 * -3 + h01 * 0 + h11 * 45 * m + h10 * 0
        else:
            t = (f - 45) / 44
            h00, h10, h01, h11 = 2 * t**3 - 3 * t**2 + 1, t**3 - 2 * t**2 + t, -2 * t**3 + 3 * t**2, t**3 - t**2
            v = h00 * 0 + h10 * 44 * m + h01 * 2
        pts.append(f"{mx(f):.1f},{my(v):.1f}")
    s.path("M " + " L ".join(pts), "orange", 2.2)
    for f, v in ((0, -3), (45, 0), (89, 2)):
        s.diamond(mx(f), my(v), 5, "orange")
    for f in (44, 45, 46):
        s.circle(mx(f), my((f - 45) * m), 3, P["amber"])
    s.text(mx(45) + 10, my(0) + 18, "Y = 0 at frame 45 (1.5 s)", 10.5, 600, P["amber"])
    for f in (0, 45, 89):
        s.text(mx(f), py1 + 16, str(f), 10, 400, P["mute"], "middle", mono=True)
    s.text(x + 18, Y + 276, "Samples at frames 44, 45 and 46:", 11.5, 400, P["sub"])
    s.text(x + 18, Y + 293, "negative, zero and positive.", 11.5, 400, P["sub"])
    s.rect(x + 18, Y + 302, W - 36, 26, 8, fill=P["teal"], op=0.12, stroke=P["teal"], sw=1, sop=0.6)
    s.text(x + 30, Y + 320, "Camera PASS [-0.085, 0.0, 0.083]", 10.5, 700, P["teal"], mono=True)

    # C: export
    x = xs[2]
    for k, (lab, val) in enumerate((("size", "1920×1080"), ("frames", "exact count"),
                                    ("cadence", "±1 ms per frame"), ("audio", "with --audio"))):
        yy = Y + 88 + k * 28
        s.circle(x + 28, yy - 4, 8, P["teal"], op=0.18)
        s.path(f"M {x + 24} {yy - 4} L {x + 27} {yy - 1} L {x + 32.5} {yy - 8}", "teal", 1.8)
        s.text(x + 44, yy + 0.5, lab, 13, 600)
        s.text(x + W - 18, yy + 0.5, val, 11.5, 400, P["sub"], "end", mono=True)
    lx0, lx1, ly = x + 18, x + W - 18, Y + 222
    s.text(x + 18, Y + 206, "Social loudness target after AAC", 11.5, 600, P["sub"])
    s.defs.append(f'<linearGradient id="meter" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P["teal"]}"/>'
                  f'<stop offset="0.75" stop-color="{P["amber"]}"/><stop offset="1" stop-color="{P["coral"]}"/></linearGradient>')
    s.rect(lx0, ly, lx1 - lx0, 12, rx=6, fill="url(#meter)", op=0.85)

    def lx(db):
        return lx0 + (lx1 - lx0) * (db + 30) / 30

    for db, lab, col in ((-14, "−14 LUFS", "amber"), (-1.5, "−1.5 dBTP", "coral")):
        s.line(lx(db), ly - 6, lx(db), ly + 18, P[col], 2)
        s.text(lx(db), ly + 32, lab, 10.5, 700, P[col], "middle", mono=True)
    s.text(lx0, ly + 32, "−30", 10, 400, P["mute"], mono=True)
    s.rect(x + 18, Y + 290, W - 36, 30, 8, fill=P["teal"], op=0.12, stroke=P["teal"], sw=1, sop=0.6)
    s.text(x + 30, Y + 310, '"errors": [] · exit 0', 11.5, 700, P["teal"], mono=True)
    s.save("diagram-checks.svg")


if __name__ == "__main__":
    banner()
    skill()
    process()
    roles()
    paths()
    effects()
    tools()
    checks()
