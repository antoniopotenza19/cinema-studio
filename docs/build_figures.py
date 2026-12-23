"""Draw the README figures in docs/images/ as blueprint sheets.

Run from the repository root:  python docs/build_figures.py
Standard library only. The figures are plain SVG text, so changes show up in git diff.
"""
import csv
from pathlib import Path
from textwrap import wrap

from blueprint import AXIS, BLUE, HIDDEN, MED, THICK, THIN, Sheet

OUT = Path(__file__).resolve().parent / "images"
CATALOG = Path(__file__).resolve().parents[1] / "effects" / "effects.csv"
PROJECT = "Cinema Studio"


def banner():
    s = Sheet(1280, 400, "Cinema Studio, a filmmaking skill for Claude Code: side elevation of a grey-box set with camera, subject and field of view")
    s.border()
    s.text(64, 92, "A skill for Claude Code", 10.5)
    s.text(60, 172, "Cinema Studio", 50, b=True)
    s.line(64, 204, 560, 204)
    s.text(64, 240, "Test the shot in grey. Render once.", 14.5, b=True)
    s.text(64, 268, "A film crew that takes your idea to a checked video.", 11)
    s.text(64, 338, "11 roles, 5 approval gates, 100 techniques, measured QA", 9.4)

    g, ax = 318, 176  # ground line and optical axis
    s.line(650, g, 1240, g, THICK)
    s.hatch_rect(650, g, 590, 9, 9)
    for x, w, h, d in ((1010, 62, 186, 20), (1108, 84, 236, 22)):  # grey-box buildings
        y = g - h
        s.poly([(x, y), (x + d, y - 12), (x + w + d, y - 12), (x + w + d, g), (x + w, g), (x + w, y)], MED, True, BLUE)
        s.rect(x, y, w, h, THICK, BLUE)
        s.line(x + w, y, x + w + d, y - 12)
        s.hatch([(x + w, y), (x + w + d, y - 12), (x + w + d, g), (x + w, g)], 7)
    # subject: a grey-box mannequin
    s.circle(918, 188, 13, THICK, BLUE)
    s.path("M906 208H930Q937 208 937 216V262H930V318H920V268H916V318H906V262H899V216Q899 208 906 208Z", THICK, fill=BLUE)
    s.line(918, 164, 918, 330, THIN, AXIS)
    # camera on a tripod, on rails
    s.rect(690, 152, 62, 46, THICK, BLUE)
    s.circle(706, 136, 15, THICK, BLUE)
    s.circle(738, 136, 15, THICK, BLUE)
    for x in (706, 738):
        s.circle(x, 136, 4)
    s.poly([(752, 163), (768, 163), (780, 156), (780, 196), (768, 189), (752, 189)], THICK, True, BLUE)
    s.line(768, 163, 768, 189, THIN)
    s.rect(708, 198, 26, 12, THICK, BLUE)
    for x in (684, 721, 758):
        s.line(721, 210, x, 302, THICK)
    s.line(700, 262, 742, 262, THIN)
    s.rect(672, 302, 98, 7, THICK, BLUE)
    for x in (686, 756):
        s.circle(x, 313, 4.6, MED, BLUE)
    # optical axis, field of view, picture plane
    s.line(676, ax, 1000, ax, THIN, AXIS)
    s.line(780, ax, 990, 78, THIN)
    s.line(780, ax, 990, 274, THIN)
    s.line(990, 70, 990, 282, MED, HIDDEN)
    s.path("M838 149A64 64 0 0 1 838 203", THIN)
    s.text(796, 240, "field of view", 8.4)
    s.poly([(912, 180), (886, 66), (876, 66)], THIN)
    s.text(870, 70, "Subject", 9, "end", True)
    s.poly([(704, 128), (704, 82)], THIN)
    s.text(704, 74, "Camera", 9, "middle", True)
    s.text(1066, 56, "Set, grey box", 9, "middle", True)
    s.poly([(1066, 62), (1066, 120)], THIN)
    s.dim(780, 918, 346, "distance", 8.4, 328)
    s.save(OUT / "banner.svg")


def gate(s, x, y):
    """Gate valve on a vertical line."""
    s.poly([(x - 14, y - 15), (x + 14, y - 15), (x - 14, y + 15), (x + 14, y + 15)], THICK, True, BLUE)


def skill():
    s = Sheet(1000, 580, "How the skill works: one request, a short interview, five approval gates, a checked film")
    s.frame(PROJECT, "One sentence in, a checked film out", 1)
    s.text(44, 62, "Example session", 10, b=True)
    talk = (("You", ("Make a 15-second reel of our", "espresso machine.")),
            ("Skill", ("Who is it for, and what should they do?", "Is the machine at rest, or pulling a shot?")),
            ("You", ("Café owners. It pulls a shot.", "They should book a demo.")),
            ("Skill", ("Story and shot table ready. Is this the film?",)),
            ("You", ("Yes.",)),
            ("Skill", ("Grey-box playblast ready, 450 frames.", "Camera and timing right?")))
    y = s.table(44, 78, (64, 326), talk, rh=36, h=8.6)
    s.text(44, y + 28, "The skill works on its own between gates", 9)
    s.text(44, y + 46, "and stops at each one until you say yes.", 9)
    x = 506
    s.arrow([(434, 114), (x, 114), (x, 492)], THICK)
    s.text(566, 62, "Approval gate", 10, b=True)
    s.text(956, 62, "Question to you", 10, "end", True)
    gates = (("Story", "treatment and shot table", "Is this the film?"), ("Grey box", "playblast with frame numbers", "Camera and timing right?"),
             ("Look", "one finished still per key shot", "Light, materials, brand right?"), ("Spend", "exact cost, model and takes", "Worth paying for?"),
             ("Release", "final file and QA report", "Does it go out?"))
    for i, (t, u, q) in enumerate(gates):
        y = 150 + i * 72
        gate(s, x, y)
        s.balloon(546, y, i + 1)
        s.text(566, y - 2, t, 9.8, b=True)
        s.text(566, y + 15, u, 8.6)
        s.text(956, y + 4, q, 9, "end")
        if i < 4:
            s.line(534, y + 36, 956, y + 36, THIN)
    s.text(x, 512, "film", 9, "middle", True)
    s.save(OUT / "diagram-skill.svg")


def process():
    s = Sheet(1000, 600, "Six-step process: brief, direction, previs, render, edit, QA")
    s.frame(PROJECT, "From the brief to delivery", 2)
    W, H, X, Y = 268, 150, (44, 366, 688), (52, 286)
    data = (("Brief", ("The story as the viewer feels it", "One to three questions at a time", "Decisions and assumptions apart"), "director"),
            ("Direction", ("Observable actions and ending", "Axis, lens and frame per cut", "Silent animatic"), "shotlist.json"),
            ("Previs", ("Cubes, silhouettes and a camera", "Timing locked with markers", "Playblast before rendering"), "timeline.py, blender"),
            ("Render", ("Film, capture, render or guided AI", "One main technique per scene", "Sources and licenses logged"), "look, live-action, web-capture"),
            ("Edit", ("Events realigned at every cut", "9:16 recomposed, never cropped", "Separate stems at 48 kHz"), "editor, sound"),
            ("QA", ("Format, cadence and audio measured", "−14 LUFS, −1.5 dBTP peak", "Expected, observed, evidence"), "check_export.py, qa"))
    pos = [(X[0], Y[0]), (X[1], Y[0]), (X[2], Y[0]), (X[2], Y[1]), (X[1], Y[1]), (X[0], Y[1])]
    for i, ((x, y), (t, rows, tools)) in enumerate(zip(pos, data), 1):
        s.rect(x, y, W, H, THICK, BLUE)
        s.line(x, y + 36, x + W, y + 36, THIN)
        s.line(x, y + H - 30, x + W, y + H - 30, THIN)
        s.balloon(x + 20, y + 18, i, r=10)
        s.text(x + 40, y + 23, t, 10, b=True)
        s.lines(x + 14, y + 57, rows, 8.6, 20)
        s.text(x + 14, y + H - 11, tools, 8.4, b=True)
    for a in (0, 1):
        s.arrow([(X[a] + W, 127), (X[a + 1], 127)])
        s.arrow([(X[a + 1], 361), (X[a] + W, 361)])
    c = X[2] + 100
    s.arrow([(c, 202), (c, 286)], THICK)
    s.poly([(c - 15, 230), (c + 15, 230), (c - 15, 258), (c + 15, 258)], THICK, True, BLUE)
    s.text(c - 26, 241, "movement, look and", 8.6, "end")
    s.text(c - 26, 256, "budget approved", 8.6, "end")
    s.arrow([(c + 60, 286), (c + 60, 202)], MED, HIDDEN)
    s.text(c + 70, 241, "wrong movement:", 8.6)
    s.text(c + 70, 256, "back to the set", 8.6)
    s.arrow([(178, 436), (178, 474)])
    s.box(44, 474, 420, 52, "The owner decides", ("story, movement, look, budget and release",), double=True)
    s.save(OUT / "diagram-process.svg")


def roles():
    s = Sheet(1000, 620, "Team: the owner coordinates eleven roles grouped into story, scene, image and delivery")
    s.frame(PROJECT, "Eleven roles, coordinated by the owner", 3)
    s.box(370, 44, 260, 52, "Owner", ("decides, assigns files and approves",), double=True)
    groups = (("Story", (("director", "Direction", "Creative interview, scenes", "and camera movement", "shotlist, animatic"),
                         ("creative", "Concept and copy", "Guards the idea, writes", "copy and call to action", "concepts, copy"),
                         ("social", "Social research", "Studies references and", "drafts publishing posts", "analysis, drafts"))),
              ("Scene", (("blender", "Scene and animation", "Set to scale, proxies,", "weight, contacts, camera", ".blend, playblast"),
                         ("native-previs", "C++ previs", "Fixed-step poses, only", "if the brief needs it", "source, px error"),
                         ("web-capture", "Viewer capture", "Isolated Three.js/WebGPU,", "poses and UI from timeline", "frames, pose log"))),
              ("Image", (("look", "Light and materials", "Motivated light, PBR,", "separate passes, continuity", "EXR, composite"),
                         ("live-action", "Shoots and AI video", "Permits, lenses, reference", "clips, provenance and cost", "footage, records"))),
              ("Delivery", (("editor", "Editing", "Pacing, graphics, audio", "cues and formats", "master, 9:16"),
                            ("sound", "Sound design", "Event list, voices, mix", "and licensed effects", "mix, stems"),
                            ("qa", "Independent QA", "Reopens every export, flags", "the exact frame", "expected, observed"))))
    s.line(500, 96, 500, 114)
    s.line(146, 114, 854, 114)
    for i, (name, members) in enumerate(groups):
        x = 44 + i * 236
        s.arrow([(x + 102, 114), (x + 102, 136)])
        s.rect(x, 136, 204, 32, THICK, "#fff")
        s.text(x + 102, 157, name, 10, "middle", True, fill=BLUE)
        s.line(x + 10, 168, x + 10, 168 + (len(members) - 1) * 124 + 26)
        for j, (rid, title, a, b, out) in enumerate(members):
            y = 194 + j * 124
            s.line(x + 10, y, x + 24, y)
            s.dot(x + 24, y)
            s.text(x + 34, y + 4, title, 9.4, b=True)
            s.lines(x + 34, y + 22, (a, b), 8.4, 15)
            s.text(x + 34, y + 55, out, 8.4)
            s.head(x + 30, y + 51, 0, 7)
            s.text(x + 34, y + 74, rid, 8.4, b=True)
            if j < len(members) - 1:
                s.line(x + 34, y + 90, x + 204, y + 90, THIN)
    s.text(44, 576, "Each role lists its task, what it hands over and its id in team.json.", 8.6)
    s.save(OUT / "diagram-roles.svg")


def paths():
    s = Sheet(1000, 620, "Choosing the technique for each shot: five questions, five techniques")
    s.frame(PROJECT, "Which technique for each shot", 4)
    rows = (("Can the real subject be filmed?", "place, people or product, with permits",
             "Live action", "Permits, lens, white balance, scale and room sound", "live-action"),
            ("Is there already a 3D viewer in the browser?", "the product is web software",
             "Viewer capture", "Frozen clock, one pose per frame, live UI", "web-capture"),
            ("Do shapes, brand and materials matter?", "the machine must stay the real one",
             "Physical render in Blender", "Cycles, motivated light, depth of field, faithful model", "blender, look"),
            ("Does it need people or places you cannot film?", "and nothing in it must stay exact",
             "Guided AI video", "Led by the grey-box clip; cost approved before every take", "prompt library"),
            ("Are you only testing timing and camera?", "before any final render",
             "Previs", "Workbench or EEVEE at 960×540, or fixed-step C++", "native-previs"))
    s.text(138, 58, "Question", 10, b=True)
    s.text(566, 58, "Technique", 10, b=True)
    s.arrow([(92, 44), (92, 74)], THICK)
    for i, (q, note, t, d, role) in enumerate(rows):
        y = 98 + i * 92
        s.diamond(92, y, str(i + 1))
        s.arrow([(120, y), (556, y)])
        s.text(138, y - 9, q, 9.4, b=True)
        s.text(138, y + 18, note, 8.8)
        s.text(520, y - 8, "yes", 8.4)
        s.text(566, y - 9, t, 10, b=True)
        s.text(566, y + 8, d, 8.8)
        s.text(566, y + 25, role, 8.4)
        if i < 4:
            s.arrow([(92, y + 24), (92, y + 68)], THICK)
            s.text(102, y + 46, "no", 8.4)
            s.line(566, y + 44, 956, y + 44, THIN)
    s.text(44, 556, "Take the shortest path: one main technique per scene, the alternatives are optional.", 8.8)
    s.save(OUT / "diagram-paths.svg")


def effects():
    """Effects catalog, counts read from effects/effects.csv."""
    with CATALOG.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    cats = {}
    for r in rows:
        cats.setdefault(r["category"], []).append(r)
    s = Sheet(1000, 570, f"Effects catalog: {len(rows)} techniques in {len(cats)} categories, each with intent, direction and check")
    s.frame(PROJECT, f"{len(rows)} techniques in {len(cats)} categories", 5)
    W, H = 182.4, 142
    lines = -(-len(cats) // 5)
    s.rect(44, 46, 5 * W, lines * H, THICK)
    for k in range(1, 5):
        s.line(44 + k * W, 46, 44 + k * W, 46 + lines * H, THIN)
    for k in range(1, lines):
        s.line(44, 46 + k * H, 956, 46 + k * H, THIN)
    for i, (name, items) in enumerate(cats.items()):
        x, y = 44 + (i % 5) * W, 46 + (i // 5) * H
        s.text(x + 14, y + 28, name, 10, b=True)
        s.text(x + W - 14, y + 28, len(items), 10, "end", True)
        s.line(x + 14, y + 38, x + W - 14, y + 38, THIN)
        s.lines(x + 14, y + 60, [r["technique"] for r in items[:3]], 8.8, 19)
        s.text(x + 14, y + H - 14, f"and {len(items) - 3} more", 8.4)
    e = next(r for r in rows if r["technique"] == "Rack focus")
    y = 46 + lines * H + 34
    s.text(44, y, "One entry, as written in the catalog", 9.4, b=True)
    s.table(44, y + 12, (140, 220, 310, 242), (
        (e["technique"], wrap(e["intent"], 30), wrap(e["direction"], 44), wrap(e["check"], 34)),),
        ("Technique", "Intent", "Direction to adapt", "Check"), 30, 8.8)
    s.text(44, 530, 'python scripts/search_effects.py "rack focus"', 8.6)
    s.save(OUT / "diagram-effects.svg")


def status(s, x, y, kind):
    s.circle(x, y, 6, MED, "#fff" if kind == "tested" else BLUE)
    if kind == "documented":
        s.add(f'<path d="M{x} {y - 6}A6 6 0 0 0 {x} {y + 6}Z" fill="#fff" stroke="none"/>')
    elif kind == "needs approval":
        for d in (-1, 1):
            s.line(x - 4.2, y - 4.2 * d, x + 4.2, y + 4.2 * d)


def tools():
    cats = (("3D and previs", (("Blender 5.3", "scenes, camera and render", "GPL", "tested"),
                               ("glTF-Blender-IO", "GLB exchange with the web", "Apache-2.0", "documented"))),
            ("Web and native", (("three.js WebGPU", "viewer capture", "MIT", "documented"),
                                ("raylib, raylib-cpp", "native C++ previs", "zlib", "untested"),
                                ("Dawn", "WGSL shader parity", "BSD", "untested"))),
            ("Editing and analysis", (("FFmpeg, ffprobe", "master and checks", "LGPL/GPL", "tested"),
                                      ("Remotion", "programmable graphics", "own license", "documented"),
                                      ("Whisper", "speech transcription", "MIT", "documented"),
                                      ("Filmsupply", "stock footage", "paid", "needs approval"))),
            ("Sound", (("Mixkit", "effects for a first listen", "Mixkit", "documented"),)),
            ("AI video and voice", (("Seedance", "guided video clips", "paid", "needs approval"),
                                    ("ElevenLabs", "synthetic voices", "paid", "needs approval"))))
    n, rh, top = sum(len(c[1]) for c in cats), 33, 78
    s = Sheet(1000, top + n * rh + 104, "Tool list: categories, use, indicative license and test status")
    s.frame(PROJECT, "Tools, with license and status", 6)
    cols = (44, 230, 416, 648, 780)
    for x, t in zip(cols, ("Group", "Tool", "Use", "License", "Status")):
        s.text(x + 12, 64, t, 8.4)
    s.rect(44, 42, 912, 36 + n * rh, THICK)
    s.line(44, top, 956, top, THICK)
    for x in cols[1:]:
        s.line(x, 42, x, top + n * rh, THIN)
    y = top
    for g, (name, items) in enumerate(cats):
        s.text(56, y + 21, name, 9, b=True)
        for i, (tool, use, lic, st) in enumerate(items):
            s.text(cols[1] + 12, y + 21, tool, 9, b=True)
            s.text(cols[2] + 12, y + 21, use, 8.8)
            s.text(cols[3] + 12, y + 21, lic, 8.8)
            status(s, cols[4] + 20, y + 17, st)
            s.text(cols[4] + 36, y + 21, st, 8.8)
            y += rh
            if i < len(items) - 1:
                s.line(cols[1], y, 956, y, 0.5)
        if g < len(cats) - 1:
            s.line(44, y, 956, y, MED)
    s.text(44, y + 28, "Licenses are indicative: confirm them against", 8.6)
    s.text(44, y + 44, "a pinned commit and version before importing.", 8.6)
    s.save(OUT / "diagram-tools.svg")


def checks():
    s = Sheet(1000, 500, "Checks: timeline markers, camera crossing, export check")
    s.frame(PROJECT, "Three runnable checks", 7)
    xs = (44, 362, 680)
    for x, f, t in zip(xs, ("timeline.py", "check_camera.py", "check_export.py"), ("Timing markers", "Camera crossing", "Export check")):
        s.text(x, 62, t, 10.4, b=True)
        s.text(x, 80, f, 8.8)
        if x > 44:
            s.line(x - 21, 44, x - 21, 414, THIN)

    def result(x, t):
        s.rect(x, 380, 276, 32, THICK, BLUE)
        s.text(x + 14, 400, t, 8.8, b=True)

    # timeline: 24 fps, 5 seconds, three events
    x = xs[0]
    s.lines(x, 112, ("24 fps, 5 seconds", "Entry at 0 s, Contact at 2.5 s, Exit at 4 s"), 8.8, 17)
    F = lambda f: x + 6 + 262 * (f - 1) / 119
    y = 228
    s.line(F(1), y, F(120), y, THICK)
    for f in range(0, 121, 6):
        f1, big = max(f, 1), f % 24 == 0
        s.line(F(f1), y, F(f1), y + (12 if big else 6), MED if big else THIN)
        if big:
            s.text(F(f1), y + 28, f1, 8.4, "middle")
    for f, t in ((1, "Entry"), (61, "Contact"), (97, "Exit")):
        s.arrow([(F(f), y - 34), (F(f), y)])
        s.text(F(f) - (6 if f == 1 else 0), y - 42, t, 8.8, "start" if f == 1 else "middle", True)
    s.lines(x, 300, ("frame = 1 + round(t × fps)", "last frame = round(duration × fps)"), 8.8, 18)
    result(x, "PASS 120 frames 3 markers")

    # camera: height through zero at frame 45
    x = xs[1]
    x0, x1, y0, y1 = x + 40, x + 268, 108, 292
    X, Y = lambda f: x0 + (x1 - x0) * f / 89, lambda v: y1 - (y1 - y0) * (v + 3) / 5
    s.line(x0, y1, x1, y1, THICK)
    s.line(x0, y0, x0, y1, THICK)
    s.line(x0, Y(0), x1, Y(0), THIN, "2 5")
    for v, t in ((0, "0"), (2, "+2"), (-3, "−3")):
        s.text(x0 - 7, Y(v) + 4, t, 8.4, "end")
    s.text(x + 8, (y0 + y1) / 2, "camera Y (m)", 8.4, "middle", rot=-90)
    m, pts = 0.084, []
    for f in range(90):  # Hermite spline through -3, 0 and +2
        a, b, n, v0, v1, m0, m1 = (0, 45, 45, -3, 0, 0, m) if f <= 45 else (45, 89, 44, 0, 2, m, 0)
        t = (f - a) / n
        pts.append((X(f), Y((2 * t**3 - 3 * t**2 + 1) * v0 + (t**3 - 2 * t**2 + t) * n * m0 + (3 * t**2 - 2 * t**3) * v1 + (t**3 - t**2) * n * m1)))
    s.poly(pts, THICK)
    for f, v in ((0, -3), (45, 0), (89, 2)):
        s.circle(X(f), Y(v), 4.4, MED, "#fff" if f == 45 else BLUE)
        s.text(X(f), y1 + 18, f, 8.4, "middle")
    s.line(X(45), Y(0), X(45), y1, THIN, "2 5")
    s.text(X(45) + 10, Y(0) + 18, "Y = 0 at frame 45 (1.5 s)", 8.2)
    s.lines(x, 340, ("Samples at frames 44, 45 and 46:", "negative, zero and positive."), 8.8, 17)
    result(x, "Camera PASS [-0.085, 0.0, 0.083]")

    # export
    x = xs[2]
    y = s.table(x, 98, (100, 176), (("size", "1920×1080"), ("frames", "exact count"), ("cadence", "±1 ms per frame"), ("audio", "with the audio flag")), rh=28, h=8.8)
    s.text(x, y + 30, "Social loudness target after AAC", 8.8)
    D = lambda db: x + 276 * (db + 30) / 30
    y += 82
    s.line(D(-30), y, D(0), y, THICK)
    for db in range(-30, 1):
        s.line(D(db), y, D(db), y + (12 if db % 10 == 0 else 6), MED if db % 10 == 0 else THIN)
        if db % 10 == 0:
            s.text(D(db), y + 28, signed_db(db), 8.4, "start" if db == -30 else "end" if db == 0 else "middle")
    for db, t, a in ((-14, "−14 LUFS", "middle"), (-1.5, "−1.5 dBTP", "end")):
        s.arrow([(D(db), y - 20), (D(db), y)])
        s.text(D(db) + (12 if a == "end" else 0), y - 27, t, 8.6, a, True)
    s.text(x, y + 56, "integrated loudness and true peak", 8.8)
    result(x, '"errors": [ ], exit 0')
    s.save(OUT / "diagram-checks.svg")


def signed_db(v):
    return f"−{abs(v)}" if v < 0 else "0"


if __name__ == "__main__":
    for draw in (banner, skill, process, roles, paths, effects, tools, checks):
        draw()
    print("wrote", OUT)
