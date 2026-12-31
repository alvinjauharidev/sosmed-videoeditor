---

## name: podcast-cinematic-portrait description: Edit podcast, interview, and talking-head videos in Portrait (9:16) format using a cinematic reference style with high-impact opening highlight hooks (clean frame, no lower-third badge, no ending blackscreen title card), kinetic word-by-word typography (#FDFDFC white and #F1A30D amber/gold highlights, clean exit with no ghost/defocused preceding text) with portrait-aware positioning and safe-margin clamping, all-frame subtle depth vignette with localized text scrim and crisp drop shadow for clear text legibility, jump-cut silence removal with smooth audio crossfades and subtle 1.05x–1.08x pacing speed-up, smooth zoom in/out, dialogue + synced SFX only (no BGM by default), an adaptive speaker-flexible virtual multi-cam simulation (dynamically scaling for 1 to 4+ speakers across Group/Split, Medium, Close-up, and Tight Close-up framing), exact per-chunk frame sync verification, and a strict 3-stage approval workflow (1-minute opening first, short multi-cam preview second, full render only after final approval). Use when the user uploads a podcast or interview video to edit into portrait 9:16 with this reference styling, asks for a cinematic opening hook, or requests adaptive virtual multi-cam active-speaker framing.

# Podcast Cinematic Editing (Portrait 9:16)

Transform raw single-camera or multi-camera podcast, interview, and talking-head footage (any speaker count: 1 solo speaker up to 4+ speakers) into a polished, studio-grade **Portrait (9:16)** multi-camera experience modeled on the user's cinematic reference style. Execute editing in strict approval stages (opening hook first, short multi-cam preview second, full render only after final approval) so the user never waits for a long full render before approving the style and framing.

## When to Use

* The user uploads raw podcast, interview, or talking-head footage (landscape or portrait, solo or multi-speaker) and asks to edit it into portrait (9:16) using their saved reference style or guideline.
* The user requests a high-impact vertical opening highlight hook pulled from the strongest moments of a longer video.
* The user asks for flexible virtual multi-cam simulation that adapts to the number of speakers, dynamic speaker-focused cutting, tight jump-cut silence pacing (with smooth crossfades and 1.05x–1.08x speed-up), clean kinetic word-by-word captions with amber highlights, Gaussian blur transitions, and synced sound design.

## Visual and Audio Style Standard

Maintain strict consistency across every frame of the video.

### Output Format and Portrait Framing (9:16)

* **Target aspect ratio**: Portrait 9:16 (standard 1080x1920, or matching highest clean vertical resolution derived from source).
* **Vertical composition and headroom**: Position active speakers cleanly along the vertical centerline or subtle rule-of-thirds eye line (eyes positioned roughly in the upper-middle third, around 30%–40% from top of frame) with balanced headroom and natural posture, leaving clean negative space for kinetic typography.

### Color Palette, Contrast, and Typography

* **Primary text color**: Crisp white (`#FDFDFC` / `#FFFFFF`) for neutral words and setup clauses.
* **Highlight text color**: Warm amber/gold (`#F1A30D`, acceptable range `#F0A500` to `#F5A623`) for emotional keywords, punchlines, and core takeaways.
* **Clean frameless layout**: Do NOT add a persistent lower-third badge (such as `DI EPISODE KALI INI` or `ON THIS EPISODE`) unless the user explicitly asks for one.
* **All-frame subtle depth vignette and text legibility**: Preserve the original lighting, skin tones, and background naturally while applying a subtle, uniform cinematic depth vignette across ALL frames of the video (never only on partial clips), paired with a subtle localized dark gradient scrim behind the caption zone and a crisp soft drop shadow so white (`#FDFDFC`) and amber (`#F1A30D`) typography stays sharp and clearly legible even over bright clothing or outdoor backgrounds.
* **Font family**: Clean modern geometric or grotesque sans-serif (such as Inter, Helvetica Neue, Plus Jakarta Sans, or Montserrat) using weight and style contrast rather than multiple clashing fonts.
* **Typographic hierarchy**: Pair Regular/Medium white text with Bold/ExtraBold amber keywords (1.2x to 1.5x larger, often ALL CAPS). Use bold italic amber or condensed uppercase selectively for dramatic inflection, and amber quotation marks for quoted thoughts.
* **Clean single-line exit (no residual/ghost preceding text)**: Display only the active kinetic line. Once a line finishes and the next line enters, clear the previous line completely—do NOT leave defocused, blurred, or faded residual text ("bekas teks") lingering above the new line.
* **Portrait placement and anti-clipping safe margins**: Position kinetic typography in clean negative space that adapts to the active portrait framing—primarily in the lower-middle / chest-to-lower-third safe zone (below the speaker's chin/shoulders) or the upper-third headroom zone (above the speaker's head), or along the center split boundary on multi-speaker stacked layouts—NEVER covering any speaker's face or eyes. Enforce strict portrait safe margins at 1080x1920 (horizontal `>= 80px` from left and right frame edges, top `>= 180px`, and bottom `>= 280px` to avoid vertical-platform UI overlap) with automatic line wrapping, clamping, and a pre-render bounding-box audit across every line of every clip so no word ever clips off-screen.

### Pacing: Jump-Cut Silence, Audio Crossfade, and Subtle Speed-Up

* **Jump-cut silence removal**: Automatically detect and trim dead-air/silence pauses (e.g., pauses `>= 0.30s` at `~20 dB` below the clip's 90th-percentile speech RMS, keeping a natural `~0.08s` breathing margin on each side so speech stays natural and consonants are never clipped) to maintain tight, engaging retention.
* **Smooth audio crossfade**: Pair every silence jump-cut and every clip cut with a smooth `15ms–25ms` audio crossfade so edits are seamless with zero clicks or pops.
* **Subtle speed-up (`1.05x–1.08x`)**: Apply a subtle pitch-preserving speed-up (`1.05x` to `1.08x`, default `1.06x` via `atempo` on audio and frame-exact remapping on video) and remap all word-level kinetic caption timestamps and SFX triggers onto the sped-up timeline so captions and sound effects remain frame-accurate.

### Adaptive Virtual Multi-Camera System (Flexible for 1 to 4+ Speakers in 9:16)

Simulate a professional multi-camera podcast studio using ONLY the original footage via intelligent vertical digital cropping, reframing, split-screen compositing, and smooth sub-pixel zoom transitions. Never generate new scenes, fake speakers, or artificial perspectives that distort the original footage. Always preserve original facial identity, natural proportions, lighting, background, audio, and lip-sync.

Dynamically adapt the virtual camera pool based on the actual number of speakers in the video:

* **1 Speaker (Solo Talking-Head)**: Build pacing using 3 to 4 progressive framing tiers on the solo speaker (Medium-Wide upper torso, Medium chest-up, Close-Up face and shoulders, and Tight Close-Up for punchlines/emphasis) combined with subtle smooth push-ins and reframed angle shifts to maintain visual rhythm.
* **2 Speakers**: Alternate fluidly between Active-Speaker Solo Shots (Medium, Close-Up, Tight Close-Up) and a 2-Person Vertical Split-Screen (top/bottom 50/50 stack) or wide establishing crop for banter, simultaneous laughter, reactions, and topic resets.
* **3 Speakers**: Combine Active-Speaker Solo Shots (Medium, Close-Up, Tight Close-Up) with a Dynamic 2-Person Split-Screen (active speaker + primary reacting speaker) and a 3-Way Vertical Layout (3 stacked panels or 1 top active + 2 bottom split) during group reactions, crosstalk, or establishing beats.
* **4+ Speakers**: Combine Active-Speaker Solo Shots with an Active+Reactor 2-Person Split, a 2x2 Vertical Grid / Multi-Panel Layout, or a smartly reframed/panned wide group shot for establishing context, group laughter, and multi-way dialogue—automatically prioritizing whoever is speaking or reacting most expressively.

Core virtual shot types (drawn flexibly from the pool above):

* **Group / Establishing / Split View**: Shows multiple speakers together (via vertical split-screen, grid, or smart wide framing) for context, reactions, overlapping dialogue, laughter, and topic resets. (For 1 speaker, serves as the widest upper-body anchor shot.)
* **Medium Shot**: Reframes onto the active speaker's upper body and hand gestures in 9:16 for natural conversational pacing.
* **Close-Up Shot**: Reframes onto the active speaker's face and shoulders during engaged explanations, stories, or reactions.
* **Tight Close-Up Shot**: Tighter facial crop reserved for important statements, punchlines, emotional moments, or strong emphasis.

Switching and sharpness rules:

* Automatically switch between available virtual angles based on speaker count, active speaker dialogue, facial expressions, vocal emphasis, and conversational rhythm.
* Use clean, professional podcast-style cuts and smooth zoom transitions; avoid excessive or gimmicky transitions.
* Respect source resolution limits when converting landscape to portrait: Because cropping 16:9 footage into 9:16 already narrows the horizontal field of view, carefully cap additional digital crop magnification (especially on 1080p/720p sources or distant speakers in 3 to 4+ person setups; keep effective zoom safely within crisp limits using `INTER_LANCZOS4` sub-pixel resampling) so close-ups and split panels stay sharp and natural without pixelation.

### Animation, Blur, and Camera Motion

* **Word-by-word kinetic reveal**: Sync text tightly to vocal cadence (remapped to the post-jump-cut, `1.05x–1.08x` timeline). Animate each word or short phrase with a smooth ease-out micro-slide (`10` to `20px` vertical or horizontal settle over `0.12s` to `0.20s`), opacity fade (`0%` to `100%`), and subtle scale pop (`0.94` to `1.00`). Clear each line cleanly once the next line enters—no blurred or faded ghost text left behind.
* **Gaussian blur cut transitions**: Bridge rapid cuts between speakers or emphatic clauses in the opening hook with a short Gaussian blur ramp (`0.12s` to `0.20s`, peaking at sigma `8` to `18px`) for a cinematic lens focus-pull feel.
* **Warm light-leak / film-burn flash**: Use sparingly (`0.25s` to `0.35s` warm amber/yellow analog flash) only on major thematic shifts inside the opening hook.
* **Smooth zoom in/out**: Apply subtle continuous push-ins (`1.00x` to `1.08x–1.12x`) during emotional build-ups and smooth ease-in-out punch-ins/outs (`0.25s` to `0.45s`) on emphasis beats using high-precision sub-pixel interpolation (`INTER_LANCZOS4`).
* **Clean natural ending (no ending blackscreen/title card)**: End the opening hook cleanly right on the final spoken beat/punchline—do NOT append a blackscreen or typewriter title card at the end unless explicitly requested by the user.

### Sound Design and Audio Mix

* **Dialogue + SFX only (no BGM by default)**: Do NOT add background music / instrumental beds in either the opening hook or the main podcast unless the user explicitly asks for music.
* **Vocal clarity and external clean audio handling**: Normalize dialogue to approximately `-16 LUFS` with `15ms` to `25ms` audio crossfades across all silence jump-cuts and clip cuts so edits have zero clicks or pops. When the user supplies a separate clean external audio file, use it as the primary audio source for BOTH the opening hook clips and the full podcast, skipping aggressive noise reduction (`afftdn`) so natural vocal clarity is preserved. Apply gentle noise reduction only on noisy camera-mic audio.
* **Transition whooshes**: Pair Gaussian blur cuts and fast kinetic text shifts with soft, low-mid whoosh/swish SFX (`-14 dB` to `-18 dB`).
* **Highlight accents**: Trigger subtle pop, tick, or soft low-thud SFX (`-16 dB` to `-20 dB`) on key amber highlight words or punch-in cuts.
* **Topic shift SFX**: Pair film-burn flashes with a soft shimmer/whoosh (`-15 dB`).

## Staged Editing and Approval Workflow

NEVER render the full-length video before the user explicitly approves both the opening hook and the virtual multi-cam preview. Always execute in these 3 gated stages:

### Stage 1: Analyze Footage and Build the Opening Hook (\~1 Minute, Portrait 9:16)

1. Inspect technical specs with `ffprobe` (resolution, frame rate, aspect ratio, audio channels, duration) and detect the exact number of speakers and their positions in the frame.
2. Transcribe the video with word-level timestamps, map every speaker turn (diarization / active-speaker timestamps), and define adaptive 9:16 portrait crop/split-screen coordinates tailored to the detected speaker count.
3. Select 3 to 6 of the most impactful, thought-provoking, relatable, or emotionally charged moments from the full video (totaling approximately 50 to 65 seconds after jump-cut silence removal and `1.05x–1.08x` speed-up, scaled proportionally for shorter source videos).
4. Sequence the clips to build curiosity and emotional momentum, ending cleanly on a strong question or punchline.
5. Apply jump-cut silence removal with smooth `15ms–25ms` audio crossfades and `1.05x–1.08x` speed-up, remapping all word timestamps and SFX cues accurately.
6. Run a pre-render text bounding-box audit to confirm every line in every clip fits comfortably inside the portrait 9:16 safe margins (`>= 80px` left/right, `>= 180px` top, `>= 280px` bottom at 1080x1920) with zero clipping or face overlap.
7. Apply the full kinetic typography system (word-by-word reveals, `#F1A30D` amber highlights, crisp drop shadow, clean line exit with NO defocused/ghost preceding text), all-frame subtle depth vignette + localized lower-third dark text scrim for clear text legibility, adaptive portrait virtual multi-cam framing, Gaussian blur cut transitions, smooth zoom in/out, optional film-burn flash on topic shifts, and dialogue (`-16 LUFS`) + synced SFX only (no lower-third badge, no BGM bed, no ending blackscreen title card).
8. Export and present ONLY this \~1-minute portrait opening video for user evaluation. Revise as needed until the user explicitly approves the opening.

### Stage 2: Short Adaptive Portrait Virtual Multi-Cam Preview (Before Full Render)

1. Only after Stage 1 is approved, select a dynamic segment (roughly 15 to 30 seconds) from the main podcast that showcases the detected speaker setup (multi-speaker interaction if 2+ speakers, or dynamic pacing shifts if solo).
2. Apply jump-cut silence removal with smooth audio crossfades, `1.05x–1.08x` speed-up, all-frame subtle depth vignette, and the adaptive portrait virtual multi-cam system (scaling cleanly to the speaker count across Group/Split, Medium, Close-Up, Tight Close-Up, and smooth dynamic zoom) switching cleanly with speaker dialogue, expressions, and rhythm.
3. Export and present ONLY this short portrait preview clip so the user can verify 9:16 framing, speaker positioning, split-screen layout (if applicable), speaker selection accuracy, crop sharpness, pacing, and camera cut timing.
4. Incorporate any framing, speaker-mapping, or timing corrections and re-render the short preview until the user gives explicit approval.

### Stage 3: Final Full Podcast Render (Gated)

1. Proceed ONLY after receiving explicit final approval on both the Stage 1 opening and the Stage 2 virtual multi-cam preview.
2. Edit the entire podcast body in Portrait 9:16 using the approved adaptive virtual multi-cam framing rules, jump-cut silence + crossfade + `1.05x–1.08x` pacing, all-frame subtle depth vignette, and clean normalized dialogue (`-16 LUFS`, or the user's uploaded clean external audio file without aggressive noise reduction).
3. **Mandatory Frame-Exact Sync Guard (for chunked/parallel renders)**: Before concatenating rendered multi-cam chunks, run an `ffprobe` audit verifying that EVERY single chunk has `actual_nb_frames == expected_nb_frames` (never rely only on file size or non-empty duration, which misses truncated chunks from interrupted renders). Re-render any mismatched chunk immediately so total concatenated frame count matches the source/audio to the frame with zero A/V drift.
4. Merge the approved \~1-minute opening hook seamlessly with the edited full podcast into a single consistent final Portrait 9:16 video (e.g., 1080x1920, H.264, `yuv420p`, matching source fps and timescale, AAC stereo 48kHz).
5. Extract and visually inspect at least 4 verification frames (opening hook highlights, multi-speaker framing, and main-body adaptive portrait multi-cam/split-screen frames) and verify start/mid/end audio-video duration match before presenting the final file.

## Gotchas

* Never jump straight to rendering the full video; always gate execution behind Stage 1 (opening approval) and Stage 2 (short multi-cam preview approval).
* Never add a persistent lower-third badge (`DI EPISODE KALI INI`), opening BGM bed, residual/blurred ghost preceding text ("bekas teks"), or ending blackscreen title card unless explicitly requested.
* Always apply the subtle depth vignette uniformly across ALL frames (never only on partial clips) paired with a localized dark text scrim and crisp drop shadow so typography stays sharp and clearly readable.
* Always pair silence jump-cuts with smooth `15ms–25ms` audio crossfades and remap word-level caption timestamps + SFX triggers to match the post-jump-cut `1.05x–1.08x` timeline so lip-sync and captions never drift.
* Never force a rigid 4-camera or fixed split-screen layout that ignores the actual number of speakers; always adapt framing and split layouts dynamically to fit 1, 2, 3, or 4+ speakers cleanly in 9:16.
* Never place kinetic typography directly over a speaker's face or allow text to clip past portrait 9:16 safe margins (`>= 80px` left/right, `>= 180px` top, `>= 280px` bottom at 1080x1920); always audit every line's pixel bounding box and line wrapping before rendering.
* Never assume a cached parallel-render chunk is complete just because the file exists or probes non-zero duration; always verify exact `nb_frames` on every chunk before concatenation to prevent mid-video A/V sync drift.
* Never over-crop landscape 1080p/720p distant speakers into blurry/pixelated territory when reframing to 9:16 portrait; respect safe digital zoom ceilings and keep close-ups and split-screen panels sharp.
* Avoid linear/un-eased zoom ramps or nearest-neighbor scaling; always ease zoom curves and use sub-pixel interpolation.
* Avoid sub-1.5s flicker cuts during normal dialogue in the main body; hold each virtual camera angle cleanly until a natural conversational beat or reaction moment occurs.