#!/usr/bin/env python3
"""Voice generation, loudness normalization, and word-level timing for Vox-Collage Shorts."""

import argparse
import json
import os
import subprocess


def synthesize_edge_tts(text: str, voice: str, out_mp3: str) -> None:
    cmd = ["edge-tts", "--voice", voice, "--text", text, "--write-media", out_mp3]
    subprocess.run(cmd, check=True)


def concat_and_normalize(cue_files: list[str], out_wav: str) -> None:
    list_path = os.path.join(os.path.dirname(out_wav), "concat_list.txt")
    with open(list_path, "w", encoding="utf-8") as f:
        for cue in cue_files:
            f.write(f"file '{os.path.abspath(cue)}'\n")
    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path,
        "-af", "silenceremove=stop_periods=-1:stop_duration=0.30:stop_threshold=-42dB,loudnorm=I=-14:TP=-1.5:LRA=11",
        "-ar", "44100", "-ac", "1", out_wav,
    ]
    subprocess.run(cmd, check=True)


def build_word_timings(audio_path: str, script_data: dict, out_json: str) -> None:
    """Uses faster-whisper if installed, else estimates proportional documentary timings."""
    words = []
    try:
        from faster_whisper import WhisperModel  # type: ignore

        model = WhisperModel("small", device="cpu", compute_type="int8")
        segments, _ = model.transcribe(audio_path, word_timestamps=True)
        for seg in segments:
            for w in seg.words or []:
                words.append({"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)})
    except Exception:
        t = 0.0
        for line in script_data.get("lines", []):
            for token in line["text"].split():
                dur = max(0.20, min(0.60, len(token) * 0.052))
                words.append({"word": token, "start": round(t, 3), "end": round(t + dur, 3)})
                t += dur + 0.03
            t += 0.22

    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({"words": words}, f, indent=2, ensure_ascii=False)
    print(f"Wrote {len(words)} timed words to {out_json}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build documentary voice track and word timings.")
    parser.add_argument("--script", default="vo/script.json")
    parser.add_argument("--mode", choices=["edge-tts", "upload"], default="edge-tts")
    parser.add_argument("--voice", default="hi-IN-MadhurNeural")
    args = parser.parse_args()

    with open(args.script, "r", encoding="utf-8") as f:
        script_data = json.load(f)

    os.makedirs("vo/cues", exist_ok=True)
    if args.mode == "edge-tts":
        cues = []
        for line in script_data["lines"]:
            cue_path = f"vo/cues/{line['id']:02d}_{line['speaker']}.mp3"
            if not os.path.isfile(cue_path):
                synthesize_edge_tts(line["text"], args.voice, cue_path)
            cues.append(cue_path)
        concat_and_normalize(cues, "vo/vo.wav")
    else:
        if not os.path.isfile("vo/vo.wav"):
            print("Place recorded audio in vo/vo.wav (or cue files in vo/cues/).")
            return 1

    build_word_timings("vo/vo.wav", script_data, "vo/vo_timing.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
