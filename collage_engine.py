#!/usr/bin/env python3
"""Procedural Vox / Archival Paper-Collage Documentary Engine.

Generates 1080x1920 vertical documentary frames purely in Python (NumPy + Pillow):
- Layer 0: Aged parchment topographic map & newsprint grid with paper grain
- Layer 1: Torn-edge archival clippings & halftone photo cards with drop shadows
- Layer 2: Translucent masking tape, red pushpins, and 12-fps paper-jitter feel
- Layer 3: Animated crimson route arrows, yellow highlighter bars, and editorial captions
"""

import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1080
HEIGHT = 1920

PALETTE = {
    "ink": (23, 23, 23),
    "slate": (51, 65, 85),
    "crimson": (185, 28, 28),
    "highlighter": (234, 179, 8),
    "parchment": (245, 239, 224),
    "newsprint": (235, 227, 210),
    "sage": (107, 142, 120),
    "sepia": (120, 86, 58),
    "tape": (222, 206, 173, 185),
}


def load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        os.environ.get("VOX_FONT_PATH", ""),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def render_parchment_map(t: float, pan_x: float = 0.0) -> Image.Image:
    """Renders Layer 0 aged parchment map desk with contour grid and paper fiber."""
    rng = np.random.default_rng(int(t * 12) % 24)
    base = np.full((HEIGHT, WIDTH, 3), PALETTE["parchment"], dtype=np.float32)

    # Subtle radial sepia vignette
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    dx = (xx / WIDTH - 0.5) * 1.3
    dy = (yy / HEIGHT - 0.5) * 1.1
    vig = np.clip(np.sqrt(dx * dx + dy * dy), 0.0, 1.0)[..., None]
    base = base * (1.0 - 0.16 * vig)

    # Paper fiber noise
    noise = rng.normal(0.0, 4.5, (HEIGHT // 4, WIDTH // 4)).astype(np.float32)
    noise_img = Image.fromarray(np.clip(noise + 128, 0, 255).astype(np.uint8)).resize(
        (WIDTH, HEIGHT), Image.Resampling.BILINEAR
    )
    n_arr = (np.asarray(noise_img, dtype=np.float32) - 128.0)[..., None]
    img = Image.fromarray(np.clip(base + n_arr * 0.55, 0, 255).astype(np.uint8), mode="RGB")

    draw = ImageDraw.Draw(img, "RGBA")
    grid_shift = int(pan_x * 0.25) % 120
    for x in range(-120 + grid_shift, WIDTH + 120, 120):
        draw.line([(x, 0), (x, HEIGHT)], fill=(120, 86, 58, 38), width=2)
    for y in range(0, HEIGHT, 120):
        draw.line([(0, y), (WIDTH, y)], fill=(120, 86, 58, 38), width=2)

    # Subtle topographic contour arcs
    for r in (260, 420, 580, 740):
        cx = int(WIDTH * 0.68 - pan_x * 0.25)
        cy = int(HEIGHT * 0.44)
        draw.ellipse([cx - r, cy - int(r * 0.7), cx + r, cy + int(r * 0.7)], outline=(107, 142, 120, 70), width=3)

    return img


def draw_torn_card(
    base: Image.Image,
    box: tuple[int, int, int, int],
    headline: str,
    t: float,
    pan_x: float = 0.0,
) -> None:
    """Draws a slightly rotated torn-paper archival clipping with masking tape & pushpin."""
    x0, y0, x1, y1 = box
    x0 -= int(pan_x * 0.75)
    x1 -= int(pan_x * 0.75)
    jitter = math.sin(int(t * 12) * 1.7) * 2.5

    draw = ImageDraw.Draw(base, "RGBA")
    # Drop shadow
    draw.rectangle([x0 + 10, y0 + 12 + jitter, x1 + 10, y1 + 12 + jitter], fill=(23, 23, 23, 55))

    # Jagged torn paper polygon
    pts = []
    steps = 18
    for i in range(steps + 1):
        px = x0 + (x1 - x0) * (i / steps)
        py = y0 + jitter + ((i % 2) * 5 - 2)
        pts.append((px, py))
    for i in range(steps + 1):
        px = x1 + ((i % 2) * 5 - 2)
        py = y0 + jitter + (y1 - y0) * (i / steps)
        pts.append((px, py))
    for i in range(steps, -1, -1):
        px = x0 + (x1 - x0) * (i / steps)
        py = y1 + jitter + ((i % 2) * 5 - 2)
        pts.append((px, py))
    for i in range(steps, -1, -1):
        px = x0 + ((i % 2) * 5 - 2)
        py = y0 + jitter + (y1 - y0) * (i / steps)
        pts.append((px, py))

    draw.polygon(pts, fill=PALETTE["newsprint"], outline=(120, 86, 58, 120))

    # Inner halftone frame
    pad = 28
    draw.rectangle([x0 + pad, y0 + pad + jitter, x1 - pad, y1 - pad - 80 + jitter], fill=(58, 56, 52))
    # Halftone scanlines
    for sy in range(int(y0 + pad + jitter), int(y1 - pad - 80 + jitter), 10):
        draw.line([(x0 + pad, sy), (x1 - pad, sy)], fill=(235, 227, 210, 35), width=2)

    # Yellow highlighter bar behind headline
    hl_y = int(y1 - 86 + jitter)
    draw.rectangle([x0 + pad, hl_y, x1 - pad - 40, hl_y + 46], fill=(234, 179, 8, 220))
    font = load_font(34)
    draw.text((x0 + pad + 12, hl_y + 5), headline, font=font, fill=PALETTE["ink"])

    # Masking tape strips on corners
    draw.polygon(
        [(x0 - 20, y0 + 25 + jitter), (x0 + 95, y0 - 22 + jitter), (x0 + 115, y0 + 18 + jitter), (x0, y0 + 62 + jitter)],
        fill=PALETTE["tape"],
    )
    # Red pushpin at top center
    px_pin = (x0 + x1) // 2
    py_pin = int(y0 + 12 + jitter)
    draw.ellipse([px_pin - 16, py_pin - 16, px_pin + 16, py_pin + 16], fill=PALETTE["crimson"], outline=PALETTE["ink"], width=2)
    draw.ellipse([px_pin - 6, py_pin - 8, px_pin + 2, py_pin], fill=(255, 220, 220))


def draw_animated_route(base: Image.Image, progress: float) -> None:
    """Draws a progressive crimson dashed route arrow across the collage."""
    draw = ImageDraw.Draw(base, "RGBA")
    waypoints = [(160, 1280), (420, 1140), (680, 1030), (880, 820)]
    total_segs = len(waypoints) - 1
    scaled = max(0.0, min(1.0, progress)) * total_segs

    for idx in range(total_segs):
        seg_p = max(0.0, min(1.0, scaled - idx))
        if seg_p <= 0:
            continue
        x0, y0 = waypoints[idx]
        x1, y1 = waypoints[idx + 1]
        ex = x0 + (x1 - x0) * seg_p
        ey = y0 + (y1 - y0) * seg_p
        draw.line([(x0, y0), (ex, ey)], fill=PALETTE["crimson"], width=10)
        draw.ellipse([x0 - 10, y0 - 10, x0 + 10, y0 + 10], fill=PALETTE["crimson"])


def draw_editorial_caption(base: Image.Image, text: str) -> None:
    """Draws a Vox-style yellow-highlighted editorial caption bar in the lower safe zone."""
    if not text:
        return
    draw = ImageDraw.Draw(base, "RGBA")
    font = load_font(50)
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (WIDTH - tw) // 2
    ty = int(HEIGHT * 0.79)
    draw.rectangle([tx - 20, ty - 12, tx + tw + 20, ty + th + 16], fill=PALETTE["ink"])
    draw.rectangle([tx - 20, ty - 12, tx - 8, ty + th + 16], fill=PALETTE["crimson"])
    draw.text((tx, ty), text, font=font, fill=PALETTE["highlighter"])


def render_frame(
    t: float,
    caption: str = "",
    headline: str = "ARCHIVE FILE 1882",
    pan_x: float = 0.0,
    progress: float = 0.5,
) -> Image.Image:
    """Composes all 4 Vox archival paper-collage layers into a 1080x1920 frame."""
    frame = render_parchment_map(t=t, pan_x=pan_x)
    draw_torn_card(frame, (150, 320, 930, 960), headline=headline, t=t, pan_x=pan_x)
    draw_animated_route(frame, progress=progress)
    draw_editorial_caption(frame, caption)
    return frame


if __name__ == "__main__":
    sample = render_frame(t=1.5, caption="1882 ka secret map...", headline="ARCHIVE FILE 1882", progress=0.85)
    os.makedirs("out", exist_ok=True)
    sample.save("out/preview_frame.png")
    print("Saved out/preview_frame.png")
