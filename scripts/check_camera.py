"""Blender background test: the test camera must cross Y = 0 at frame 45.

Reads camera_test.json and builds a temporary scene in memory only; nothing is saved.
Run: blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/check_camera.py
"""
import bpy,json
from pathlib import Path
assert bpy.app.background
spec=json.loads((Path(__file__).resolve().parents[1]/'camera_test.json').read_text(encoding='utf8'))
shot=spec['shots'][0]
s=bpy.context.scene
s.render.fps=spec['fps']
c=bpy.data.objects.new('Test',bpy.data.cameras.new('Camera'))
s.collection.objects.link(c)
s.camera=c
c.data.lens=shot['lens_mm']
c.data.sensor_width=shot['sensor_width_mm']
for k in shot['poses']:
 c.location=k['eye']
 c.keyframe_insert(data_path='location',frame=k['frame'])
y=[]
for n in (44,45,46):
 s.frame_set(n)
 y.append(c.location.y)
assert y[0]<0 and abs(y[1])<1e-5 and y[2]>0, y
print('Camera PASS',y)
