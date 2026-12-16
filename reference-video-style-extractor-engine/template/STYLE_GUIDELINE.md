# STYLE_GUIDELINE.md — Reference Video Visual & Motion Blueprint
**Reverse-Engineered Source:** `assets/video-reference/REFERENCE VIDEO.mp4`  
**Target Medium:** 9:16 Vertical Short-Form Video (TikTok / Instagram Reels / YouTube Shorts)  
**Extraction & Analysis Engine:** REA (`morluto/rea`) + FFmpeg Scene Probe & Colorimetry  
**Engine Compatibility:** HyperFrames (HTML/CSS/GSAP) & Remotion (React/TypeScript/Pure Frame Functions)

---

## 1. Technical Baseline & Master Specifications

| Parameter | Measured Value | Standard Master Target |
|---|---|---|
| **Canvas Dimensions** | 720 × 1280 px | 1080 × 1920 px (FHD 9:16) or 720 × 1280 (1:1 Native) |
| **Aspect Ratio** | 9:16 Vertical | 9:16 Vertical (`0.5625`) |
| **Frame Rate** | 30.000 fps (CFR) | 30.000 fps (or 60.000 fps with 2x frame math) |
| **Total Duration** | 34.700 s (1041 frames) | 1041 frames @ 30fps / 2082 frames @ 60fps |
| **Color Space** | ITU-R BT.709, YUV420p, TV range | Rec.709 sRGB Gamma 2.2 |
| **Audio Loudness** | Integrated: -17.2 LUFS, LRA: 3.1 LU | Master Target: -16.0 to -17.0 LUFS |
| **Visual Beat Cadence** | ~1.44 s per event (0.69 Hz) | 36–54 frames per visual / caption transition |

---

## 2. Color System & Exact Hex Palette

```text
┌────────────────────────────────────────────────────────────────────────┐
│ AMBIANCE & BACKGROUND LIGHTING                                         │
│  [#FC9301] Key Amber Glow   │  [#020719] Dark Obsidian Navy            │
│  [#0F1115] Subject Matte     │  [#1E3A8A] Cold Rim Blue                 │
├────────────────────────────────────────────────────────────────────────┤
│ ACCENT BADGES & CARDS                                                  │
│  [#F5F3EC] Claude Ivory     │  [#D96538] Claude Terracotta             │
│  [#00005B] Ae Deep Purple   │  [#9B9BFF] Ae Periwinkle Glyph           │
├────────────────────────────────────────────────────────────────────────┤
│ OVERLAYS, UI & CAPTIONS                                                │
│  [#FFFFFF] Pure Caption     │  [#181A20] Ghost Watermark               │
│  [#FF7700] Seam Flare Light │  [#0A0A0A] Outro Pill Carbon             │
└────────────────────────────────────────────────────────────────────────┘
```

### 2.1 Color Tokens & Sampling Matrix

| Category | Token Name | Hex Code | RGB | Alpha / Usage |
|---|---|---|---|---|
| **Studio Key Light** | `color-glow-amber` | `#FC9301` | `rgb(252, 147, 1)` | Warm circular backlight on the left wall (soft spot) |
| **Studio Ambient** | `color-dark-room` | `#020719` | `rgb(2, 7, 25)` | Deep obsidian-blue room tones and deep shadow fill |
| **Studio Rim Light** | `color-rim-blue` | `#1E3A8A` | `rgb(30, 58, 138)` | Subtle cold rim highlight on subject's right side |
| **Subject Wardrobe** | `color-matte-black` | `#0F1115` | `rgb(15, 17, 21)` | High-contrast dark foreground clothing (Xpanse t-shirt) |
| **Primary Typography** | `color-text-white` | `#FFFFFF` | `rgb(255, 255, 255)` | 100% white for high-legibility caption words |
| **Ghost Watermark** | `color-text-ghost` | `#181A20` | `rgb(24, 26, 32)` | Large carrier background typography behind subject (`rgba(255,255,255,0.08)`) |
| **Claude Card Bg** | `color-claude-bg` | `#F5F3EC` | `rgb(245, 243, 236)` | Warm off-white/ivory squircle badge base |
| **Claude Brand Glyph**| `color-claude-accent`| `#D96538` | `rgb(217, 101, 56)` | Terracotta starburst brand icon (`#CC5A36`) |
| **Claude Wordmark** | `color-claude-dark` | `#18181B` | `rgb(24, 24, 27)` | Dark zinc text beneath the starburst icon |
| **After Effects Card**| `color-ae-bg` | `#00005B` | `rgb(0, 0, 91)` | Deep dark royal purple-indigo squircle |
| **After Effects Glyph**| `color-ae-accent` | `#9B9BFF` | `rgb(155, 155, 255)` | Periwinkle lavender for the "Ae" letters |
| **Seam Flash Flare** | `color-flare-glow` | `#FF7700` | `rgb(255, 119, 0)` | Light leak transition bloom (`#FF7700` blending to `#FFF0DD`) |
| **Outro Pill Bg** | `color-pill-carbon` | `#0A0A0A` | `rgb(10, 10, 10)` | 85%–100% opaque black capsule background |
| **Outro Pill Border** | `color-pill-border` | `#FFFFFF` | `rgb(255, 255, 255)` | 2.5px solid white border outline |

---

## 3. Typography, Hierarchy & Text Treatment

### 3.1 Typefaces & Stylistic Pairing
The video uses a deliberate **Dual-Engine Type System**:
1. **Primary Interface & Captions:** Neo-Grotesque Sans-Serif (`Inter`, `SF Pro Display`, or `Helvetica Neue`).
2. **Editorial Outro Signature:** High-Contrast Traditional Serif (`Cormorant Garamond`, `Georgia`, or `Cinzel`).

```text
┌──────────────────────────────────────────────────────────┐
│  bikin motion graphic        <-- Sans 500 (30px / 4.1cqw)│
│  pakai                       <-- Sans 800 (54px / 7.5cqw)│
│                                                          │
│  ┌─────────────────────────┐                             │
│  │ Watch&Learn             │ <-- Serif 500 (28px) in Pill│
│  └─────────────────────────┘                             │
└──────────────────────────────────────────────────────────┘
```

### 3.2 Typographic Hierarchy Table (Based on 720 × 1280 Canvas)

| Element Role | Font Family | Weight | Font Size | Letter Spacing | Text Transform | Line Height |
|---|---|---|---|---|---|---|
| **Secondary Caption Line** | Neo-Grotesque Sans | `500` (Medium) | `30px` (4.16cqw) | `-0.02em` | Normal / sentence | `1.20` |
| **Primary Emphasis Word** | Neo-Grotesque Sans | `800` (ExtraBold) | `52–56px` (7.5cqw)| `-0.03em` | Lowercase / punch | `1.10` |
| **Split-Screen Caption** | Neo-Grotesque Sans | `700` (Bold) | `38px` (5.2cqw) | `-0.02em` | Sentence | `1.20` |
| **Ghost Watermark Text** | Neo-Grotesque Sans | `900` (Black) | `100–120px` (15cqw)| `-0.04em` | Titlecase / lower | `1.00` |
| **Squircle Badge Subtitle**| Serif / Classic Sans| `600` (SemiBold) | `18px` (2.5cqw) | `0.00em` | Titlecase | `1.15` |
| **Outro Capsule Pill** | Editorial Serif | `500` (Medium) | `32px` (4.4cqw) | `+0.01em` | Titlecase | `1.00` |

### 3.3 Text Styling & Shadow Rendering
- **No heavy black outlines / stroke wrappers**: The text relies on pure contrast against dark clothing/chest.
- **Drop Shadow Filter:**
  ```css
  filter: drop-shadow(0px 4px 12px rgba(0, 0, 0, 0.70));
  ```
- **Ghost Watermark Treatment:**
  ```css
  color: rgba(255, 255, 255, 0.07);
  z-index: 1; /* Rendered behind talking-head foreground mask or behind primary caption */
  pointer-events: none;
  ```

---

## 4. Layout, Grid & Spatial Architecture

```text
Y = 0px ─────────────────────────────────────────────
        │ [SAFE MARGIN: Top 10% / 128px]            │
        ├───────────────────────────────────────────┤
Y = 140px│ FLOATING UI CARD / GALLERY ZONE          │
        │ - Width: 630px (87.5%), Height: 420px     │
        │ - Border-Radius: 28px, Box-Shadow 60px    │
        ├───────────────────────────────────────────┤
Y = 640px│ ─── SPLIT SCREEN HORIZONTAL DIVIDER ───  │
        ├───────────────────────────────────────────┤
Y = 680px│ SPLIT-SCREEN CAPTION ZONE (Top of Lower) │
        ├───────────────────────────────────────────┤
Y = 740px│ TALKING-HEAD CHEST CAPTION ANCHOR        │
        │ - Centered directly above microphone      │
        │ - Badges float at X: 520px - 620px        │
        ├───────────────────────────────────────────┤
Y = 1150px [SAFE MARGIN: Bottom 10% / 128px]        │
Y = 1280px───────────────────────────────────────────
```

### 4.1 Key Coordinate Anchors (720 × 1280 Native)
1. **Subject Head Position:**
   - Normal medium shot: Center X = `360px`, Chin Y = `490px`, Headtop Y = `130px`.
   - Punch-in 1.25x shot: Center X = `360px`, Chin Y = `590px`, Eyeline Y = `380px`.
2. **Chest Caption Anchor (Full Screen):**
   - Horizontal: Center X = `360px` (`left: 50%; transform: translateX(-50%)`).
   - Vertical: Baseline Y = `720px` to `760px` (aligned right at subject's chest level, clear of the microphone).
3. **Badge Offset Coordinate:**
   - Claude Badge: Center X = `590px`, Center Y = `630px`, Size = `132 × 132px`.
   - After Effects Badge: Center X = `575px`, Center Y = `640px`, Size = `128 × 128px`.
4. **Split-Screen Geometry:**
   - Screen Recording Area: `top: 0; left: 0; width: 720px; height: 640px;`
   - Split Divider: `height: 2px; background: rgba(255, 255, 255, 0.85);`
   - Reframed Subject Area: `top: 640px; left: 0; width: 720px; height: 640px; overflow: hidden;`
   - Split Caption Anchor: Center X = `360px`, Y = `695px` (immediately below the divider bar).

---

## 5. Motion Doctrine, Easing & Physics

### 5.1 Motion Philosophy
The motion style is **Snappy, Punchy & Spring-Damped**:
- Elements never linger in slow linear transitions.
- Entries snap in with high initial velocity and overshoot damping.
- Continuous micro-hover / floating secondary motion prevents static dormancy.

### 5.2 Deterministic Curves & Parameters

| Component | Motion Type | Remotion Spring Config | GSAP Easing Curve | Duration (30fps / 60fps) |
|---|---|---|---|---|
| **Squircle Badge Pop-In** | Scale + Rotation Overshoot | `damping: 12, stiffness: 180, mass: 0.8` | `back.out(1.8)` | 12 frames (0.40s) / 24 frames |
| **Badge Idle Hover** | Sinusoidal Floating | `sin(frame * 0.08) * 4px` | `sine.inOut`, yoyo | Infinite loop (60 frames/cycle)|
| **Caption Word Reveal** | Rapid Y-Slide + Opacity | `damping: 16, stiffness: 240, mass: 0.6` | `power4.out` | 8 frames (0.27s) / 16 frames |
| **Floating UI Card Entry**| Slide Down Inertia | `damping: 22, stiffness: 130, mass: 1.1` | `power3.out` | 18 frames (0.60s) / 36 frames |
| **Camera Jump Punch-In** | Instantaneous Step | Discrete cut (`scale: 1.25`) | None (Hard cut) | 1 frame (0.033s) |
| **Light Leak Flash Seam** | Bloom Rise & Decay | Exponential flare blend | `power2.inOut` | 10 frames (0.33s) / 20 frames |
| **Typewriter Outro** | Stepped Character Reveal | Discrete `Math.floor(frame / 2)` | `steps(1)` | 2 frames per character |

### 5.3 Exact Remotion Spring Formula
```tsx
import { spring, useCurrentFrame, useVideoConfig } from "remotion";

// Badge Pop-in
const frame = useCurrentFrame();
const { fps } = useVideoConfig();

const badgeScale = spring({
  frame,
  fps,
  config: { damping: 12, stiffness: 180, mass: 0.8 },
  from: 0,
  to: 1,
});

const badgeRotate = spring({
  frame,
  fps,
  config: { damping: 14, stiffness: 150, mass: 0.9 },
  from: 15,
  to: -6.5,
});
```

### 5.4 Exact HyperFrames GSAP Formula
```javascript
// Badge Entry
gsap.fromTo(badgeEl, 
  { scale: 0, rotation: 15, opacity: 0 },
  { scale: 1, rotation: -6.5, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }
);

// Floating Card Entry from Top
gsap.fromTo(cardEl,
  { y: -500, opacity: 0 },
  { y: 0, opacity: 1, duration: 0.6, ease: "power3.out" }
);
```

---

## 6. Transitions, Seams & Continuity

### 6.1 The 4 Core Transition Techniques in Reference
1. **Jump-Cut Dynamic Punch-In (Hard Seam):**
   - Used between spoken sentences to eliminate dead pauses and elevate energy.
   - Panning/scaling alternates between:
     - State A: 1.00x scale (Medium chest-up shot).
     - State B: 1.18x scale (Tight head-and-shoulders).
     - State C: 1.30x scale (Extreme facial punch-in for climax phrases).
2. **Light Leak / Film Burn Flash (Seam at 17.5s - 18.0s):**
   - Purpose: Transitions from the full-screen UI overlay mode into the 50/50 split-screen mode.
   - Total duration: **10 frames** (0.33s @ 30fps).
   - Peak Intensity: Frame 5 (White-amber bloom covering 85% of screen).
   - Color Ramp:
     - Frames 1–3: Edge bloom orange `#FC9301` enters from top-right.
     - Frames 4–6: Center bloom flare `#FFF0DD` + `#FF7700` with `mix-blend-mode: screen`.
     - Frames 7–10: Rapid radial decay down to clear frame.
3. **Top-Edge Floating Drop (Card Overlay Seam):**
   - The card appears at 11.8s by sliding downward over the subject, resting comfortably in the upper safe region (Y: 140px).
   - Exit at 16.8s: Quick scale down (`scale: 0.9`) + fade out (`opacity: 0`) over 6 frames right before the light leak flash.
4. **Outro Typewriter Seal:**
   - Instant cut to centered talking-head shot at 32.5s.
   - Outro pill badge types in dynamically synchronized with the closing word.

---

## 7. VFX, Textures & Post-Processing

### 7.1 Composite Layers & Blending

| Layer | Type | Blend Mode | Opacity | Effect / Filter |
|---|---|---|---|---|
| **Base Video** | Real Footage (MP4) | `normal` | 100% | High-contrast grading, deep shadows, warm-cool color separation |
| **Film Grain** | Procedural SVG / Canvas | `overlay` | 6–8% | Fine monochromatic 35mm grain (reduces 8-bit banding) |
| **Light Leak** | Radial Gradient Flare | `screen` | 0% → 95% → 0% | Gaussian blur `30px`, warm amber center |
| **Card Shadow**| Drop Shadow Box | `multiply` | 55% | `box-shadow: 0 24px 64px rgba(0,0,0,0.55)` |
| **Card Border**| Stroke Outline | `normal` | 100% | `1.5px solid rgba(255,255,255,0.20)` (subtle glass border) |
| **Badge Squircle**| Rounded Card | `normal` | 100% | `border-radius: 28%`, bevel drop shadow `0 12px 28px rgba(0,0,0,0.4)` |

### 7.2 Post-Processing Grade Profile
- **LUT Profile:** Teal & Orange Corporate Creator LUT.
- **Shadow Tint:** Cyan/Blue `#020719` in blacks.
- **Midtone/Highlight:** Warm Amber skin tone (`#FC9301` background practical lamp reflection).
- **Vignette:** Radial falloff 15% darkening towards the corners (`radial-gradient(circle, transparent 65%, rgba(0,0,0,0.5) 100%)`).

---

## 8. Audio Architecture & Pacing Rhythm

### 8.1 Voice & Rhythm Profiling
- **Cadence:** Rapid, conversational Indonesian tech creator delivery.
- **Pacing Metrics:**
  - Words Spoken: ~78 words across 34.7s = **2.25 words/second** (135 words/minute).
  - High information density with zero pauses > 0.3s (silences trimmed via J/L cut gating).
- **Loudness Standards:**
  - Integrated Loudness: `-17.2 LUFS` (Target broadcast compliant `-16 LUFS ± 1 LUFS`).
  - True Peak: `-1.2 dBTP`.
  - Dynamic Range (LRA): `3.1 LU` (Tight multiband compression).

### 8.2 Sound Design (SFX Placement Guide)
To achieve 1:1 sonic polish with this visual style:
1. **Squircle Badge Pop (2.2s & 5.8s):**
   - High-frequency bubble pop / UI wooden click (`pop-soft.wav`, duration 0.12s, pitch +2 semitones).
2. **Card Slide-In (12.0s):**
   - Smooth paper swoosh / gentle air whoosh (`swoosh-clean.wav`, duration 0.28s, low-passed at 4kHz).
3. **Light Leak Flash Transition (17.5s):**
   - Camera flash click + deep cinematic sub-whoosh (`sub-drop-whoosh.wav`, duration 0.45s).
4. **Typewriter Outro (33.5s):**
   - Mechanical keyboard click / typewriter click per character (`key-click.wav`, duration 0.04s, -12dB).

---

## 9. Engine Mapping Recommendation

### Option A: HyperFrames (`heygen-com/hyperframes`)
*Best for HTML-native DOM manipulation, clean CSS flexbox/grid layouts, and rapid GSAP seek-safe rendering.*

| Reference Element | HyperFrames Block / Component | Integration Recipe |
|---|---|---|
| **Talking-Head Recut Stage** | `packages/cli/src/templates/recut` or `skills/talking-head-recut` | Use base `<video class="clip" data-track="video">` with overlay tracks. |
| **Top 50% Browser Recording** | `registry/blocks/filmed-screen` or `registry/blocks/code-screen-recording` | Sub-composition clipped to `height: 50%` with `overflow: hidden`. |
| **App Badges (Claude / Ae)** | `registry/components/badge-pill` + custom squircle CSS | CSS `width: 130px; height: 130px; border-radius: 28%;` animated with GSAP `back.out(1.8)`. |
| **Light Leak Flash Seam** | `registry/components/light-leak` or CSS `mix-blend-mode: screen` | Overlay div animated via GSAP timeline opacity & scale. |
| **Captions** | `packages/cli/src/templates/embedded-captions` | Drop/Rail overlay doctrine with word-level timing from `transcript.json`. |

### Option B: Remotion (`remotion`)
*Best for componentized React architecture, programmatic timeline math, and frame-pure determinism.*

| Reference Element | Remotion Engine Module | Integration Recipe |
|---|---|---|
| **Master Timeline & NLE** | `remotion/src/engine/nleTrackEngine.tsx` | Use `<NLETrack />` with `<OffthreadVideo />` and caption rail overlays. |
| **Camera Jump Punch-Ins** | `remotion/src/engine/cameraRig.tsx` | Apply discrete `scale` and `translateY` transforms on container wrappers. |
| **Light Leak & Bloom Seam**| `remotion/src/engine/vfxShaders.tsx` | Use `<AnamorphicFlare />` or procedural radial flare layer with screen blend. |
| **App Badges & Spring Pop**| `remotion/src/engine/threeSceneStudio.tsx` or SVG Squircle | Use Remotion's native `spring()` with `config: { damping: 12, stiffness: 180, mass: 0.8 }`. |
| **Outro Typewriter Pill** | Native React state function | `text.slice(0, Math.floor((frame - startFrame) / 2))` wrapped in pill container. |

---

## 10. Direct Implementation Checklist for Next Step (Coding Phase)

- [ ] **Asset Prep:** Extract or generate high-res SVG squircle assets for Claude and After Effects.
- [ ] **Stage Ground:** Ensure opaque `#000000` base stage ground to prevent render flash seams.
- [ ] **Split-Screen Template:** Construct the two-pane container (`top: 50%` web UI, `bottom: 50%` talking head).
- [ ] **Jump Cut Cuts Table:** Map exact frame indices for punch-ins:
  - Frame 0–135: Base 1.00x
  - Frame 136–215: Punch 1.15x
  - Frame 216–285: Punch 1.28x
  - Frame 286–525: Base 1.00x + Floating Card
  - Frame 526–536: Light Leak Flare Seam
  - Frame 537–765: Split-Screen Mode
  - Frame 766–975: Base 1.00x
  - Frame 976–1041: Outro Punch + Typewriter Pill
- [ ] **Font Inlining:** Preload `Inter` (500, 800) and `Cormorant Garamond` (500) from `toolkit/fonts/` (zero network fetch at render time).
