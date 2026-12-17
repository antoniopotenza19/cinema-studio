"""Build a standalone cue timeline in a fresh Blender background process.

Reads a JSON plan (fps, duration in seconds, [seconds, name] events), adds one timeline
marker per event, saves a new .blend file, then reopens it and checks the result.
Run: blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/timeline.py -- example.json test.blend
"""
import json
import sys
from pathlib import Path
import bpy

source, target = map(Path, sys.argv[sys.argv.index("--") + 1:])
if not bpy.app.background or target.suffix != ".blend" or target.exists():
    raise ValueError("Requires background mode and a new .blend output path")
plan = json.loads(source.read_text(encoding="utf-8-sig"))
fps = plan["fps"]
assert type(fps) is int and 1 <= fps <= 240
end = round(plan["duration"] * fps)
marks = {}
for seconds, name in plan["events"]:
    frame = 1 + round(seconds * fps)
    if not 0 <= seconds < plan["duration"] or frame > end or not name.strip() or name in marks:
        raise ValueError(f"Invalid or duplicate event: {seconds!r}, {name!r}")
    marks[name] = frame
if not marks:
    raise ValueError("The plan has no events")
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps, scene.render.fps_base = fps, 1
scene.frame_start, scene.frame_end = 1, end
for name, frame in marks.items():
    scene.timeline_markers.new(name, frame=frame)
def verify(s):
    assert (s.frame_start, s.frame_end, s.render.fps, s.render.fps_base) == (1, end, fps, 1)
    assert {m.name: m.frame for m in s.timeline_markers} == marks
verify(scene)
bpy.ops.wm.save_as_mainfile(filepath=str(target.resolve()))
bpy.ops.wm.open_mainfile(filepath=str(target.resolve()), load_ui=False)
verify(bpy.context.scene)
print("PASS", end, "frames", len(marks), "markers")
