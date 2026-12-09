"""Shrink the portfolio screenshots: every PNG in static/image becomes a JPEG
that fits inside 1920x1080 (unless the JPEG would be bigger than the PNG).
"""

from pathlib import Path

from PIL import Image

BASE_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = BASE_DIR / "static" / "image"

MAX_SIZE = (1920, 1080)
QUALITY = 82  


for png_path in sorted(IMAGE_DIR.glob("*.png")):
    jpg_path = png_path.with_suffix(".jpg")

    with Image.open(png_path) as image:
        image = image.convert("RGB")

        image.thumbnail(MAX_SIZE, Image.Resampling.LANCZOS)

        image.save(jpg_path, "JPEG", quality=QUALITY, optimize=True, progressive=True)

    before = png_path.stat().st_size / 1024
    after = jpg_path.stat().st_size / 1024

    if after >= before:
        jpg_path.unlink()
        print(f"{png_path.name:40} {before:7.0f} KB    kept PNG (JPEG would be {after:.0f} KB)")
        continue

    print(f"{png_path.name:40} {before:7.0f} KB -> {after:5.0f} KB  {image.size[0]}x{image.size[1]}")
