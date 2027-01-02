---
name: talkinghead-elegant-editing
description: Edit talking-head, podcast, and interview videos in Portrait (9:16) format using an editorial kinetic text-only style with no B-roll cutaways, a bottom-to-top horizontal linear gradient contrast bed (no radial vignette), word-by-word Gaussian blur-to-focus captions, inline typographic highlights, smooth zoom in/out, Gaussian blur transitions, warm orange film-burn flashes, jump-cut silence removal with 15ms-25ms crossfades and 1.05x-1.08x speed-up, adaptive active-speaker virtual multi-cam framing, and a strict 3-stage approval workflow. Use when the user uploads a talking-head, podcast, or interview video to edit in Portrait 9:16 with editorial kinetic text animation.
---

# Talking-Head Editorial Kinetic Editing (Portrait 9:16)

Transform raw single-camera or multi-camera talking-head, podcast, and interview footage (1 solo speaker up to 4+ speakers) into a polished Portrait (9:16) video using continuous live speaker footage paired with editorial kinetic text animation only (zero B-roll or full-screen graphic card cutaways). Execute editing in 3 gated approval stages so pacing, typography, and active-speaker framing are verified before any full render.

## When to Use

- The user uploads raw talking-head, podcast, or interview footage and asks to edit it into Portrait (9:16) using this editorial kinetic style.
- The user wants a high-impact opening hook pulled from the punchiest moments of a longer video, followed by adaptive active-speaker multi-cam editing.
- The user wants continuous speaker-focused footage with kinetic text-by-text Gaussian blur-to-focus captions, bottom-to-top linear gradient contrast bed, smooth zoom in/out, and synced SFX.

## Visual and Audio Style Standard

Maintain strict visual, typographic, motion, and sound consistency across the entire video.

### Output Format and Portrait Framing (9:16)

- Target aspect ratio: Portrait 9:16 (1080x1920, H.264, yuv420p, matching source fps, AAC stereo 48kHz). Render full-frame output only, never a BEFORE/AFTER split wrapper.
- Vertical composition: Keep the active speaker centered with eyes in the upper-middle third (30%-40% from top), balanced headroom, and clean chest/lower-third negative space for kinetic captions.

### Bottom-to-Top Linear Gradient Contrast Bed (No Radial Vignette)

- Do NOT use a radial or oval vignette. Remove any default oval/circular vignette completely.
- Apply a uniform horizontal Linear Gradient from bottom to top across all frames:
  - Color: Solid black (#000000) at the very bottom fading smoothly to 0% opacity upward.
  - Height: Cover only 30%-45% of screen height from the bottom (stopping cleanly behind the text/chest area, never touching the speaker's face).
  - Opacity: 40%-60% maximum at the bottom edge so it acts as a clean contrast bed for captions rather than a solid black block.
  - Blending Mode: Normal or Multiply so clothing texture underneath remains naturally visible.

### Continuous Speaker Footage (Zero B-Roll Cutaways)

- Keep live speaker footage continuous throughout the entire video. Do NOT cut away to full-screen B-roll clips, off-white paper cards, or full-screen blueprint list canvases.
- Convey emphasis strictly through kinetic text animation overlaid cleanly on the speaker frame.

### Typography, Inline Highlights, and Safe Margins

- Primary dialogue captions: Crisp white (#FFFFFF / #FDFDFC) in a clean modern sans-serif (Inter Bold/SemiBold) with a subtle dark drop shadow over the linear gradient contrast bed.
- Editorial serif italic accent: Pair bold sans-serif with refined serif italic (Cormorant Garamond Italic/Bold Italic or Playfair Display Italic) for contrast words, punchlines, and enumerated key terms.
- Inline periwinkle-blue highlight wipe (#94ACE8): On key conceptual words, animate a left-to-right #94ACE8 highlight wipe with a thin vertical caret behind dark charcoal (#0C0C0C) bold text directly inside the caption line without leaving the speaker frame.
- Inline olive-green emphasis banner (#738D46): For sharp punchlines, display a clean #738D46 highlight bar with bold uppercase white condensed sans-serif (Bebas Neue) positioned cleanly in the chest/lower-third zone (never over the speaker's face or eyes), optionally paired with a white serif italic accent line directly underneath.
- Clean single-phrase exit: Clear each completed caption phrase completely before the next phrase enters. Never leave lingering ghost or blurred text from previous lines.
- Portrait safe margins and pre-render audit: Enforce strict safe margins at 1080x1920 (horizontal >= 80px left/right, top >= 180px, bottom >= 280px) with automatic line wrapping and a pre-render pixel bounding-box audit confirming zero clipping and zero face overlap.

### Pacing: Jump-Cut Silence, Crossfades, and Subtle Speed-Up

- Jump-cut silence removal: Trim dead-air pauses >= 0.30s (~20 dB below 90th-percentile speech RMS), preserving ~0.08s breathing margin on each side so consonants are never clipped.
- Smooth audio crossfade: Pair every jump-cut and clip boundary with a 15ms-25ms cosine/equal-power audio crossfade so edits have zero clicks or pops.
- Subtle speed-up: Apply pitch-preserving 1.05x-1.08x speed-up (default 1.06x via ffmpeg atempo) and remap all word timestamps and SFX cues onto the sped-up timeline.

### Adaptive Virtual Multi-Camera System (1 to 4+ Speakers in 9:16)

- 1 Speaker: Alternate across 3 to 4 progressive framing tiers (Medium-Wide upper torso, Medium chest-up, Close-Up face/shoulders, Tight Close-Up on punchlines) with smooth push-ins.
- 2 Speakers: Alternate between Active-Speaker Solo Shots and 2-Person Vertical Split-Screen (50/50 stack) or establishing crop for reactions and banter.
- 3+ Speakers: Combine Active-Speaker Solo Shots with Active+Reactor 2-Person Split or multi-panel vertical grid during group reactions.
- Sharpness and cutting rules: Use INTER_LANCZOS4 sub-pixel affine resampling with safe digital zoom ceilings (<= 1.30x on 960p/1080p landscape sources) and avoid sub-1.5s flicker cuts during normal dialogue.

### Animation, Transitions, and Sound Design

- Text-by-text Gaussian blur-to-focus reveal: Sync each incoming word to vocal cadence with a fast Gaussian blur-to-sharp ramp (sigma 6-10px down to 0px), opacity fade (0% to 100%), and micro-slide (0.10s-0.18s).
- Gaussian blur cut transitions: Bridge fast opening cuts with a short Gaussian blur ramp (0.12s-0.20s, peaking at sigma 10-16px).
- Warm orange film-burn flash (#E48C40): Use sparingly (0.25s-0.35s) on major thematic pivots in the opening hook.
- Smooth zoom in/out: Apply eased continuous push-ins (1.00x to 1.08x-1.12x) and ease-in-out punch-ins (0.25s-0.45s) on emphasis beats.
- Audio mix: Normalize dialogue to -16 LUFS. Mix soft low-mid whooshes (-15 dB to -18 dB) on blur cuts, crisp marker-swipe/pop SFX (-16 dB to -20 dB) on inline highlights and banners, and warm analog shimmer (-15 dB) on film-burn flashes. Keep dialogue + SFX clean with no BGM by default unless requested.

## Staged Editing and Approval Workflow

NEVER render the full video before explicit user approval on Stage 1 and Stage 2.

1. **Stage 1: Opening Hook (Portrait 9:16)**: Inspect specs with ffprobe, transcribe with word-level timestamps, select 3 to 6 punchiest moments (scaled proportionally for shorter sources), apply jump-cuts + crossfades + 1.06x speed-up + bottom-to-top linear gradient + continuous kinetic text animation (no B-roll) + synced SFX, audit safe margins, visually inspect QC frames, and present ONLY the opening hook for review.
2. **Stage 2: Short Multi-Cam Preview (15-30s)**: After Stage 1 approval, render a representative 15-30s segment showcasing adaptive 9:16 active-speaker framing, bottom-to-top linear gradient, smooth zoom, and pacing. Present ONLY this preview for review.
3. **Stage 3: Full Video Render (Gated)**: After Stage 2 approval, render the full edited video, run an ffprobe frame-exact audit (`actual_nb_frames == expected_nb_frames`) on all chunks before concatenation, merge seamlessly with the approved opening hook, inspect at least 4 QC frames, and deliver the final Portrait 9:16 MP4.

## Gotchas

- Never add B-roll cutaways or full-screen graphic cards; keep speaker footage continuous with text animation only.
- Never use a radial/oval vignette; always use the bottom-to-top horizontal linear gradient (30%-45% height, 40%-60% max opacity, Normal/Multiply).
- Never let captions or banners cover the speaker's face or clip past safe margins (>= 80px L/R, >= 180px top, >= 280px bottom).
- Never use unguarded `np.sin(math.pi * t) ** p` in float32 SFX envelopes (clamp with `np.maximum(0.0, ...)` to prevent NaN audio).
- Always verify exact frame count and audio-video duration parity via ffprobe before delivering.
