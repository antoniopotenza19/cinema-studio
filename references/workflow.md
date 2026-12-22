# Production workflow

**Brief → storyboard → grey box → look → render or guided video → edit → QA**

Every shot has a stated purpose: what the viewer looks at, what they feel, what they remember. If you cannot write that line, cut the shot.

If a step is already covered by approved material, say so and reuse it.

## 1. Brief · gate 1

Run the [interview](interview.md). Save the result in the project's `brief.md`, with decisions and assumptions kept apart.

## 2. References

Study real frames, not memories of them: composition, lens, movement, shot length, cuts and sound. State what you actually saw: caption only, sampled frames, or the full video with audio. Keep what you observed apart from why you think it works. For reels, use the [breakdown](reels.md).

## 3. Storyboard

For each shot write timecode, framing, camera move, action, light, lens, effect, transition, sound and text. Pick effects with `scripts/search_effects.py` and keep a version without them.

## 4. Grey box · gate 2

Build the scene in meters with cubes and silhouettes, following the [Blender guide](blender.md). Put the timing in a plan file and turn it into markers with `scripts/timeline.py`.

Export two playblasts at the final frame rate and proportions: a clean one, and one with frame numbers for notes. Check three things: the action reads without color, the eye knows where to look, and no move starts or stops with a jolt.

Lock the camera and the timing before you continue.

## 5. Look · gate 3

Finish one still per key shot: light, materials, lens, brand. Put reference, grey box and still side by side at the same frame. Fix problems here, where a mistake costs one frame and not five hundred.

Keep a `continuity/` folder in the project for approved faces, sets and objects, with an index of which file is approved and where it appears.

## 6. Render or guided video · gate 4

- **Physical render:** render in ranges to numbered frames, so one bad frame never costs the whole shot.
- **Guided AI video:** follow [ai-video.md](ai-video.md). Short low-resolution draft, real cost, approval, then full resolution on the chosen draft only.
- **Capture:** follow [capture.md](capture.md). One pose per frame, clock frozen.

## 7. Edit and sound

Realign every event after each cut. Recompose the vertical version; do not crop it. Composite the real interface with corner tracking, masks for hands and reflections, and matching exposure and blur. Build the [sound](sound.md) from the same event list.

## 8. QA · gate 5

Run the [delivery check](qa.md) on the exported file, not on the project. Every defect gets a fix and a new test. If it could happen again, add it to the [lessons](lessons.md).

## Project folder

```text
my-film/
├── brief.md            decisions, assumptions, open questions
├── PREFERENCES.md      what must stay the same on this project
├── plan.json           fps, duration, events
├── refs/               authorized references, with sources
├── continuity/         approved faces, sets, objects
├── blender/            film_v01.blend, film_v02.blend
├── previs/             playblasts, clean and numbered
├── render/             numbered frames, one folder per shot
├── sound/              stems at 48 kHz, with a license index
└── export/             masters and QA reports
```
