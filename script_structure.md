# Script Structure for Vox-Collage Shorts

## Target Runtime and Pacing
- **Ideal Length:** 60 to 95 seconds (160 to 255 words at ~2.7 words/second).
- **Languages:** Hinglish (default for Indian Shorts/Reels), Hindi, or English.
- **Voice Tone:** Crisp, curious, investigative journalist tone (clear articulation, slight punch on numbers and years).

## The 5-Beat Documentary Arc
1. **Beat 1 - The Investigative Hook (0-4s):** Open with a concrete anomaly, year, or surprising map fact. Example: *"1947 mein ek 200-kilometer railway line nakshon se achanak gayab kar di gayi..."*
2. **Beat 2 - The Archive Setup (4-20s):** Anchor the viewer with a year stamp, location pin on the map, and why it mattered.
3. **Beat 3 - The Evidence Chain (20-55s):** Walk through 2-3 verifiable clues (newspaper clipping, border map shift, declassified memo) with quick visual callouts.
4. **Beat 4 - The Rapid Collage Montage (55-75s):** Fast 3-cut sequence (typewriter tick + paper tear SFX) showing the escalation or cover-up.
5. **Beat 5 - The Payoff & Lingering Closer (75-95s):** Reveal what really happened and close with a sharp "Aur aaj bhi..." line that ties back to the opening visual.

## JSON Schema (`vo/script.json`)
```json
{
  "title": "The Vanished 1947 Route",
  "language": "hinglish",
  "palette_mood": "newsprint_crimson",
  "lines": [
    {
      "id": 1,
      "speaker": "NARRATOR",
      "text": "1947 ke ek purane nakshon mein ek aisi line thi jo aaj kisi map par nahi dikhti.",
      "headline": "FILE NO. 47-B",
      "scene": "map_overview",
      "sfx": "paper_slide"
    }
  ]
}
```
