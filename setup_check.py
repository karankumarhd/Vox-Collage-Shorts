#!/usr/bin/env python3
"""Environment and dependency checker for Vox-Collage Shorts."""

import importlib
import os
import shutil
import subprocess
import sys

REQUIRED_PACKAGES = ["numpy", "PIL", "scipy", "requests"]
OPTIONAL_PACKAGES = ["faster_whisper", "edge_tts"]


def check_ffmpeg() -> tuple[bool, bool]:
    ffmpeg_path = shutil.which("ffmpeg")
    if not ffmpeg_path:
        return False, False
    try:
        out = subprocess.check_output(
            [ffmpeg_path, "-filters"], stderr=subprocess.STDOUT, text=True
        )
        return True, ("rubberband" in out)
    except Exception:
        return True, False


def main() -> int:
    print("=== Vox-Collage Shorts Setup Check ===")
    missing = []

    py_ok = sys.version_info >= (3, 10)
    print(f"Python {sys.version.split()[0]}: {'OK' if py_ok else 'MISSING (need 3.10+)'}")
    if not py_ok:
        missing.append("Python 3.10+")

    for pkg in REQUIRED_PACKAGES:
        try:
            importlib.import_module(pkg)
            print(f"Package {pkg}: OK")
        except ImportError:
            pip_name = "pillow" if pkg == "PIL" else pkg
            print(f"Package {pkg}: MISSING (pip install {pip_name})")
            missing.append(pip_name)

    for pkg in OPTIONAL_PACKAGES:
        try:
            importlib.import_module(pkg)
            print(f"Optional {pkg}: OK")
        except ImportError:
            pip_name = pkg.replace("_", "-")
            print(f"Optional {pkg}: not installed (pip install {pip_name})")

    has_ffmpeg, has_rubberband = check_ffmpeg()
    if has_ffmpeg:
        rb = "with rubberband" if has_rubberband else "standard build"
        print(f"ffmpeg: OK ({rb})")
    else:
        print("ffmpeg: MISSING (install ffmpeg with libx264)")
        missing.append("ffmpeg")

    el_key = bool(os.environ.get("ELEVENLABS_API_KEY"))
    print(f"ELEVENLABS_API_KEY: {'SET' if el_key else 'not set (Edge-TTS or self-recording available)'}")

    if missing:
        print("\nMISSING:", ", ".join(missing))
        return 1
    print("\nAll core dependencies are ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
