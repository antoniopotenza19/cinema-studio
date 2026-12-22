# Viewer capture and native previs

## Three.js and WebGPU viewers

Use this when the product already runs in the browser. Capture an isolated demo session with sample data, never a live operational system.

1. Preload models, shaders, fonts and textures, then freeze the clock.
2. For each frame set camera, actors and interface at the same instant, render, wait for the renderer to finish, and save the frame. A fixed delay does not prove that the frame was drawn.
3. If a draw was skipped, repeat the same pose without advancing time.

Record the actual backend after initialization, canvas size, pixel ratio and export resolution. Test WebGL separately if you support it.

- Vertical field of view = `2 · atan(sensor_width / (2 · focal · aspect))`, with a horizontal sensor.
- Blender (Z up) to three.js (Y up): `(x, z, −y)`. Do not convert a GLB that was already converted on export.
- Test a slow pan across a high-contrast edge, thin pipes and small lights. That is where flicker shows.
- Keep text and numbers out of temporal filters.
- Declare it when a cursor or a click has been reconstructed.

## Native C++ previs

Only when the brief needs it. raylib is enough for a light test; it is not a WebGPU backend, so use Dawn if shader parity matters.

- Separate `update(t)`, `pose(t)` and `render(pose)`.
- Fixed time step, explicit seed, nothing tied to window speed.
- Write eye, target, up, focal length and frame index for each sample.
- Project at least three control points at the start, middle and end. If they differ from Blender by more than 2 px at 1080p, check axes, field of view and pixel aspect before going on.
