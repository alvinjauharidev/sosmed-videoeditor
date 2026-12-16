# 🚀 AI Automation Engine — Reference Video Style Extractor

An automated, deterministic forensic pipeline that reverse-engineers any reference video into a comprehensive **`STYLE_GUIDELINE.md`** specification, visual contact sheets, color swatches, and technical metrics.

Designed for AI video engineering workflows across **HyperFrames (HTML/GSAP)**, **Remotion (React/TSX)**, **Ghost Editor (Clean OS)**, and **FFmpeg NLE**.

---

## 📦 Directory Structure

```text
ai-automation-engine/
├── bin/
│   └── extract-style         # Executable bash CLI wrapper
├── core/                     # Modular analysis and synthesis engine
│   ├── __init__.py           # Unified Python API export
│   ├── probe.py              # Video stream metadata & color transfer probe
│   ├── scene_detector.py     # Cut detection, contact sheet & keyframe extractor
│   ├── color_analyzer.py     # Dominant palette & color token extraction
│   ├── audio_analyzer.py     # EBU R128 loudness (LUFS, LRA) & cadence analysis
│   └── guideline_builder.py  # Markdown guideline synthesizer
├── extract_style.py          # Unified CLI entrypoint
├── test_engine.py            # Automated test suite (unit + integration)
├── requirements.txt          # Python dependencies
└── README.md                 # This documentation
```

---

## ⚡ Quick Start

### 1. Requirements
- Python 3.9+
- `ffmpeg` and `ffprobe` installed on system path
- Python libraries: `Pillow>=10.0.0`

```bash
pip install -r ai-automation-engine/requirements.txt
```

### 2. Run Extraction via CLI

```bash
# Using the python script directly:
python3 ai-automation-engine/extract_style.py \
  --video assets/video-reference/REFERENCE\ VIDEO.mp4 \
  --output STYLE_GUIDELINE.md \
  --json

# Or using the executable bash wrapper:
./ai-automation-engine/bin/extract-style \
  -v "assets/video-reference/REFERENCE VIDEO.mp4" \
  -o "STYLE_GUIDELINE.md" \
  --json
```

---

## 🛠️ CLI Options & Flags

| Flag | Short | Default | Description |
| :--- | :--- | :--- | :--- |
| `--video` | `-v` | *(Required)* | Path to the input reference video file (MP4, MOV, WebM). |
| `--output` | `-o` | `STYLE_GUIDELINE.md` | Path where the markdown guideline will be generated. |
| `--out-dir` | `-d` | `<video_dir>/analysis/` | Directory where contact sheets, swatches, and keyframe stills are saved. |
| `--threshold` | | `0.25` | Scene cut sensitivity (`0.15` for subtle cuts, `0.35` for hard cuts). |
| `--contact-fps`| | `1.0` | Sampling rate for the generated contact sheet grid. |
| `--title` | | Auto-generated | Custom title for the guideline document header. |
| `--json` | | `False` | Export a structured `analysis_report.json` with all numerical data. |

---

## 🔬 What the Engine Analyzes & Produces

1. **Stream Metadata & Geometry (`core/probe.py`):**
   - Precise resolution, display aspect ratio (9:16 vertical vs 16:9 landscape vs 1:1 square).
   - Display matrix rotation bake detection.
   - FPS, total frame count, container bitrates, video and audio codecs.

2. **Scene Cut & Cadence Detection (`core/scene_detector.py`):**
   - Timestamp-level scene cut boundaries using FFmpeg luminance difference filters.
   - Shot cadence metrics (Average Shot Length, cuts per second).
   - Automated 1fps overview **Contact Sheet** (`contact_sheet.jpg`).
   - Boundary keyframe extraction for optical inspection.

3. **Color Palette & Design Tokens (`core/color_analyzer.py`):**
   - Median-cut color clustering and luminance analysis across sampled keyframes.
   - Hex code mapping for:
     - Ambient background floor
     - Primary brand / accent glow
     - Secondary digital accent
     - Primary text
     - Surface / card containers
     - Deep shadows and outlines
   - High-resolution visual **Color Palette Swatch Card** (`color_palette_swatch.png`).

4. **Audio & Pacing Dynamics (`core/audio_analyzer.py`):**
   - ITU-R BS.1770-4 / EBU R128 compliance measurement.
   - Integrated Loudness (**LUFS**), Loudness Range (**LRA**), and True Peak (**dBFS**).
   - Silence gap and dialogue pause detection.

5. **Deterministic Style Guideline (`core/guideline_builder.py`):**
   - Produces a production-ready markdown file with verified numeric tables, Remotion spring configurations, GSAP easing curves, typographic scales, and engine mapping recommendations.

---

## 🐍 Python API Usage

You can also import and use the engine directly inside custom Python scripts or agent workflows:

```python
from ai_automation_engine.core import (
    probe_video,
    detect_scenes,
    analyze_palette,
    analyze_audio_loudness,
    build_style_guideline,
)

# 1. Probe technical specs
info = probe_video("assets/video-reference/reference.mp4")

# 2. Detect scene cuts
scenes = detect_scenes("assets/video-reference/reference.mp4", threshold=0.25)

# 3. Analyze audio loudness
audio = analyze_audio_loudness("assets/video-reference/reference.mp4")

# 4. Synthesize guideline markdown
guideline_md = build_style_guideline(
    probe_data=info,
    scene_data=scenes,
    color_data={"tokens": [...]},
    audio_data=audio,
    title="Custom Video Style Guideline"
)
```

---

## 🧪 Running Tests

An automated test suite is included to ensure system integrity:

```bash
python3 ai-automation-engine/test_engine.py
```
Expected output:
```text
......
----------------------------------------------------------------------
Ran 6 tests in ~6s

OK
```
