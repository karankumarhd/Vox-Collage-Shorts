# Vox-Collage Shorts

A Gemini & Claude Code skill that turns a one-line historical, geopolitical, or mystery idea into a finished 9:16 animated documentary short (`1080x1920`, `30 fps`, MP4) in a **Vox Archival Paper-Collage Documentary** style — composited entirely in Python code (no AI video generators).

## Features
- **Interactive 7-Step Workflow:** Idea -> 5 Documentary Angles -> Fact-Checked Script -> Voiceover -> Archival Asset Board -> 15-Frame Contact Sheet -> Final MP4 Render.
- **100% Procedural Python Engine:** Aged parchment maps, torn-edge halftone cutouts, translucent masking tape, red pushpins, 12-fps stop-motion paper jitter on a 30-fps smooth parallax camera, animated crimson route arrows, yellow highlighter bars, and editorial captions.
- **Flexible Voiceover:** Supports ElevenLabs, free `edge-tts` (Hindi/Hinglish/English), or self-recorded audio with local `faster-whisper` word alignment.

## Quick Start
```bash
pip install numpy pillow scipy faster-whisper requests edge-tts
python3 plugins/vox-collage-shorts/skills/vox-collage-shorts/scripts/setup_check.py
```

## Full Guide
Open [`docs/Vox-Collage-Shorts-Guide.pdf`](docs/Vox-Collage-Shorts-Guide.pdf) for the complete 6-page visual handbook.

## Repository Structure
```text
plugins/vox-collage-shorts/skills/vox-collage-shorts/
  SKILL.md
  references/
    style_rules.md
    script_structure.md
    voice_options.md
  scripts/
    setup_check.py
    collage_engine.py
    voice_tools.py
    render_short.py
  examples/
    script.json
docs/
  Vox-Collage-Shorts-Guide.pdf
README.md
LICENSE
```

## License
MIT License — see `LICENSE`.
