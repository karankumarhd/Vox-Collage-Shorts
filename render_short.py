#!/usr/bin/env python3
"""End-to-end 1080x1920 MP4 and contact-sheet renderer for Vox-Collage Shorts."""

import argparse
import json
import os
import subprocess
from PIL import Image
from collage_engine import render_frame

FPS = 30


def active_caption(words: list[dict], t: float) -> str:
    chunk = [w["word"] for w in words if w["start"] - 0.12 <= t <= w["end"] + 0.30]
    return " ".join(chunk[:4])


def build_contact_sheet(frames: list[Image.Image], out_path: str, cols: int = 5) -> None:
    if not frames:
        return
    tw, th = 270, 480
    rows = (len(frames) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * 12, rows * th + (rows + 1) * 12), (23, 23, 23))
    for idx, img in enumerate(frames):
        r, c = divmod(idx, cols)
        thumb = img.resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (12 + c * (tw + 12), 12 + r * (th + 12)))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    sheet.save(out_path)
    print(f"Saved contact sheet: {out_path}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render Vox-Collage Documentary Short MP4.")
    parser.add_argument("--timing", default="vo/vo_timing.json")
    parser.add_argument("--audio", default="vo/vo.wav")
    parser.add_argument("--headline", default="ARCHIVE FILE 1882")
    parser.add_argument("--seconds", type=float, default=10.0)
    parser.add_argument("--contact-only", action="store_true")
    args = parser.parse_args()

    words = []
    if os.path.isfile(args.timing):
        with open(args.timing, "r", encoding="utf-8") as f:
            words = json.load(f).get("words", [])

    total_frames = int(args.seconds * FPS)
    os.makedirs("out/story/frames", exist_ok=True)

    sample_indices = set(int(i * total_frames / 15) for i in range(15))
    contact_frames = []

    for fidx in range(total_frames):
        t = fidx / FPS
        progress = t / max(args.seconds, 1.0)
        pan_x = progress * 80.0 - 40.0
        cap = active_caption(words, t)
        img = render_frame(t=t, caption=cap, headline=args.headline, pan_x=pan_x, progress=progress)
        if fidx in sample_indices:
            contact_frames.append(img.copy())
        if not args.contact_only:
            img.save(f"out/story/frames/frame_{fidx:05d}.png")

    build_contact_sheet(contact_frames, "out/story/contact_sheet.png")
    if args.contact_only:
        return 0

    master_mp4 = "out/story_final.mp4"
    upload_mp4 = "out/story_final_upload.mp4"
    cmd = ["ffmpeg", "-y", "-framerate", str(FPS), "-i", "out/story/frames/frame_%05d.png"]
    if os.path.isfile(args.audio):
        cmd += ["-i", args.audio, "-shortest"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-c:a", "aac", "-b:a", "192k", master_mp4]
    subprocess.run(cmd, check=True)

    subprocess.run(
        ["ffmpeg", "-y", "-i", master_mp4, "-c:v", "libx264", "-crf", "23", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "128k", upload_mp4],
        check=True,
    )
    print(f"Rendered {master_mp4} and {upload_mp4}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
