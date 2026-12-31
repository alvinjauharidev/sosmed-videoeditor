# sosmed-videoeditor

**A repeatable AI video editing system: extract the style of any reference video, then reproduce it on your own raw footage.**

`sosmed-videoeditor` is an open workflow kit for social-first video production. It combines a deterministic style-extraction engine, production-ready style guidelines, and master prompts that let multimodal LLMs or coding agents edit raw footage with the same visual language every time.

No more one-off prompts or inconsistent edits. Start from a reference you love, turn it into a measurable spec, and ship on-brand videos at scale.

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-required-007808?logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![Pillow](https://img.shields.io/badge/Pillow-10%2B-FFD43B?logo=python&logoColor=black)](https://python-pillow.org/)

---

## Why This Exists

Great short-form video is not just "cut and caption." It is a system of pacing rules, framing choices, motion curves, typography placement, color treatment, and audio levels. Most AI editing workflows lose those details between runs.

This repository makes the style the source of truth:

- **Measure** a reference video instead of guessing its visual rules.
- **Preserve** those rules in a versioned `STYLE_GUIDELINE.md`.
- **Execute** the guideline against new footage with any capable AI agent or LLM.

The result is a repeatable **Extract → Execute** loop for agencies, creators, and content teams.

---

## Core Pillars

| Pillar | What it does |
| :--- | :--- |
| **1. Style Extraction** | The Python engine probes a reference video and outputs cuts, cadence, palette tokens, loudness metrics, contact sheets, and a structured style guideline. |
| **2. Style Presets** | Ready-to-use guidelines and podcast-format skill documents that can be injected directly into an AI agent without re-extracting from scratch. |
| **3. AI Execution Prompts** | Master prompts that turn raw footage + a style guideline into an edited, QC-checked final video using Python and FFmpeg. |

---

## Repository Structure

```text
sosmed-videoeditor/
├── master-prompt/                            # Master prompts for AI video editing agents
│   ├── prompt-video-generator.md            # Auto-edit raw footage using a style guideline
│   └── prompt-video-extractor.md            # Document a finished edit back into STYLE_GUIDELINE.md
│
├── ready-guideline-style/                    # Production-ready vertical short-form style presets
│   ├── clean_talkinghead_style_guideline.md
│   └── clean+variation_talkinghead_style_guideline.md.md
│
├── podcast-style/                            # Podcast-format prompts, downloads, and cinematic skill docs
│   ├── master-prompt/
│   └── SKILLS/
│       ├── LANDSCAPE/
│       └── PORTRAIT/
│
└── reference-video-style-extractor-engine/   # Deterministic reference video analysis engine
    ├── bin/extract-style                     # CLI wrapper
    ├── core/                                 # Probe, scene, color, audio, guideline modules
    ├── extract_style.py                      # Main CLI entrypoint
    ├── test_engine.py                        # Unit & integration test suite
    ├── requirements.txt
    └── README.md                             # Engine-specific deep dive
```

---

## How the Workflow Works

```text
Reference video
      │
      ▼
[1] Extract  ──►  STYLE_GUIDELINE.md + contact sheet + palette swatch + metrics
      │
      ▼
[2] Execute  ──►  AI agent applies the guideline to raw footage with FFmpeg/Python
      │
      ▼
Final edited video  ──►  (optional) Extract the result back into a reusable guideline
```

**Stage 1 — Extract (optional but recommended).** Run the engine on any reference video to produce a deterministic style document. Use it when you want to replicate a new format or creator style.

**Stage 2 — Execute.** Attach the selected guideline and your raw footage to `master-prompt/prompt-video-generator.md`. The agent reads the technical rules, builds the processing pipeline, renders the final video, and returns QC screenshots.

**Bonus — Reverse-document a final edit.** Use `master-prompt/prompt-video-extractor.md` to turn a finished video's settings into a reusable `STYLE_GUIDELINE.md`.

---

## Quick Start

### Prerequisites

- **Python 3.9+**
- **FFmpeg** and **ffprobe** available on your system `PATH`
- **Pillow 10+** (installed from `requirements.txt`)
- Any capable multimodal LLM or coding agent for the execution prompts

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt-get update && sudo apt-get install -y ffmpeg

# Install Python dependencies
cd reference-video-style-extractor-engine
pip install -r requirements.txt
cd ..
```

### Step 1 — Extract a Style Guideline from a Reference Video

```bash
./reference-video-style-extractor-engine/bin/extract-style \
  --video path/to/reference.mp4 \
  --output ready-guideline-style/my-custom-style.md \
  --json
```

Or call the Python entrypoint directly:

```bash
python3 reference-video-style-extractor-engine/extract_style.py \
  --video path/to/reference.mp4 \
  --output ready-guideline-style/my-custom-style.md \
  --out-dir analysis/my-reference \
  --title "My Custom Style Guideline" \
  --json
```

The engine writes:

| Output | Location | Purpose |
| :--- | :--- | :--- |
| Style guideline | `--output` path (default: `STYLE_GUIDELINE.md`) | The production spec for downstream AI editing |
| Contact sheet | `<out-dir>/contact_sheet.jpg` | Visual overview of sampled frames |
| Color palette swatch | `<out-dir>/color_palette_swatch.png` | Extracted design tokens |
| Keyframe stills | `<out-dir>/frames/` | Boundary frames for inspection |
| JSON report | `<out-dir>/analysis_report.json` | Raw numerical metrics (`--json` only) |

#### CLI Options

| Flag | Short | Default | Description |
| :--- | :--- | :--- | :--- |
| `--video` | `-v` | *Required* | Path to the input reference video (MP4, MOV, WebM, etc.) |
| `--output` | `-o` | `STYLE_GUIDELINE.md` | Where to write the markdown guideline |
| `--out-dir` | `-d` | `<video_dir>/analysis/` | Directory for contact sheets, swatches, and keyframes |
| `--threshold` | | `0.25` | Scene-cut sensitivity (`0.15` subtle cuts, `0.35` hard cuts) |
| `--contact-fps` | | `1.0` | Sampling rate for the contact sheet |
| `--title` | | Auto-generated | Custom document title |
| `--json` | | `false` | Export `analysis_report.json` with all numerical data |

### Step 2 — Execute the Edit

1. Choose a guideline from `ready-guideline-style/` or use the one you extracted in Step 1.
2. Open `master-prompt/prompt-video-generator.md`.
3. Fill in the input file placeholders (raw video, guideline, optional fonts/SFX/BGM).
4. Run the prompt in your preferred multimodal LLM or coding agent with file access and Python/FFmpeg.
5. Review the returned QC screenshots and download `output_edited_final.mp4`.

> **Tip:** The execution prompts are written in Indonesian for the agent, while the technical parameters in `STYLE_GUIDELINE.md` are language-agnostic. You can translate the prompt wrapper without changing the guideline contract.

### Step 3 — Document a Finished Edit (Optional)

If you edited manually or want to capture a final timeline as a reusable spec, attach the finished video or its processing settings to `master-prompt/prompt-video-extractor.md`. It generates a complete `STYLE_GUIDELINE.md` covering export specs, pacing, zoom curves, B-roll architecture, typography, color, and audio rules.

---

## What the Extraction Engine Measures

| Area | Signals extracted |
| :--- | :--- |
| **Video metadata** | Resolution, aspect ratio, orientation, FPS, duration, codecs, bitrate, pixel format |
| **Scene & cadence** | Cut timestamps, cut count, average shot length, cuts per second |
| **Visual inspection** | Contact sheet, boundary keyframes, sampled stills |
| **Color system** | Dominant palette clusters mapped to roles (background, accent, text, surface, shadows) |
| **Audio dynamics** | EBU R128 integrated loudness (LUFS), loudness range (LRA), true peak (dBFS), silence events |
| **Guideline output** | Production-ready markdown with numeric tables and mapping hints for HTML/GSAP, Remotion, or FFmpeg pipelines |

For module-level details, see [`reference-video-style-extractor-engine/README.md`](reference-video-style-extractor-engine/README.md).

---

## Available Style Presets & Prompts

### `ready-guideline-style/`

Calibrated talking-head style documents for vertical short-form video, including pacing thresholds, zoom curves, split-demo B-roll architecture, caption typography, color grading, and audio mixing. Open a preset to inspect its exact parameters before applying it.

### `podcast-style/`

Prompts and skill documents for podcast-format production:

- `podcast-style/master-prompt/` — video download/extraction, highlight selection, and style extraction prompts.
- `podcast-style/SKILLS/LANDSCAPE/` — cinematic and multicam landscape podcast skills.
- `podcast-style/SKILLS/PORTRAIT/` — portrait cinematic podcast skills (v1 and v2).

### `master-prompt/`

- `prompt-video-generator.md` — end-to-end auto-editing from raw footage + style guideline.
- `prompt-video-extractor.md` — converts a finished edit into a complete `STYLE_GUIDELINE.md`.

---

## Customize a Guideline

When creating or editing a guideline, keep these sections explicit so an AI agent can execute them precisely:

- **Pacing & Cuts:** Silence threshold in dB, minimum pause duration, padding buffers, filler-word removal.
- **Framing & Motion:** Default and punch-in scales, anchor coordinates, transition duration, and exact easing curve.
- **B-Roll & Layout:** Panel ratios, palette hex codes, element limits, margins, borders, and enter/exit motion.
- **Typography & Captions:** Font family, sizes, colors, stroke/shadow, safe zones for Reels/TikTok/Shorts, keyword highlights, and animation timing.
- **Color & Audio:** Color filter values, vocal normalization target (e.g. `-14 LUFS`), SFX placement, and BGM auto-ducking ratios.

Use exact numbers and curves wherever possible. Guidelines with concrete values produce far more consistent renders than descriptive prose.

---

## Python API

The engine can be embedded in custom scripts. Run from the engine directory, or add it to `PYTHONPATH`:

```python
from core import (
    probe_video,
    detect_scenes,
    extract_keyframes,
    analyze_palette,
    analyze_audio_loudness,
    build_style_guideline,
)

video_path = "path/to/reference.mp4"

info = probe_video(video_path)
scenes = detect_scenes(video_path, threshold=0.25)
frame_paths = extract_keyframes(video_path, [0.5, 2.0, 5.0], "analysis/frames")
palette = analyze_palette(frame_paths)
audio = analyze_audio_loudness(video_path)

guideline_md = build_style_guideline(
    probe_data=info,
    scene_data=scenes,
    color_data=palette,
    audio_data=audio,
    title="Custom Video Style Guideline",
)

with open("STYLE_GUIDELINE.md", "w", encoding="utf-8") as f:
    f.write(guideline_md)
```

On macOS/Linux:

```bash
cd reference-video-style-extractor-engine
python3 -c "from core import probe_video; print(probe_video('path/to/reference.mp4'))"
```

---

## Testing

The engine ships with unit and integration tests:

```bash
python3 reference-video-style-extractor-engine/test_engine.py
```

> **Note:** The test suite uses a sample reference video path defined in `test_engine.py`. If that file is not present on your machine, the tests will be skipped. Update `SAMPLE_VIDEO` in `test_engine.py` to point at a local test clip before running.

---

## Scope & Limitations

- This repository is a **prompt-and-engine framework**, not a hosted app or a one-click renderer. You still bring an AI agent/LLM and a Python/FFmpeg environment to execute edits.
- Automated extraction measures objective properties such as cuts, palette, loudness, and geometry. Creative intent and fine typography still benefit from human review.
- Rendered output quality depends on the model, available tools, and source footage. Always review the QC frames before publishing.

---

## Contributing

Contributions that improve extraction accuracy, add calibrated presets, or harden the master prompts are welcome.

1. Fork the repository and create a topic branch.
2. Keep guidelines numeric and reproducible.
3. Document new presets or engine behavior in the relevant README.
4. Open a pull request with a short summary, sample input/output, and any verification steps.

For small fixes, an issue describing the problem and expected behavior is enough.

---

## License

No license file is currently included in this repository. Add a `LICENSE` file before distributing or reusing this work commercially.
