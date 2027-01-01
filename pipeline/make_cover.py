"""Genera docs/cover.jpg 3000x3000 per "Il punto sull'AI" (da Podcast/pipeline/make_cover.py).

Uso:
    python pipeline/make_cover.py
"""
from __future__ import annotations

import logging
import sys
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("make_cover")

SIZE = 3000
BG = (22, 20, 30)        # grafite
FG = (240, 244, 255)
ACCENT = (255, 138, 61)  # arancio: distingue lo show da quello on demand


def _load_config() -> dict:
    with (ROOT / "config.yaml").open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def _font(size: int) -> ImageFont.FreeTypeFont:
    # Prova font di sistema macOS; fallback al font di default di PIL.
    for path in (
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ):
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def _wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont,
          max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if draw.textlength(cand, font=font) <= max_width:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main() -> int:
    cfg = _load_config()
    pod = cfg.get("podcast", {})
    titolo = str(pod.get("titolo", "Podcast AI"))
    sottotitolo = str(pod.get("autore", ""))

    img = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(img)

    # Barra d'accento in alto.
    draw.rectangle([0, 0, SIZE, 120], fill=ACCENT)
    draw.rectangle([0, SIZE - 120, SIZE, SIZE], fill=ACCENT)

    title_font = _font(240)
    margin = 300
    lines = _wrap(draw, titolo, title_font, SIZE - 2 * margin)

    # Altezza totale blocco titolo.
    line_h = int(240 * 1.2)
    block_h = line_h * len(lines)
    y = (SIZE - block_h) // 2 - 100
    for line in lines:
        w = draw.textlength(line, font=title_font)
        draw.text(((SIZE - w) / 2, y), line, font=title_font, fill=FG)
        y += line_h

    if sottotitolo:
        sub_font = _font(120)
        w = draw.textlength(sottotitolo, font=sub_font)
        draw.text(((SIZE - w) / 2, y + 60), sottotitolo, font=sub_font, fill=ACCENT)

    out = ROOT / str(pod.get("cover", "assets/cover.jpg"))
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(out), "JPEG", quality=90)
    logger.info("Cover generata: %s (%dx%d)", out, SIZE, SIZE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
