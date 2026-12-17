---
name: vox-collage-shorts
description: Turn a one-line historical, geopolitical, mystery, or true-event idea into a finished 9:16 animated documentary short (1080x1920, 30 fps, MP4) in a Vox Archival Paper-Collage Documentary style drawn and composited entirely in Python code (no AI video generators). Walks the user step by step from idea -> 5 documentary pitches -> fact-checked script -> voiceover (ElevenLabs, free Edge-TTS, or user recordings) -> archival collage design sheet -> 15-frame contact sheet -> final 2.5D parallax MP4 with torn-paper cutouts, halftone photos, red highlighter arrows, captions, and SFX. Use whenever the user asks for a Vox collage short, paper-collage documentary, archival history short, map-and-newspaper documentary video, or gives a history/mystery idea to turn into a Vox-style short.
---
# Vox-Collage Shorts

Build a complete 9:16 vertical animated documentary short (1080x1920, 30 fps, MP4) in a Vox Archival Paper-Collage style composited entirely in Python code. Every frame layers warm aged newsprint and vintage map backdrops, halftone archival photo cutouts with torn white paper edges and masking tape, animated crimson-red highlighter arrows, pushpins, 2.5D parallax camera drift, synced documentary SFX, and editorial word-timed captions.

## When to Use

- The user asks to create a Vox-style documentary short, archival paper-collage reel, or newspaper-and-map explainer video.
- The user shares a history, geopolitics, scam, true-event, cold-case, or mystery topic and wants a guided step-by-step production workflow.
- The user uploads the Vox-Collage Shorts PDF guide and asks Gemini to walk them through making a video.

## Interactive 7-Step Production Workflow

Always guide the user one checkpoint at a time. Never skip ahead without user approval at Steps 2, 3, 4, and 5.

### Step 1: Setup Check and 5 Pitches

Run `python3 scripts/setup_check.py` first to verify Python 3.10+, `numpy`, `pillow`, `scipy`, `faster-whisper`, and `ffmpeg`. Tell the user if anything is missing.

Then take the user's one-line history, geopolitics, mystery, or true-event topic and pitch **5 distinct documentary angles**. For each pitch, give:

- A punchy documentary headline
- A 1-sentence curiosity hook
- The hidden fact, turning point, or ironic twist

Ask the user to reply with a number (1-5) or ask for 5 deeper, more investigative, or India-focused angles.

### Step 2: Fact-Check and Script Approval

Once the user picks a pitch, read `references/script_structure.md`. Fact-check all dates, names, locations, and figures, then write a 60 to 95 second script (Hinglish, Hindi, or English based on user preference) following the 5-beat documentary arc:

- Cold-open investigative hook (0-4s)
- The archive setup: year, place, and stakes (4-20s)
- Evidence chain: map route, newspaper headline, or witness quote (20-55s)
- Rapid-fire paper-cutout escalation montage (55-75s)
- Punchline reveal and "And today..." lingering closer (75-95s)

Show 3 title options plus a brief verification note listing confirmed historical facts versus disputed details. Wait for user approval before moving to voice. Save the approved script to `vo/script.json`.

### Step 3: Voiceover Setup

Read `references/voice_options.md` and ask the user to choose one of three voice paths:

1. **ElevenLabs AI voices** (using their local `ELEVENLABS_API_KEY` environment variable - never ask them to paste API keys in chat).
2. **Free Edge-TTS / Local TTS** (zero API cost, supports Hindi, Hinglish, and English documentary narrator voices).
3. **Self-recorded upload** (one file per line, two long takes, or one single take placed in `vo/`).

Process the audio with `python3 scripts/voice_tools.py` to trim dead silence, normalize loudness (-14 LUFS), pace narration (~2.7 words/sec), and write `vo/vo.wav` and `vo/vo_timing.json`.

### Step 4: Archival Asset Board and Locked Palette

Read `references/style_rules.md`. Assemble the story's visual board (torn-paper halftone photo cards, aged map backdrop, masking tape, red pushpins, highlighter arrows, newspaper clippings) and lock the 8-color editorial palette (Archival Ink `#171717`, Charcoal Slate `#334155`, Editorial Crimson `#B91C1C`, Highlighter Yellow `#EAB308`, Aged Parchment `#F5EFE0`, Warm Newsprint `#EBE3D2`, Map Sage `#6B8E78`, Sepia Brown `#78563A`).

Render a preview asset board and ask the user if they want any map region, headline card, or color accent adjusted before building shots.

### Step 5: Shot Plan and Contact Sheet

Break the timed script into 35 to 55 documentary framings synced to `vo/vo_timing.json`, assigning 2.5D parallax layers (newsprint/map desk base, torn-edge halftone cutouts, animated red route arrows & highlight bars, subtle film grain).

Generate `out/story/contact_sheet.png` (a 5x3 grid of keyframes) and show it to the user for approval. Offer a fast 10-second test render first if they want to verify motion and pacing.

### Step 6: Full Parallax Render

Run `python3 scripts/render_short.py` to render the continuous 2.5D paper-collage animation (1080x1920, 30 fps) with animated highlighter sweeps, stop-motion paper-jitter texture (12 fps cutout feel on 30 fps smooth camera), word-timed editorial captions, and documentary SFX (paper tear, camera shutter, typewriter tick, pen highlight, subtle riser).

Output both:

- `out/story_final.mp4` (master high-bitrate copy)
- `out/story_final_upload.mp4` (compact social-upload copy)

### Step 7: Review and Delivery

Inspect the rendered output, flag any pacing or readability tweak, and deliver the final MP4 along with 3 YouTube Shorts / Reels title options, SEO description, and hashtags.

## Gotchas

- Never invent historical statistics, fake quotes, or unverified dates; mark disputed theories clearly in the script.
- Keep headline overlays short (3-6 words max) so they stay crisp and legible on mobile screens.
- Use public-domain or user-supplied archival photos, or pure procedural map/document graphics drawn by `scripts/collage_engine.py`.
- If memory is tight on smaller machines, pass `--seconds 10` for a quick preview before full render.
