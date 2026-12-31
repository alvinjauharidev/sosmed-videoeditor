Edit podcast, interview, and talking-head videos using a cinematic reference style with high-impact opening highlight hooks (clean frame, no lower-third badge), kinetic word-by-word typography (#FDFDFC white and #F1A30D amber/gold highlights) with safe-margin clamping, clean focus-pull Gaussian blur (~2.2px with crisp drop shadow), smooth zoom in/out, dialogue + synced SFX only (no BGM by default), all-frame subtle vignette, realistic 4-camera virtual multi-cam simulation (Wide, Medium, Close-up, Tight Close-up), exact per-chunk frame sync verification, and a strict 3-stage approval workflow (1-minute opening first, short multi-cam preview second, full render only after final approval). Use when the user uploads a podcast or interview video to edit with this reference styling, asks for a cinematic opening hook, or requests virtual multi-cam active-speaker framing.
Instructions
Podcast Cinematic Editing

Transform raw single-camera or multi-camera podcast, interview, and talking-head footage (2 to 4+ speakers) into a polished, studio-grade multi-camera experience modeled on the user's cinematic reference style. Execute editing in strict approval stages (opening hook first, short multi-cam preview second, full render only after final approval) so the user never waits for a long full render before approving the style and framing.
When to Use

    The user uploads raw podcast, interview, or talking-head footage (including multi-speaker single-camera footage) and asks to edit it using their saved reference style or guideline.
    The user requests a high-impact opening highlight hook pulled from the strongest moments of a longer video.
    The user asks for 4-camera virtual multi-cam simulation, dynamic speaker-focused cutting, kinetic word-by-word captions with amber highlights, Gaussian blur transitions, and synced sound design.

Visual and Audio Style Standard

Maintain strict consistency across every frame of the video.
Color Palette, Contrast, and Typography

    Primary text color: Crisp white (#FDFDFC / #FFFFFF) for neutral words and setup clauses.
    Highlight text color: Warm amber/gold (#F1A30D, acceptable range #F0A500 to #F5A623) for emotional keywords, punchlines, and core takeaways.
    Clean frameless layout: Do NOT add a persistent lower-third badge (such as DI EPISODE KALI INI or ON THIS EPISODE) unless the user explicitly asks for one.
    All-frame visual consistency (studio and outdoor/bright footage): Preserve the original lighting, skin tones, and background naturally. Apply a subtle, uniform cinematic vignette across ALL frames of the video (never only on partial clips) and add a crisp soft drop shadow (plus a subtle localized dark gradient scrim behind text on bright or outdoor backgrounds) so white and amber typography stays sharp and legible without altering natural scene lighting.
    Font family: Clean modern geometric or grotesque sans-serif (such as Inter, Helvetica Neue, Plus Jakarta Sans, or Montserrat) using weight and style contrast rather than multiple clashing fonts.
    Typographic hierarchy: Pair Regular/Medium white text with Bold/ExtraBold amber keywords (1.2x to 1.5x larger, often ALL CAPS). Use bold italic amber or condensed uppercase selectively for dramatic inflection, and amber quotation marks for quoted thoughts.
    Placement and anti-clipping safe margins: Float text in the clean negative space beside the active speaker (right side when speaker is framed left, left side when speaker is framed right, upper-center on wide shots), never covering any speaker's face. Enforce a strict horizontal safe margin (>= 80px from both left and right frame edges at 1080p) with automatic clamping and a pre-render bounding-box audit across every line of every clip so no word ever clips off-screen.

Virtual Multi-Camera System (Single-Camera to 4-Cam Podcast)

Simulate a professional multi-camera podcast studio using ONLY the original single-camera footage via intelligent digital cropping, reframing, and smooth sub-pixel zoom transitions. Never generate new scenes, fake speakers, or artificial perspectives that distort the original footage. Always preserve original facial identity, natural proportions, lighting, background, audio, and lip-sync.

Define 4 virtual camera shots for each active speaker and group layout:

    Camera 1 (Wide Shot): Preserves the full original framing. Use for establishing context, group reactions, laughter, overlapping dialogue, and topic resets.
    Camera 2 (Medium Shot): Reframes onto the active speaker's upper body and hand gestures for natural conversational pacing.
    Camera 3 (Close-Up Shot): Reframes onto the active speaker's face and shoulders during engaged explanations, stories, or reactions.
    Camera 4 (Tight Close-Up Shot): Tighter facial crop reserved for important statements, punchlines, emotional moments, or strong emphasis.

Switching and sharpness rules:

    Automatically switch between Cameras 1 to 4 based on active speaker dialogue, facial expressions, vocal emphasis, and conversational rhythm.
    Use clean, professional podcast-style cuts and smooth zoom transitions; avoid excessive or gimmicky transitions.
    Respect source resolution limits: On 1080p footage (especially for speakers seated further back in a 3 to 4+ person layout), cap digital crop magnification safely (typically up to ~2.2x to 2.5x with INTER_LANCZOS4 sub-pixel resampling and subtle sharpening if needed) so close-ups stay crisp and natural without pixelation.

Animation, Blur, and Camera Motion

    Word-by-word kinetic reveal: Sync text tightly to vocal cadence. Animate each word or short phrase with a smooth ease-out micro-slide (10 to 20px vertical or horizontal settle over 0.12s to 0.22s), opacity fade (0% to 100%), and subtle scale pop (0.94 to 1.00).
    Clean layered depth blur (focus pull on text): Trigger the focus-pull on preceding lines right as the new punchline enters (never earlier). Use a light, clean Gaussian blur (sigma ~2.2px, range 2.0–2.5px) and keep opacity around 78%–80%, composited over a slightly stronger crisp drop shadow so defocused white lines stay clean, readable, and never muddy on outdoor backgrounds.
    Gaussian blur cut transitions: Bridge rapid cuts between speakers or emphatic clauses in the opening hook with a short Gaussian blur ramp (0.12s to 0.20s, peaking at sigma 8 to 18px) for a cinematic lens focus-pull feel.
    Warm light-leak / film-burn flash: Use sparingly (0.25s to 0.35s warm amber/yellow analog flash) only on major thematic shifts inside the opening hook.
    Smooth zoom in/out: Apply subtle continuous push-ins (1.00x to 1.08x-1.12x) during emotional build-ups and smooth ease-in-out punch-ins/outs (0.25s to 0.45s) on emphasis beats using high-precision sub-pixel interpolation (INTER_LANCZOS4).

Sound Design and Audio Mix

    Dialogue + SFX only (no BGM by default): Do NOT add background music / instrumental beds in either the opening hook or the main podcast unless the user explicitly asks for music.
    Vocal clarity and external clean audio handling: Normalize dialogue to approximately -16 LUFS with 15ms to 25ms audio crossfades across all cuts so edits have zero clicks or pops. When the user supplies a separate clean external audio file, use it as the primary audio source for BOTH the opening hook clips and the full podcast, skipping aggressive noise reduction (afftdn) so natural vocal clarity is preserved. Apply gentle noise reduction only on noisy camera-mic audio.
    Transition whooshes: Pair Gaussian blur cuts and fast kinetic text shifts with soft, low-mid whoosh/swish SFX (-14 dB to -18 dB).
    Highlight accents: Trigger subtle pop, tick, or soft low-thud SFX (-16 dB to -20 dB) on key amber highlight words or punch-in cuts.
    Topic shift and title card SFX: Pair film-burn flashes with a soft shimmer/whoosh; pair the opening end title card with crisp typewriter/keyboard clicks and a final resonant chime/piano sting.

Staged Editing and Approval Workflow

NEVER render the full-length video before the user explicitly approves both the opening hook and the virtual multi-cam preview. Always execute in these 3 gated stages:
Stage 1: Analyze Footage and Build the Opening Hook (~1 Minute)

    Inspect technical specs with ffprobe (resolution, frame rate, aspect ratio, audio channels, duration).
    Transcribe the video with word-level timestamps and map every speaker turn (diarization / active-speaker timestamps) and speaker crop coordinates across Cameras 1 to 4.
    Select 3 to 6 of the most impactful, thought-provoking, relatable, or emotionally charged moments from the full video (totaling approximately 55 to 65 seconds, scaled proportionally for shorter source videos).
    Sequence the clips to build curiosity and emotional momentum, ending on a strong question or punchline.
    Run a pre-render text bounding-box audit to confirm every line in every clip fits comfortably inside the horizontal safe margins (>= 80px from left/right edges) with zero clipping or face overlap.
    Apply the full kinetic typography system (word-by-word reveals, #F1A30D amber highlights, crisp drop shadow/scrim, clean ~2.2px focus-pull blur on preceding lines), all-frame subtle vignette, virtual multi-cam framing, Gaussian blur cut transitions, smooth zoom in/out, optional film-burn flash on topic shifts, and dialogue + synced SFX only (no lower-third badge, no BGM bed).
    Close the opening hook with a clean cut to a black title card (#000000) featuring bold uppercase white episode title text typed out letter-by-letter with a vertical cursor (|), mechanical typing SFX, and a closing chime sting.
    Export and present ONLY this ~1-minute opening video for user evaluation. Revise as needed until the user explicitly approves the opening.

Stage 2: Short Virtual Multi-Cam Preview (Before Full Render)

    Only after Stage 1 is approved, select a dynamic multi-speaker segment (roughly 15 to 30 seconds) from the main podcast where multiple speakers interact.
    Apply the all-frame subtle vignette and the 4-camera virtual multi-cam system (Camera 1 Wide, Camera 2 Medium, Camera 3 Close-Up, Camera 4 Tight Close-Up, and smooth dynamic zoom) switching cleanly with speaker dialogue, expressions, and rhythm.
    Export and present ONLY this short preview clip so the user can verify framing, speaker selection accuracy, crop sharpness, and camera cut timing.
    Incorporate any framing, speaker-mapping, or timing corrections and re-render the short preview until the user gives explicit approval.

Stage 3: Final Full Podcast Render (Gated)

    Proceed ONLY after receiving explicit final approval on both the Stage 1 opening and the Stage 2 virtual multi-cam preview.
    Edit the entire podcast body using the approved virtual multi-cam framing rules, all-frame subtle vignette, and clean normalized dialogue (-16 LUFS, or the user's uploaded clean external audio file without aggressive noise reduction).
    Mandatory Frame-Exact Sync Guard (for chunked/parallel renders): Before concatenating rendered multi-cam chunks, run an ffprobe audit verifying that EVERY single chunk has actual_nb_frames == expected_nb_frames (never rely only on file size or non-empty duration, which misses truncated chunks from interrupted renders). Re-render any mismatched chunk immediately so total concatenated frame count matches the source/audio to the frame with zero A/V drift.
    Merge the approved ~1-minute opening hook seamlessly with the edited full podcast into a single consistent final video (H.264, yuv420p, matching source resolution/fps and timescale, AAC stereo 48kHz).
    Extract and visually inspect at least 4 verification frames (opening hook highlight, focus-pull depth frame, title card, and main-body virtual multi-cam close-up) and verify start/mid/end audio-video duration match before presenting the final file.

Gotchas

    Never jump straight to rendering the full video; always gate execution behind Stage 1 (opening approval) and Stage 2 (short multi-cam preview approval).
    Never add a persistent lower-third badge (DI EPISODE KALI INI) or opening BGM bed unless explicitly requested.
    Never place kinetic typography directly over a speaker's face or allow text to clip past the 80px horizontal safe margin; always audit every line's pixel bounding box before rendering.
    Never use heavy Gaussian blur (sigma >= 5px) on preceding white text over busy outdoor backgrounds; keep focus-pull blur around ~2.2px with a crisp drop shadow so it stays clean and legible.
    Never assume a cached parallel-render chunk is complete just because the file exists or probes non-zero duration; always verify exact nb_frames on every chunk before concatenation to prevent mid-video A/V sync drift.
    Never apply vignette or contrast adjustments inconsistently on only a subset of clips; keep the subtle vignette uniform across all frames so cuts look seamless.
    Never over-crop 1080p distant speakers into blurry/pixelated territory; respect safe digital zoom ceilings and keep close-ups sharp.
    Avoid linear/un-eased zoom ramps or nearest-neighbor scaling; always ease zoom curves and use sub-pixel interpolation.
    Avoid sub-1.5s flicker cuts during normal dialogue in the main body; hold each virtual camera angle cleanly until a natural conversational beat or reaction moment occurs.
