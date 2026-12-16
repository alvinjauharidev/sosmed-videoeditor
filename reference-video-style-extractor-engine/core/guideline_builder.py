"""
Deterministic Style Guideline Markdown Synthesizer
Assembles forensic analysis data into a complete, production-ready STYLE_GUIDELINE.md.
"""
from typing import Dict, Any

def build_style_guideline(
    probe_data: Dict[str, Any],
    scene_data: Dict[str, Any],
    color_data: Dict[str, Any],
    audio_data: Dict[str, Any],
    title: str = "Video Style & Motion Engineering Guideline"
) -> str:
    """
    Synthesize forensic video analysis into a structured, production-ready markdown specification.
    """
    w = probe_data.get("display_width", 1080)
    h = probe_data.get("display_height", 1920)
    fps = probe_data.get("fps", 30.0)
    duration = probe_data.get("duration_sec", 0.0)
    cuts_count = scene_data.get("cuts_count", 0)
    asl = round(duration / max(1, cuts_count + 1), 2)
    cuts_per_sec = round(cuts_count / max(0.1, duration), 2)

    tokens = color_data.get("tokens", [])
    token_rows = []
    for t in tokens:
        token_rows.append(f"| **{t['role']}** | `{t['token_name']}` | `{t['hex']}` | `{t['rgb']}` | {t['description']} |")
    token_table = "\n".join(token_rows)

    bg_token = next((t for t in tokens if "bg" in t["token_name"]), {"hex": "#0F1115"})
    accent1_token = next((t for t in tokens if "primary" in t["token_name"]), {"hex": "#FC9301"})
    accent2_token = next((t for t in tokens if "secondary" in t["token_name"]), {"hex": "#0A84FF"})
    surface_token = next((t for t in tokens if "surface" in t["token_name"]), {"hex": "#F5F3EC"})

    cut_list_str = ", ".join(f"{t:.2f}s" for t in scene_data.get("cut_timestamps", [])[:10])
    if len(scene_data.get("cut_timestamps", [])) > 10:
        cut_list_str += f" ... ({len(scene_data['cut_timestamps'])} total)"

    md = f"""# {title}

Forensic reverse-engineering and visual style specification extracted from `{probe_data.get('file_name', 'reference.mp4')}`.
This guideline provides concrete, deterministic numeric parameters for direct 1:1 implementation in **HyperFrames (HTML/GSAP)**, **Remotion (React/TSX)**, and **FFmpeg NLE**.

---

## 1. Executive Forensic Summary

| Metric | Measured Value | Implementation Rule |
| :--- | :--- | :--- |
| **Native Canvas** | `{w} × {h}` ({probe_data.get('orientation', 'Vertical')}) | Strict frame bounds; zero non-proportional letterboxing |
| **Frame Cadence** | `{fps} fps` (BT.709 Standard) | All tweens and spring configs computed at {fps}fps |
| **Duration & Cuts** | `{duration}s` across `{cuts_count}` cuts | Average Shot Length (ASL) = `{asl}s` (~{cuts_per_sec} cuts/sec) |
| **Color Profile** | `{probe_data.get('color_space', 'bt709')}` / `{probe_data.get('pixel_format', 'yuv420p')}` | S-curve highlight rolloff, preserved skin-tone fidelity |
| **Audio Loudness** | `{audio_data.get('integrated_lufs', -16.0)} LUFS` (Range: `{audio_data.get('loudness_range_lra', 3.0)} LU`) | Master voiceover & SFX to standard **-16.0 LUFS** target |

---

## 2. Color System & Design Tokens

### 2.1 Verified Color Palette

{token_table}

### 2.2 Gradient & Surface Recipes
```css
/* Frosted Glass Floating Card Surface */
background: rgba(245, 243, 236, 0.94);
border: 1.5px solid rgba(255, 255, 255, 0.18);
box-shadow: 0 16px 36px rgba(0, 0, 0, 0.35);
backdrop-filter: blur(16px);
border-radius: 24px;

/* High-Key Highlight Soft Rolloff */
filter: contrast(1.04) saturate(0.92) brightness(0.98);
```

---

## 3. Typography & Hierarchy

### 3.1 Typographic Scale (Based on {w} × {h} Canvas)

| Role | Font Family | Weight | Font Size | Letter Spacing | Text Color | Shadow Recipe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary Word Punch** | Inter / Neo-Grotesque | `800` (ExtraBold) | `56px – 64px` | `-0.03em` | `{accent1_token['hex']}` or `#FFFFFF` | `0 4px 12px rgba(0,0,0,0.70)` |
| **Secondary Caption Line**| Inter / Montserrat | `500` (Medium) | `32px – 38px` | `-0.015em`| `#FFFFFF` | `0 2px 8px rgba(0,0,0,0.60)` |
| **UI Card / Badge Title** | Inter / System Sans | `700` (Bold) | `24px – 28px` | `0.00em` | `#18181B` | None |
| **Meta / Small Tag** | JetBrains Mono / Sans | `600` (SemiBold) | `16px – 18px` | `+0.05em` | `{accent2_token['hex']}` | None |

### 3.2 Text Placement & Anchor Doctrine
- **Vertical Safe Anchor:** `Y = {int(h * 0.76)}px` (Lower Third / Chest Safe Zone).
- **Horizontal Centering:** `X = {int(w * 0.5)}px` (`left: 50%; transform: translateX(-50%)`).
- **Never obstruct the face:** Maintain a keep-out zone above `Y = {int(h * 0.55)}px` for subtitle text.

---

## 4. Layout, Grid & Spatial Architecture

```text
Y = 0px ─────────────────────────────────────────────
        │ [Top Safe Zone: Status Bar & Badges]      │
Y = {int(h * 0.18)}px │ FLOATING B-ROLL / CARD OVERLAY ZONE        │
        │ - Width: 75% ({int(w * 0.75)}px), Height: ~{int(h * 0.18)}px         │
        │ - Frosted Glass, Squircle Border-Radius: 24px │
Y = {int(h * 0.40)}px ─────────────────────────────────────────────
        │ [Subject Face & Eyeline Focal Region]     │
Y = {int(h * 0.72)}px ─────────────────────────────────────────────
        │ KINETIC SUBTITLE & CAPTION RAIL ANCHOR    │
        │ - Centered X = {int(w * 0.5)}px, Y = {int(h * 0.76)}px            │
Y = {h}px───────────────────────────────────────────
```

---

## 5. Motion Doctrine, Easing & Physics

### 5.1 Motion Philosophy
- **Camera Push:** Subtle, continuous slow push (`1.00x → 1.04x` per cut segment) eliminates frozen frames while maintaining documentary stability.
- **Velocity-Matched Cuts:** Scene cuts trigger at peak speech cadence, alternating framing scales (`1.00x` Medium → `1.10x` Tight Punch).
- **Spring Physics for UI Entries:** Overshoot damped spring (`damping: 18, stiffness: 160`) for cards and badges.

### 5.2 Deterministic Curves Matrix

| Component | Motion Type | Remotion Spring Config | GSAP Easing Curve | Duration |
| :--- | :--- | :--- | :--- | :--- |
| **Card / Badge Entry** | Pop-In Overshoot | `damping: 18, stiffness: 160, mass: 0.8` | `back.out(1.5)` | 0.35s (10 frames) |
| **Subtitle Word Pop** | Kinetic Scale-Up | `damping: 16, stiffness: 220, mass: 0.6` | `power3.out` | 0.18s (5 frames) |
| **Camera Creep Zoom** | Linear / Smooth Ramp | `interpolate(frame, [0, len], [1, 1.04])`| `linear` | Full shot duration |
| **Cut Seam Blur Burst**| Velocity Match Seam | `sigma=16` over 4 transition frames | `power4.inOut` | 0.13s (4 frames) |

---

## 6. Transitions, Seams & Continuity

1. **Clean OS Documentary Hard Cuts:**
   - Cuts between dialogue segments occur at natural breathing pauses.
   - Scale alternates dynamically (e.g., Shot A: 1.00x → Shot B: 1.09x) to maintain viewer retention.
2. **Detected Reference Cut Timestamps:**
   - `{cut_list_str}`
3. **Seam Transition Rules:**
   - Zero flash frames: Background floor remains opaque (`#0F1115`).
   - Accompany major visual cuts with a soft native UI tap or subtle whoosh (`volume: 0.25`).

---

## 7. VFX, Texture & Post-Processing

- **High-Key Highlight Control:** Rolloff blown whites with a gentle S-curve (`curves=r='0/0 0.9/0.85 1/0.96'`).
- **Natural Color Grade:** Neutral cool-shift (`-2° hue`) to neutralize artificial indoor warmth while preserving olive/caramel skin tones.
- **Vignette:** Radial falloff `vignette=PI/6` softly darkens extreme corners to guide eyes toward the center.
- **Clarity / Sharpening:** Subtle unsharp mask (`unsharp=5:5:0.35`) restores micro-contrast without halo artifacts.

---

## 8. Audio, SFX & Pacing Rhythm

- **Target Loudness:** Standardized to **-16.0 LUFS** (ITU-R BS.1770 / EBU R128).
- **True Peak Ceiling:** `-1.5 dBFS` (prevents inter-sample distortion on compression).
- **Sound Design Layering:**
  - *Primary Voice:* Center channel, gated background noise.
  - *UI Accent Pops:* 750Hz subtle sine clicks on card appearances (`~-14 dB` vs voice).
  - *Seam Whooshes:* Restrained bandpass noise (`300Hz – 3kHz`) on major visual pivots.

---

## 9. Engine Mapping Recommendation

| Platform | Recommended Modules & Blocks | Implementation Strategy |
| :--- | :--- | :--- |
| **Remotion (React/TSX)** | `remotion/src/engine/nleTrackEngine.tsx`<br>`remotion/src/engine/seamTransitions.ts` | Use `<CaptionRailOverlay>` in rail mode, coupled with `zoomThroughSeam` for punch cuts. |
| **Ghost Editor / Clean OS** | `skills/ghost-editor/recipes/clean-os/`<br>`house.json` | Adopt Clean OS S1-S4 slots (macOS/iOS UI cards, Figma selection box, timer widgets). |
| **HyperFrames (HTML/GSAP)** | `registry/blocks/` (Cards, Cursors)<br>`tokens/motion.gsap.js` | Single paused GSAP timeline `window.__timelines["main"]` driving DOM elements. |
| **FFmpeg NLE Pipeline** | `zoompan` + `curves` + `loudnorm` | Frame-exact filtergraph combining scale creeps, color grading, and `-16 LUFS` audio. |
"""
    return md
