"""Paper cutouts and contact shadows for Pillow. Coordinates are in pixels."""

import math

import numpy as np
from PIL import Image, ImageFilter


def sheet(size, color="#F5EDDA", *, seed=0, roughness=5):
    """Return a reusable RGBA sheet. Keep the seed fixed between frames."""
    w, h = size
    if min(w, h) < 2 or roughness < 0:
        raise ValueError("Use dimensions >= 2 and non-negative roughness.")
    rng = np.random.default_rng(seed)
    base = np.asarray(Image.new("RGB", (1, 1), color), dtype=np.int16)[0, 0]
    grain = rng.normal(0, 5, (h, w, 1)).astype(np.int16)
    rgb = np.clip(base + grain, 0, 255).astype(np.uint8)
    image = Image.fromarray(rgb)
    y, x = np.ogrid[:h, :w]
    depth = min(roughness, min(size) / 6)

    def fray(length):
        return rng.uniform(0, depth, length)

    visible = ((x >= fray(h)[:, None]) & (w - 1 - x >= fray(h)[:, None])
               & (y >= fray(w)) & (h - 1 - y >= fray(w)))
    image.putalpha(Image.fromarray(visible.astype(np.uint8) * 255))
    return image


def place(frame, layer, center, *, angle=0, lift=0, scale=1):
    """Composite onto an RGB canvas in place. Angle is counterclockwise.

    Lift controls the shadow only. Animate the center separately to set
    the object's path. Use the original layer for each frame.
    """
    if frame.mode != "RGB" or layer.mode != "RGBA":
        raise ValueError("Expected an RGB canvas and an RGBA layer.")
    if scale <= 0 or lift < 0:
        raise ValueError("Use positive scale and non-negative lift.")
    if scale != 1:
        size = tuple(max(1, round(d * scale)) for d in layer.size)
        layer = layer.resize(size, Image.Resampling.LANCZOS)
    if angle:
        layer = layer.rotate(angle, Image.Resampling.BICUBIC, expand=True)
    x, y = (round(c - d / 2) for c, d in zip(center, layer.size))
    alpha = layer.getchannel("A")
    radius = 3 + lift * 0.4
    pad = math.ceil(radius * 3)
    mask = Image.new("L", (layer.width + 2 * pad, layer.height + 2 * pad))
    mask.paste(alpha, (pad, pad))
    mask = mask.filter(ImageFilter.GaussianBlur(radius))
    opacity = 0.48 / (1 + lift / 80)
    mask = mask.point(lambda value: value * opacity)
    left = x - pad + round(2 + lift * 0.25)
    top = y - pad + round(5 + lift * 0.85)
    frame.paste("#07132A", (left, top, left + mask.width, top + mask.height), mask)
    frame.paste(layer, (x, y), alpha)
