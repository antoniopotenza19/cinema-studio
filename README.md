<p align="center">
  <img src="docs/images/banner.svg" alt="Cinema Studio, a filmmaking skill for Claude Code: side elevation of a grey-box set with camera, subject and field of view" width="100%">
</p>

<p align="center">
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Claude_Code-skill-12427F?style=flat-square&logo=claude&logoColor=white" alt="Claude Code skill"></a>
  <img src="https://img.shields.io/badge/Blender-5.3-12427F?style=flat-square&logo=blender&logoColor=white" alt="Blender 5.3">
  <img src="https://img.shields.io/badge/Python-3.11+-12427F?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/FFmpeg-ffprobe-12427F?style=flat-square&logo=ffmpeg&logoColor=white" alt="FFmpeg and ffprobe">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-12427F?style=flat-square" alt="MIT license"></a>
</p>

# Cinema Studio

**A film crew inside Claude Code.** Describe the reel, commercial, product film or demo you have in mind. The skill interviews you like a director, writes the shots, tests them in a grey-box Blender scene, and takes the approved version through render, edit, sound and a measured final check.

Test the shot in grey. Render once.

**Contents:** [Install](#install) · [Ask for](#what-to-ask-for) · [How it works](#how-it-works) · [Why](#why) · [Process](#process) · [Team](#team) · [Techniques](#choosing-a-technique) · [Effects](#effects-catalog) · [Tools](#tools) · [Scripts](#using-the-scripts) · [Checks](#checks) · [Structure](#repository-structure) · [Limits](#limits) · [License](#license-and-credits)

---

## Install

Clone the repository into your Claude Code skills folder. The folder name becomes the command.

**macOS and Linux**

```sh
git clone https://github.com/antoniopotenza19/cinema-studio.git ~/.claude/skills/cinema-studio
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/antoniopotenza19/cinema-studio.git "$HOME\.claude\skills\cinema-studio"
```

Open a new Claude Code session in your project folder and type `/cinema-studio`, or just describe the video you want. To update, run `git pull` inside the skill folder.

[Blender](https://www.blender.org/download/) 5.3, Python 3.11 or later and [FFmpeg](https://ffmpeg.org/download.html) are needed for the 3D scenes and the checks. The interview, the shot list, the prompts and the effects catalog work without them.

## What to ask for

| Say something like | You get |
| --- | --- |
| *"Make a 15-second reel that presents our espresso machine."* | a short interview, a treatment, a shot table, then the grey-box test |
| *"Break down this reel and tell me how to make one like it for my product."* | hook, shots, camera, light and sound, plus what can be rebuilt and what cannot |
| *"The camera move feels fake. Fix it."* | the curve, the easing or the lens that causes it, and a new playblast |
| *"Give me two prompts for this scene, using my Blender clip as the guide."* | two complete prompts with one difference, and a recommendation |
| *"Which effect hides this cut?"* | techniques from the catalog, when to use them and how to check them |
| *"Is this export ready to publish?"* | a measured report, and a list of what still needs an eye |

## How it works

<p align="center">
  <img src="docs/images/diagram-skill.svg" alt="An example session on the left and the five approval gates on the right: story, grey box, look, spend, release" width="100%">
  <br><sub>The conversation is an example. The gates are always the same five.</sub>
</p>

> [!IMPORTANT]
> You are the owner. The skill is instructed to ask before it spends money, uses an outside service, installs a tool or publishes anything, and one yes covers one action.

[`SKILL.md`](SKILL.md) is the short page Claude reads first. It opens a guide only when the step needs it:

| Guide | What is inside |
| --- | --- |
| [Interview](references/interview.md) | the few questions that change the film, and the test a story must pass |
| [Workflow](references/workflow.md) | the whole production, step by step, with the project folder |
| [Reels](references/reels.md) | reference breakdown, vertical format, four ways to show the work |
| [Blender](references/blender.md) | grey box, camera, dark-studio light, materials, final render |
| [AI video](references/ai-video.md) | grey-box clip as a guide, prompts, cost control |
| [Prompt library](prompts/library.md) | eight templates and a filled-in pair |
| [Viewer capture](references/capture.md) | repeatable capture of web 3D, native C++ previs |
| [Sound](references/sound.md) | layers, voice, licenses, loudness |
| [Delivery check](references/qa.md) | what is measured, what is watched, how to report |
| [Roles](references/roles.md) · [Lessons](references/lessons.md) | eleven points of view, and mistakes already paid for |

Templates for a new project: [brief](templates/brief.md) and [preferences](templates/PREFERENCES.md).

## Why

- **A render spent on a muddled idea is wasted.** Test the action first with cubes, silhouettes and a camera, then lock timing and poses. The final render starts from a shot that already works.
- **Every shot has its own technique.** A product must stay faithful, a street can be filmed, an interface is captured live, a crowd can be generated. Mixing techniques is fine; confusing them is not.
- **Direction comes before tools.** The first result is a shared understanding: the story as the viewer feels it, the emotion to leave behind, the turning point. Technical questions come only when they change the result.

## Process

<p align="center">
  <img src="docs/images/diagram-process.svg" alt="Six-step process: brief, direction, previs, render, edit, QA" width="100%">
  <br><sub>The amber diamonds mark the owner's decisions. The dashed arrow is the way back to the grey-box set when the movement is wrong.</sub>
</p>

| Step | What it produces | Roles and files |
| --- | --- | --- |
| 01 Brief | the story as the viewer feels it, one to three questions at a time, a brief sheet | `director` |
| 02 Direction | treatment with observable actions, `shotlist.json`, silent animatic | `director` |
| 03 Previs | grey-box scene, locked camera and timing, markers, playblast | `blender` · [`scripts/timeline.py`](scripts/timeline.py) · [`scripts/check_camera.py`](scripts/check_camera.py) |
| 04 Render | live action, physical render, viewer capture or guided AI video, with sources logged | `look` · `live-action` · `web-capture` |
| 05 Edit and sound | master, recomposed vertical version, separate stems at 48 kHz | `editor` · `sound` |
| 06 QA | report with expected, observed, evidence and unverified parts | `qa` · [`scripts/check_export.py`](scripts/check_export.py) |

The owner approves the story, the grey box, the look, any spending and the release. If the problem is in the movement, go back to the grey-box set rather than re-rendering.

## Team

<p align="center">
  <img src="docs/images/diagram-roles.svg" alt="Team: the owner coordinates eleven roles grouped into story, scene, image and delivery" width="100%">
  <br><sub>Each card shows the role id used in <code>team.json</code>, what the role does and what it hands back.</sub>
</p>

The roles are points of view the skill takes on the same film, not separate programs. [`team.json`](team.json) lists them with their group, responsibility and deliverable; the [profiles](references/roles.md) explain how each one works. Each role reads the brief, works on the files it is given and hands back files, checks and known limits.

| Role | Group | Delivers |
| --- | --- | --- |
| `director` | story | shot list and silent animatic |
| `creative` | story | concepts, copy and call to action |
| `social` | story | reference analysis and publishing drafts |
| `blender` | scene | versioned `.blend`, playblast, camera curves |
| `native-previs` | scene | fixed-step native previs, pixel error report |
| `web-capture` | scene | repeatable capture of a Three.js/WebGPU viewer |
| `look` | image | lighting, PBR materials, EXR passes and composite |
| `live-action` | image | shoot plan, footage or AI clips, with provenance |
| `editor` | delivery | edit, audio cues, delivery formats |
| `sound` | delivery | sound event list, voice, mix and separate stems |
| `qa` | delivery | independent check of every export |

## Choosing a technique

<p align="center">
  <img src="docs/images/diagram-paths.svg" alt="Choosing the technique for each shot: five questions, five techniques" width="100%">
  <br><sub>Read from the top: the first "yes" picks the technique. A film can mix them, one per shot.</sub>
</p>

> [!NOTE]
> Every shot keeps its provenance: what was filmed, rendered, captured or generated. A synthetic shot is never presented as live footage of a real place.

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
  <img src="docs/images/diagram-tools.svg" alt="Tool list: categories, use, indicative license and test status" width="100%">
  <br><sub>Status at the time of this release. Licenses are indicative.</sub>
</p>

**Tested** means the tool was run with this project. **Documented** means it was read at the source and described, but not yet run here. **Needs approval** is a paid service and requires a decision from the owner. None of these is a hard dependency: Blender, Python and FFmpeg are enough for the local checks.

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
├── Sound
│   └── Mixkit .................. effects for a first listen          Mixkit       documented
└── AI video and voice
    ├── Seedance ................ guided video clips                  paid         needs approval
    └── ElevenLabs .............. synthetic voices                    paid         needs approval
```

</details>

Licenses are indicative: before importing anything, pin the commit, the version, and the license of the code and assets.

## Using the scripts

The skill runs these for you, and they also work on their own. Run them from the repository root with `blender`, `python` and `ffprobe` on your `PATH`; on macOS the command may be `python3`. They use only the Python standard library and Blender's bundled `bpy`.

```sh
python scripts/search_effects.py --check     # no Blender needed
python scripts/check_skill.py                # no Blender needed
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P scripts/timeline.py -- example.json test.blend
```

| Output | Meaning |
| --- | --- |
| `100 valid entries` | the effects catalog is complete and every technique name is unique |
| `PASS … guides … links 11 roles` | every guide, link and role of the skill is in place |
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
├── SKILL.md                 # the skill: rules, gates, which guide to open
├── references/              # ten guides, opened only when needed
├── prompts/library.md       # eight prompt templates for video models
├── templates/               # brief and preferences for a new project
├── team.json                # eleven crew roles: group, responsibility, deliverable
├── example.json             # marker plan: fps, duration, events
├── camera_test.json         # camera path used by check_camera.py
├── effects/
│   └── effects.csv          # 100 techniques: category, intent, direction, check
├── scripts/
│   ├── timeline.py          # Blender markers from JSON, saved to a new .blend
│   ├── check_camera.py      # camera test in a temporary scene
│   ├── check_export.py      # read-only export check with ffprobe
│   ├── check_skill.py       # skill header, links and roles
│   └── search_effects.py    # search and validate the effects catalog
├── docs/
│   ├── build_figures.py     # regenerates the figures: python docs/build_figures.py
│   ├── blueprint.py         # drawing kit: frame, title block, line weights
│   ├── archivo.json         # subset of the Archivo typeface, embedded in the figures
│   └── images/              # SVG figures used in this README
└── PUBLIC_RELEASE.json      # release manifest: source commit and SHA-256 of every file
```

## Where to start in the code

| Entry point | Role |
| --- | --- |
| [`SKILL.md`](SKILL.md) | what Claude reads first |
| [`scripts/timeline.py`](scripts/timeline.py) | JSON plan to Blender timeline markers, saved and reopened in a new `.blend` |
| [`scripts/check_camera.py`](scripts/check_camera.py) | camera crossing test built from [`camera_test.json`](camera_test.json) |
| [`scripts/check_export.py`](scripts/check_export.py) | read-only delivery check on decoded frame timestamps |
| [`scripts/search_effects.py`](scripts/search_effects.py) | search and validation of [`effects/effects.csv`](effects/effects.csv) |
| [`scripts/check_skill.py`](scripts/check_skill.py) | header, links and roles of the skill, checked before every release |
| [`docs/build_figures.py`](docs/build_figures.py) | every figure in this README, standard library only |
| [`team.json`](team.json) | the eleven roles, their groups and deliverables |

## Limits

- The skill structures the work; it does not replace the owner's choices or guarantee a creative result. Instructions guide the model, they are not a lock: read what it is about to do before you approve it.
- Tools marked *documented* or *untested* were read at the source, not run with this project.
- Prices and terms of outside services change often. Check the official page before every quote.
- The automated checks verify format, timing and known samples. Legibility, continuity and image quality still need a review by eye.
- The figures are illustrative: they do not depict a real project.

## License and credits

By **Antonio Potenza**. The skill, text, scripts, catalog and figures are released under the [MIT license](LICENSE).

The figures are generated by [`docs/build_figures.py`](docs/build_figures.py) and embed a subset of the [Archivo](https://github.com/Omnibus-Type/Archivo) typeface ([SIL Open Font License](docs/archivo-OFL.txt)). The tools mentioned belong to their respective authors and remain subject to their own licenses and terms of use.
