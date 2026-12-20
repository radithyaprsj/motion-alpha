"""Render two silent, fictional studies. Run from the repository root."""

import math
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw

SKILLS = Path(__file__).resolve().parents[1] / "skills"
PAPER = SKILLS / "motion-papernews"
CINEMA = SKILLS / "motion-cinematic-documentary"
sys.path[:0] = [str(d / "scripts") for d in (PAPER, CINEMA)]
import cinematic as c
import paper

INK = "#102639"
GOLD = "#FFCB43"
RED = "#C42E21"
MILK = "#FFF6DF"
SIZE = (1080, 1920)


def text(image, message, font, size, center, color, max_width):
    while size > 16 and c.ft(font, size).getlength(message) > max_width:
        size -= 2
    ImageDraw.Draw(image).text(center, message, fill=color, font=c.ft(font, size), anchor="mm")


def ticket(index):
    image = paper.sheet((856, 335), seed=index)
    draw = ImageDraw.Draw(image)
    draw.rectangle((36, 34, 235, 299), fill=INK)
    text(image, f"0{index + 1}", "c", 134, (135, 149), MILK, 162)
    text(image, "BOOTH", "m", 38, (135, 253), GOLD, 169)
    for y in range(30, 320, 24):
        draw.line((267, y, 267, y + 12), fill=INK, width=3)
    for y in (0, 335):
        draw.ellipse((240, y - 27, 294, y + 27), fill=(0, 0, 0, 0))
    text(image, "QUEUE  /  TICKET", "m", 37, (558, 75), INK, 496)
    draw.line((305, 112, 805, 112), fill=INK, width=3)
    rng = np.random.default_rng(100 + index)
    x = 307
    while x < 790:
        w = int(rng.integers(2, 13))
        draw.rectangle((x, 145, x + w, 285), fill=INK)
        x += w + int(rng.integers(4, 11))
    return image


def stamp(opened):
    bg = GOLD if opened else RED
    image = paper.sheet((494, 153), bg)
    color = INK if opened else MILK
    ImageDraw.Draw(image).rectangle((14, 13, 478, 137), outline=color, width=4)
    text(image, "OPEN" if opened else "CLOSED", "h", 92, (246, 77), color, 410)
    return image


def editorial():
    background = paper.sheet(SIZE, "#07534A", roughness=0).convert("RGB")
    draw = ImageDraw.Draw(background, "RGBA")
    for x in range(0, 1080, 76):
        draw.line((x, 0, x, 1920), fill=(255, 255, 231, 20), width=2)
    for y in range(0, 1920, 76):
        draw.line((0, y, 1080, y), fill=(255, 255, 231, 20), width=2)
    draw.ellipse((-270, 990, 830, 2090), fill="#E65332")
    draw.line((95, 165, 985, 165), fill=MILK, width=3)
    text(background, "CITY NEWS   /   ISSUE 01", "m", 42, (540, 108), MILK, 865)
    tickets = [ticket(i) for i in range(3)]
    stamps = [stamp(False), stamp(True), stamp(False)]
    for t in times():
        frame = background.copy()
        change = c.sm((t - 1.64) / 0.38) * (1 - c.sm((t - 4.15) / 0.48))
        first, second = ("Three booths.", "Why the wait?") if change < 0.5 else ("Only one", "is open.")
        y = 318 - 48 * math.sin(change * math.pi)
        text(frame, first, "i", 163, (540, y), MILK, 910)
        text(frame, second, "h", 151, (540, y + 178), GOLD, 933)
        for i in (2, 1, 0):
            spread = c.sm((t - 0.25 - (2 - i) * 0.12) / 0.67) * (1 - c.sm((t - 4.13) / 0.62))
            lift = 30 * math.sin(math.pi * spread)
            angle = (1 - i) * (12 - spread * 9)
            x = 540 + (i - 1) * (59 - 42 * spread)
            y = 1120 + (i - 1) * (160 + spread * 217) + 68 * spread - lift
            face = tickets[i].copy()
            progress = (t - (1.14, 2.21, 1.5)[i]) / 0.21
            if progress > 0 and t < 4.15:
                mark = stamps[i].rotate(-6 if i == 1 else 6, Image.Resampling.BICUBIC, expand=True)
                scale = 1 + 0.24 * (1 - c.ease(progress))
                mark = mark.resize(tuple(round(d * scale) for d in mark.size), Image.Resampling.BICUBIC)
                face.alpha_composite(mark, (560 - mark.width // 2, 193 - mark.height // 2))
            paper.place(frame, face, (x, y), angle=angle, lift=lift)
        yield frame


def hall():
    frame = Image.new("RGB", SIZE, c.dark)
    c.put(frame, c.halo(1860, 1910, "#256496"), 540, 940)
    draw = ImageDraw.Draw(frame)
    for x in range(-1600, 3000, 245):
        draw.line((540, 1010, x, 1920), fill="#153040", width=3)
    for y in (1340, 1390, 1470, 1590, 1760):
        draw.line((0, y, 1080, y), fill="#17394C", width=3)
    for x in (182, 540, 898):
        draw.polygon([(x - 102, 700), (x + 102, 700), (x + 190, 1230), (x - 190, 1230)], fill="#17354C")
        draw.line((x - 103, 700, x + 104, 700), fill="#CDF7FF", width=8)
        c.glint(frame, x, 700, scale=0.58, amp=0.8)
        draw.rounded_rectangle((x - 152, 784, x + 152, 1310), radius=9, fill="#08192B", outline="#658FA2", width=4)
        draw.rectangle((x - 130, 951, x + 130, 1170), fill="#185068")
        c.put(frame, c.halo(320, 377, "#77F7FF"), x, 1040, 0.75)
        draw.line((x - 150, 1173, x + 150, 1173), fill="#C5E7F5", width=9)
        draw.line((x - 128, 1200, x + 128, 1200), fill="#173A52", width=4)
    c.shade(frame)
    return frame


def documentary():
    backdrop = hall()
    for t in times():
        frame = backdrop.copy()
        draw = ImageDraw.Draw(frame)
        zoom = c.sm((t - 1.4) / 1.82) * (1 - c.sm((t - 4.03) / 0.75))
        for i, x in enumerate((182, 540, 898)):
            shut = 0 if i == 1 else c.ease((t - 1.02 - 0.18 * i) / 0.41) * (1 - c.sm((t - 4.05) / 0.58))
            color = c.red if shut > 0.45 else c.blue
            c.say(frame, f"0{i+1}", x, 858, 93, "m", c.white, shine=3)
            draw.line((x - 53, 919, x + 53, 919), fill=color, width=8)
            c.glint(frame, x, 919, color, 0.36, 0.78)
            for j in range(round(13 * shut)):
                y = 951 + j * 17
                draw.rectangle((x - 130, y, x + 130, y + 16), fill="#142638")
                draw.line((x - 130, y, x + 130, y), fill="#41687F", width=2)
            if shut > 0.82:
                draw.rounded_rectangle((x - 102, 1026, x + 102, 1101), radius=9, fill="#AD2634")
                c.say(frame, "CLOSED", x, 1064, 44, "s", c.white, mw=178, shine=0)
            elif i == 1 and t < 4.1:
                c.rise(frame, "OPEN", x, 1066, 61, "s", t - 2.21, c.white)
            c.put(frame, c.halo(180, 970, color), x, 1340, 0.22)
        frame = c.fit(frame, *SIZE, 1 + 0.112 * zoom)
        transition = c.sm((t - 1.7) / 0.42) * (1 - c.sm((t - 4.1) / 0.52))
        title, focus = ("Three booths.", "Why the wait?") if transition < 0.5 else ("Only one", "is open.")
        fade = abs(2 * transition - 1)
        c.say(frame, title, 540, 306 + 44 * (1 - fade), 123, "s", a=fade)
        c.say(frame, focus, 540, 476, 166, "i", c.blue, a=fade)
        c.glint(frame, 250 + 570 * zoom, 592, scale=0.9, amp=0.58)
        yield frame


def times():
    # 60 frames at 80 ms each, shared by the two compositions.
    return (n * 0.08 for n in range(60))


def save(frames, directory):
    small = [f.resize((270, 480), Image.Resampling.LANCZOS) for f in frames]
    # Use one palette for the entire loop to keep the background stable.
    strip = Image.new("RGB", (270 * 10, 480))
    for i, image in enumerate(small[::6]):
        strip.paste(image, (270 * i, 0))
    palette = strip.quantize(colors=256)
    images = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in small]
    dest = directory / "references" / "preview.gif"
    images[0].save(dest, save_all=True, append_images=images[1:], loop=0,
                   duration=80, optimize=False, disposal=1)
    print(dest.relative_to(SKILLS), dest.stat().st_size, "bytes")


if __name__ == "__main__":
    save(editorial(), PAPER)
    save(documentary(), CINEMA)
