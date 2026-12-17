<p align="center">
  <img src="docs/images/banner.svg" alt="Cinema Studio: from the director's interview to a verifiable sequence" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Blender-5.3-F28C38?style=flat-square&logo=blender&logoColor=white" alt="Blender 5.3">
  <img src="https://img.shields.io/badge/Python-3.11+-79A6DA?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/FFmpeg-ffprobe-4FC1A6?style=flat-square&logo=ffmpeg&logoColor=white" alt="FFmpeg and ffprobe">
  <img src="https://img.shields.io/badge/license-MIT-F2B544?style=flat-square" alt="MIT license">
</p>

# Cinema Studio

A small, practical toolkit for taking a film, a commercial, a reel or a product demo **from the director's interview to a verifiable sequence**. You test the action in a grey-box Blender scene before committing to a final render, pick the technique shot by shot (live action, Blender render or capture of a web 3D viewer), and close every export with measurable checks.

It includes eleven crew roles, a catalog of 100 cinematography and effects techniques, a Blender timeline generator, and camera and export checks, tested with Blender 5.3.0, Python 3.11 and FFmpeg.

> [!IMPORTANT]
> The owner decides. Nothing here spends money, calls outside services or publishes anything on its own. Budget, outside services and publishing each need an explicit decision.

**Contents:** [Why](#why) · [Process](#process) · [Team](#team) · [Techniques](#choosing-a-technique) · [Effects catalog](#effects-catalog) · [Tools](#tools) · [Getting started](#getting-started) · [Checks](#checks) · [Structure](#repository-structure) · [Code](#where-to-start-in-the-code) · [Limits](#limits) · [License](#license-and-credits)

---

## Why

- **A render spent on a muddled idea is wasted.** Test the action first with cubes, silhouettes and a camera, then lock timing and poses. The final render starts from a shot that already works.
- **Every shot has its own technique.** A product must stay faithful, a street can be filmed, an interface is captured live. Mixing techniques is fine; confusing them is not.
- **Direction comes before tools.** The first result is a shared understanding: the story as the viewer feels it, the emotion to leave behind, the turning point. Technical questions come only when they change the result.

## Process

<p align="center">
  <img src="docs/images/diagram-process.svg" alt="Six-step process: brief, direction, previs, render, edit, QA" width="100%">
  <br><sub>The diamonds mark the owner's decisions. The dashed arrow is the way back to the grey-box set when the movement is wrong.</sub>
</p>

| Step | What it produces | Roles and files |
| --- | --- | --- |
| 01 Brief | the story as the viewer feels it, one to three questions at a time, a brief sheet | `director` |
| 02 Direction | treatment with observable actions, `shotlist.json`, silent animatic | `director` |
| 03 Previs | grey-box scene, locked camera and timing, markers, playblast | `blender` · [`scripts/timeline.py`](scripts/timeline.py) · [`scripts/check_camera.py`](scripts/check_camera.py) |
| 04 Render | live action, physical render or viewer capture, with sources logged | `look` · `live-action` · `web-capture` |
| 05 Edit and sound | master, recomposed vertical version, separate stems at 48 kHz | `editor` · `sound` |
| 06 QA | report with expected, observed, evidence and unverified parts | `qa` · [`scripts/check_export.py`](scripts/check_export.py) |

The owner decides three times: creative choices after the interview, budget and outside services before rendering, publishing after QA. If the problem is in the movement, go back to the grey-box set rather than re-rendering.

## Team

<p align="center">
  <img src="docs/images/diagram-roles.svg" alt="Team: the owner coordinates eleven roles grouped into story, scene, image and delivery" width="100%">
  <br><sub>Each card shows the role id used in <code>team.json</code>, what the role does and what it hands back.</sub>
</p>

The roles are working profiles, not automated processes. [`team.json`](team.json) lists them with their group, responsibility and deliverable. Each role reads the brief, works on the files it is given and hands back files, checks and known limits.

| Role | Group | Delivers |
| --- | --- | --- |
| `director` | story | shot list and silent animatic |
| `creative` | story | concepts, copy and call to action |
| `social` | story | reference analysis and publishing drafts |
| `blender` | scene | versioned `.blend`, playblast, camera curves |
| `native-previs` | scene | fixed-step native previs, pixel error report |
| `web-capture` | scene | repeatable capture of a Three.js/WebGPU viewer |
| `look` | image | lighting, PBR materials, EXR passes and composite |
| `live-action` | image | shoot plan, camera settings and footage |
| `editor` | delivery | edit, audio cues, delivery formats |
| `sound` | delivery | sound event list, voice, mix and separate stems |
| `qa` | delivery | independent check of every export |

## Choosing a technique

<p align="center">
  <img src="docs/images/diagram-paths.svg" alt="Choosing the technique for each shot: four questions, four techniques" width="100%">
  <br><sub>Read from the top: the first "yes" picks the technique. A film can use all four, one per shot.</sub>
</p>

> [!NOTE]
> Every shot keeps its provenance: what was filmed, what was rendered and what was captured. A rendered shot is never presented as live footage of a real place.

## Effects catalog

<p align="center">
  <img src="docs/images/diagram-effects.svg" alt="Effects catalog: 100 techniques in 10 categories, each with intent, direction and check" width="100%">
  <br><sub>Counts and examples are read from <code>effects/effects.csv</code> when the figure is built.</sub>
</p>

[`effects/effects.csv`](effects/effects.csv) holds 100 techniques in ten categories: camera, lens, editing, transitions, time, light, finishing, compositing, simulation and sound. Each entry has an intent, a direction to adapt (replace the `[brackets]` with your project's details) and a check to run on the result.

```sh
python scripts/search_effects.py gaze
python scripts/search_effects.py "rack focus"
python scripts/search_effects.py --check     # validates the catalog: 100 valid entries
```

Every word in a query must appear in the same entry. Start from the emotion, the last frame and where the eye should land; keep a version without effects.

## Tools

<p align="center">
  <img src="docs/images/diagram-tools.svg" alt="Tool tree: categories, use, indicative license and test status" width="100%">
  <br><sub>Status at the time of this release. Licenses are indicative.</sub>
</p>

**Tested** means the tool was run with this project. **Documented** means it was read at the source and described, but not yet run here. **Needs approval** requires a decision from the owner. None of these is a hard dependency: Blender, Python and FFmpeg are enough for the local checks.

<details>
<summary><b>Text version of the tree</b></summary>

```text
cinema-studio
├── 3D and previs
│   ├── Blender 5.3 ............. scenes, camera and render           GPL          tested
│   └── glTF-Blender-IO ......... GLB exchange with the web           Apache-2.0   documented
├── Web and native
│   ├── three.js WebGPU ......... viewer capture                      MIT          documented
│   ├── raylib · raylib-cpp ..... native C++ previs                   zlib         untested
│   └── Dawn .................... WGSL shader parity                  BSD          untested
├── Editing and analysis
│   ├── FFmpeg · ffprobe ........ master and checks                   LGPL/GPL     tested
│   ├── Remotion ................ programmable graphics               own license  documented
│   ├── Whisper ................. speech transcription                MIT          documented
│   └── Filmsupply .............. stock footage                       paid         needs approval
└── Sound
    └── Mixkit .................. effects for a first listen          Mixkit       documented
```

</details>

Licenses are indicative: before importing anything, pin the commit, the version, and the license of the code and assets.

## Getting started

You need [Blender](https://www.blender.org/download/) 5.3, Python 3.11 or later and [FFmpeg](https://ffmpeg.org/download.html) (for `ffprobe`), all on your `PATH`. The scripts use only the Python standard library and Blender's bundled `bpy`.

```sh
git clone https://github.com/antoniopotenza19/cinema-studio.git
cd cinema-studio
python scripts/search_effects.py --check     # no Blender needed
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/timeline.py -- example.json test.blend
```

| Output | Meaning |
| --- | --- |
| `100 valid entries` | the effects catalog is complete and every technique name is unique |
| `PASS 120 frames 3 markers` | `test.blend` was saved, reopened and holds the three markers of `example.json` |
| `Requires background mode and a new .blend output path` | `test.blend` already exists: delete it or pick a new name |

### Timing plan format

[`example.json`](example.json) is the smallest valid plan:

```json
{"fps": 24, "duration": 5, "events": [[0, "Entry"], [2.5, "Contact"], [4, "Exit"]]}
```

| Field | Type | Rule |
| --- | --- | --- |
| `fps` | integer, 1–240 | frame rate of the scene |
| `duration` | seconds | the last frame is `round(duration × fps)` |
| `events` | list of `[seconds, "name"]` | one marker at frame `1 + round(seconds × fps)`; names are unique and `0 ≤ seconds < duration` |

A first run, step by step:

1. **Brief.** Write down the story as the viewer should feel it, the emotion to leave, the turning point and the final frame. Keep decisions and assumptions apart.
2. **Shot list.** For each shot note the observable action, the axis, the lens and the frame of each cut.
3. **Timing plan.** Copy [`example.json`](example.json) and list your cues as `[seconds, "name"]` pairs, then build a marker timeline with `scripts/timeline.py`.
4. **Grey-box previs.** Block out the scene in Blender with cubes and silhouettes, check the camera, and playblast before any final render.
5. **Render and edit.** Pick the technique per shot with the diagram above, look up effects with `scripts/search_effects.py`, and edit.
6. **QA.** Run `scripts/check_export.py` on every export and review it by eye at normal speed and frame by frame.

## Checks

<p align="center">
  <img src="docs/images/diagram-checks.svg" alt="Checks: timeline markers, camera crossing, export check" width="100%">
  <br><sub>Expected outputs from runs with Blender 5.3.0. The camera curve and the loudness meter are illustrative.</sub>
</p>

From the repository root, with `blender`, `python` and `ffprobe` on your `PATH`:

```sh
# 1. Timeline: create a new .blend with the markers from example.json
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/timeline.py -- example.json test.blend

# 2. Camera: the test camera crosses Y = 0 at frame 45
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/check_camera.py

# 3. Export: size, frames, cadence and audio of a video
python scripts/check_export.py FILE.mp4 1920x1080 30 1650 --audio
```

| Check | Expected output | Result with Blender 5.3.0 |
| --- | --- | --- |
| `timeline.py` | `PASS 120 frames 3 markers`; refuses an existing `.blend` | PASS |
| `check_camera.py` | `Camera PASS [-0.085, 0.0, 0.083]` | PASS |
| `check_export.py` | `"errors": []` and exit code 0; with `--audio` on a silent file it reports `audio` and exit code 1 | PASS on a 90-frame file at 30 fps |

`check_export.py` reads the decoded timestamps with a 1 ms tolerance. Duplicate frames can still have correct timestamps, so check smoothness by eye too, at normal speed and frame by frame. For social delivery, the audio target is −14 LUFS integrated with a −1.5 dBTP true peak, measured after AAC encoding.

## Repository structure

```text
cinema-studio/
├── team.json                # eleven crew roles: group, responsibility, deliverable
├── example.json             # marker plan: fps, duration, events
├── camera_test.json         # camera path used by check_camera.py
├── effects/
│   └── effects.csv          # 100 techniques: category, intent, direction, check
├── scripts/
│   ├── timeline.py          # Blender markers from JSON, saved to a new .blend
│   ├── check_camera.py      # camera test in a temporary scene
│   ├── check_export.py      # read-only export check with ffprobe
│   └── search_effects.py    # search and validate the effects catalog
├── docs/
│   ├── build_figures.py     # regenerates the figures: python docs/build_figures.py
│   └── images/              # SVG figures used in this README
└── PUBLIC_RELEASE.json      # release manifest: source commit and SHA-256 of every file
```

## Where to start in the code

| Entry point | Role |
| --- | --- |
| [`scripts/timeline.py`](scripts/timeline.py) | JSON plan to Blender timeline markers, saved and reopened in a new `.blend` |
| [`scripts/check_camera.py`](scripts/check_camera.py) | camera crossing test built from [`camera_test.json`](camera_test.json) |
| [`scripts/check_export.py`](scripts/check_export.py) | read-only delivery check on decoded frame timestamps |
| [`scripts/search_effects.py`](scripts/search_effects.py) | search and validation of [`effects/effects.csv`](effects/effects.csv) |
| [`docs/build_figures.py`](docs/build_figures.py) | every figure in this README, standard library only |
| [`team.json`](team.json) | the eleven roles, their groups and deliverables |

## Limits

- This toolkit structures the work; it does not replace the owner's choices or guarantee a creative result.
- Tools marked *documented* or *untested* were read at the source, not run with this project.
- Prices and terms of outside services change often. Check the official page before every quote.
- The automated checks verify format, timing and known samples. Legibility, continuity and image quality still need a review by eye.
- The figures are illustrative: the blockout scenes are drawn by hand and do not depict a real project.

## License and credits

By **Antonio Potenza**. Text, scripts, catalog and figures are released under the [MIT license](LICENSE).

The figures are generated by [`docs/build_figures.py`](docs/build_figures.py). The tools mentioned belong to their respective authors and remain subject to their own licenses and terms of use.
