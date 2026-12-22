# Blender: from grey box to final frame

Tested with Blender 5.3.0. Prefer reviewed `bpy` scripts run in the background with `--factory-startup --disable-autoexec`, and save to a new file every time.

## Set up the scene

- Start empty. The default cube, light and camera have ended up in real playblasts.
- Metric units, scale 1, Z up. Model at real size: lens, depth of field and falloff depend on it.
- One collection each for set, subject, lights and camera.
- Keep the source model untouched. Work on a copy, and clean up brands or parts you may not show **before** you light anything.

## Grey box

- Cubes, cylinders and silhouettes. One color per role: orange lead, grey extras, blue vehicles.
- Workbench or EEVEE at half resolution is enough.
- Animate weight, contact and path first. For people: anticipation, contact, settle.
- Wheels turn by distance traveled divided by radius. Check that objects touch the ground by computing the height, not by eye.
- Add the event markers with `scripts/timeline.py` so camera, action, text and sound share one clock.

## Camera

| Lens | Use it for |
| --- | --- |
| 24–35 mm | spaces, scale, moving through |
| 50 mm | neutral, product with context |
| 85 mm | hero product, faces, compression |
| 100 mm and up | detail, macro, isolating one part |

- Keep the sensor size fixed; change the focal length.
- One motivated move per shot. Ease in, hold a steady speed, ease out, then let the frame rest for at least ten frames.
- Aim at an empty with a constraint, and check that the horizon does not roll by accident.
- Depth of field must point at something. Rack focus once, on a cue.
- Look at the graph editor. Flat, clean curves; no overshoot unless you want it.

## Light for a product in a dark studio

Build it one light at a time and look after each one:

1. **Outline.** A long, narrow area light behind the subject, on one side. The shape should already be recognizable.
2. **Key.** A large soft area light at three quarters. Large and close means soft; small and far means hard.
3. **Reflection.** On metal and glossy plastic you light the reflection, not the object. Place big white cards or gradient lights where the surface can see them.
4. **Separation.** A faint gradient on the background, so black does not merge with black.
5. **Accent.** One color, one place, with a reason in the story: a status light, a warning.

If the picture is flat, turn a light off.

## Materials

- Bevel every visible edge. No real edge is perfectly sharp, and the bevel is what catches the light.
- Vary the roughness with a subtle map. Add wear where hands and tools would touch.
- Dark metals look black when the world is black. Give them something neutral to reflect before you judge the material.
- Color textures in sRGB; roughness, normal and other data maps as Non-Color. Match texture scale to the real size.

## Final render

- Cycles, 128 samples with adaptive sampling and denoising, as a starting point. Compare at least 24 **moving** frames before you raise the samples: noise that boils is only visible in motion.
- View transform AgX, applied once. If it is already in the rendered frames, do not add it again in the edit.
- Motion blur on, shutter around 0.5 frame. Off for screens and interface layers.
- Render numbered 16-bit PNG, or EXR with passes when you need compositing. Never render straight to a video file.
- Test the first, middle and last frame, plus the busiest one, before you launch the range.

## Before you show it

- Nothing floats, intersects or pops between frames.
- Highlights keep detail, blacks are not crushed on a phone.
- Reflections move the way the camera moves.
- Wheels, fans and hinges turn in the right direction at a believable speed.
- The still would work as a photograph.
