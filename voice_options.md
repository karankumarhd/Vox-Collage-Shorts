# Voice Options for Vox-Collage Shorts

## Option 1: ElevenLabs (Studio Documentary Narration)
- Save your API key as a local environment variable (never paste keys in chat):
  - **Windows:** `setx ELEVENLABS_API_KEY "your-key-here"`
  - **macOS / Linux:** `echo 'export ELEVENLABS_API_KEY="your-key-here"' >> ~/.zshrc`
- Restart your terminal. Clips cache in `vo/cues/` so re-runs never pay twice for existing lines.
- A 90-second documentary script uses ~1,300 to 1,500 characters.

## Option 2: Free Edge-TTS (Zero Cost)
- Install once: `pip install edge-tts`
- Recommended documentary voices:
  - Hindi / Hinglish crisp male explainer: `hi-IN-MadhurNeural`
  - Hindi / Hinglish clear female journalist: `hi-IN-SwaraNeural`
  - English analytical narrator: `en-IN-PrabhatNeural` or `en-US-AndrewNeural`

## Option 3: Record Your Own Voice
Drop recordings into `vo/` in any of these formats:
1. **One file per line:** `01_NARRATOR.mp3`, `02_ARCHIVE_QUOTE.mp3`, `03_NARRATOR.mp3` ...
2. **Two long takes:** `narrator.mp3` and `quotes.mp3`
3. **One single take:** `full_take.mp3` with all lines read in order

`scripts/voice_tools.py` transcribes locally via `faster-whisper`, aligns to `vo/script.json`, trims dead pauses, normalizes loudness (-14 LUFS), and outputs `vo/vo_timing.json`.
