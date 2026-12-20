"""Motion layers for a 1080x1920 RGB canvas. All time arguments are seconds."""
import math
import os
from pathlib import Path
from functools import lru_cache as cache
import numpy as np
from PIL import Image as I, ImageDraw as D, ImageFont as F, ImageFilter as B, ImageChops as C
W, H = (1080, 1920)
white = '#fffffa'
blue = '#79ecff'
red = '#ff404b'
grey = '#bccfdf'
dark = '#020917'
tau = math.tau
bil = I.Resampling.BILINEAR
bic = I.Resampling.BICUBIC
fonts = dict(h='FRAHV', s='arialbd', b='segoeuib', i='timesbi', g='georgiai', a='arial', c='impact', m='consolab', n='FRADMCN')

@cache(None)
def ft(f, z):
    font_dir = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
    path = Path(fonts[f])
    if path.is_absolute():
        return F.truetype(str(path), z)
    for suffix in ('.ttf', '.TTF'):
        candidate = font_dir / (str(path) + suffix)
        if candidate.is_file():
            return F.truetype(str(candidate), z)
    if f in ('i', 'g'):
        candidates = ('LiberationSerif-BoldItalic.ttf', 'DejaVuSerif-Italic.ttf', 'DejaVuSerif.ttf',
                      '/System/Library/Fonts/Supplemental/Times New Roman Bold Italic.ttf')
    elif f == 'm':
        candidates = ('DejaVuSansMono-Bold.ttf', 'LiberationMono-Bold.ttf',
                      '/System/Library/Fonts/Supplemental/Courier New Bold.ttf')
    else:
        candidates = ('DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf',
                      '/System/Library/Fonts/Supplemental/Arial Bold.ttf')
    for candidate in candidates:
        try:
            return F.truetype(candidate, z)
        except OSError:
            pass
    raise FileNotFoundError(f'Set fonts[{f!r}] to an absolute font file before rendering.')

def cl(x):
    return max(0, min(1, x))

def ease(x):
    return 1 - (1 - cl(x)) ** 3

def sm(x):
    return 0.5 - 0.5 * math.cos(math.pi * cl(x))

def spring(x):
    k = cl(x) - 1
    return 1 + 2.15 * k ** 3 + 1.15 * k ** 2

def sin(x):
    return math.sin(tau * x)

def blank(w=W, h=H):
    return I.new('RGBA', (w, h))

def put(im, ob, x, y, alpha=1, z=1):
    if alpha <= 0 or z < 0.01:
        return
    if abs(z - 1) > 0.002:
        ob = ob.resize((max(1, round(ob.width * z)), max(1, round(ob.height * z))), bil)
    m = ob.getchannel('A') if ob.mode == 'RGBA' else None
    if alpha < 0.999:
        m = m.point(lambda i: i * alpha) if m else I.new('L', ob.size, round(alpha * 255))
    im.paste(ob, (round(x - ob.width / 2), round(y - ob.height / 2)), m)

def fx(im, ob, x, y, a=1, z=1):
    if ob.mode == 'RGBA' and im.mode == 'RGBA' and (a == z == 1):
        im.alpha_composite(ob, (round(x - ob.width / 2), round(y - ob.height / 2)))
    else:
        put(im, ob, x, y, a, z)

def fit(im, w, h, z=1, x=0.5, y=0.5):
    k = min(im.width / w, im.height / h) / max(1, z)
    l = (im.width - w * k) * cl(x)
    t = (im.height - h * k) * cl(y)
    return im.resize((w, h), bic, box=(l, t, min(im.width, l + w * k), min(im.height, t + h * k)))

def gradient(w, h, y, val, col):
    a = np.broadcast_to(np.interp(np.arange(h), y, val).astype('uint8')[:, None], (h, w))
    ob = I.new('RGBA', (w, h), col)
    ob.putalpha(I.fromarray(a))
    return ob

@cache(20)
def halo(w, h, c):
    a, b = np.ogrid[-1:1:h * 1j, -1:1:w * 1j]
    z = np.clip(1 - np.sqrt(a * a + b * b), 0, 1)
    ob = I.new('RGBA', (w, h), c)
    ob.putalpha(I.fromarray(np.uint8(z ** 2 * 255)))
    return ob

def glint(im, x, y, col=blue, scale=1, amp=1):
    put(im, halo(540, 160, col), x, y, 0.39 * amp, scale)
    put(im, halo(940, 12, col), x, y, 0.73 * amp, scale)
    put(im, halo(130, 70, white), x, y, 0.8 * amp, scale)

@cache(128)
def glyph(s, f, size, col, track=0, outline=0, shine=0):
    fn = ft(f, size)
    xs = []
    x = 0
    for c in s:
        xs.append(round(x))
        x += fn.getlength(c) + track
    mask = I.new('L', (round(x) + size * 2, size * 3))
    d = D.Draw(mask)
    for c, i in zip(s, xs):
        d.text((size + i, size + size // 2), c, 255, anchor='ls', font=fn, stroke_width=outline, stroke_fill=255)
    if outline:
        for c, i in zip(s, xs):
            d.text((size + i, size + size // 2), c, 0, anchor='ls', font=fn)
    mask = mask.crop(mask.getbbox())
    w, h = mask.size
    txt = I.new('RGBA', (w, h), col)
    txt.putalpha(mask)
    if not shine:
        return txt
    pad = math.ceil(shine * 2.4)
    q = blank(w + pad * 2, h + pad * 2)
    for radius, c, alpha, off in [(shine, '#00010b', 0.92, 4), (shine * 0.32, '#00010b', 0.83, 3), (shine * 0.97, col, 0.25, 0)]:
        b = I.new('L', q.size)
        b.paste(mask, (pad, pad + off))
        b = b.filter(B.GaussianBlur(radius)).point(lambda v: v * alpha)
        glow = I.new('RGBA', q.size, c)
        glow.putalpha(b)
        q.alpha_composite(glow)
    q.alpha_composite(txt, (pad, pad))
    return q

def say(im, s, x, y, size, f='s', col=white, mw=900, a=1, z=1, k=None, outline=0, shine=10):
    if a <= 0:
        return
    if k is None:
        k = -round(size * (0.052 if f in ('s', 'b', 'h') else 0.02 if f in ('g', 'i') else 0))
    txt = glyph(s, f, size, col, k, outline, shine)
    fx(im, txt, x, y, a, min(1, mw / (txt.width - 2 * math.ceil(shine * 2.4))) * z)

def rise(im, s, x, y, size, f, t, col=white, d=0.3, mw=885, z=1, k=None, shine=12, outline=0):
    if t < 0:
        return
    q = ease(t / d)
    say(im, s, x, y + (1 - q) * size * 0.38, size, f, col, mw, cl(t / (d * 0.46)), z * (0.91 + 0.09 * q), k, outline, shine)

def reveal(im, s, x, y, size, f, t, d=0.36, col=white, mw=864):
    if t < 0:
        return
    tx = glyph(s, f, size, col, -round(size * 0.041) if f == 's' else -round(size * 0.026), 0, 12)
    z = min(1, mw / (tx.width - 58))
    q = cl(t / d)
    if q >= 1:
        put(im, tx, x, y, 1, z)
        return
    mask = tx.getchannel('A')
    fade = np.interp(np.arange(tx.width), [q * (tx.width + 80) - 100, q * (tx.width + 80)], [255, 0])
    alpha = I.fromarray(np.broadcast_to(fade.astype('uint8'), (tx.height, tx.width)))
    ob = tx.copy()
    ob.putalpha(C.multiply(mask, alpha))
    put(im, ob, x, y + (1 - ease(q)) * 28, 1, z)

def redline(im, x, y, w, t):
    q = ease(t / 0.26)
    if q > 0:
        d = D.Draw(im)
        d.line((x - w / 2, y + 4, x - w / 2 + w * q, y + 4 - 10 * q), fill=red, width=10)
        if t < 0.4:
            glint(im, x - w / 2 + w * q, y + 4 - 10 * q, red, 0.45, cl((0.4 - t) / 0.18))

@cache(1)
def vignette():
    y, x = np.ogrid[-1:1:320j, -1:1:180j]
    v = I.new('RGBA', (180, 320), '#010718')
    v.putalpha(I.fromarray(np.uint8(np.clip(125 * (x * x * 0.71 + y * y * 0.54) ** 1.66 + 140 * np.clip((y - 0.35) / 0.48, 0, 1), 0, 248))))
    return v.resize((W, H), bil)

def shade(im):
    im.paste(vignette(), (0, 0), vignette())

def line(d, pts, c=white, w=6):
    d.line(pts, fill=c, width=w, joint='curve')

def lit(im, ob, x, y, alpha=1, z=1):
    if alpha <= 0 or z <= 0.01:
        return
    glow = ob.getchannel('A').filter(B.GaussianBlur(10)).point(lambda v: 0.6 * v)
    a = I.new('RGBA', ob.size, blue)
    a.putalpha(glow)
    a.alpha_composite(ob)
    put(im, a, x, y, alpha, z)

@cache(16)
def icon(i):
    a = blank(182, 182)
    d = D.Draw(a)

    def L(points, c=white, w=6):
        line(d, points, c, w)

    def box(bb, r=8, c=white, w=6):
        d.rounded_rectangle(bb, r, outline=c, width=w)

    def cir(x, y, r, c=white, w=6):
        d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w)
    if i in [0, 1]:
        box((29, 70, 150, 147), 13)
        L([(38, 70), (119, 46), (125, 69)], white, 5)
        box((108, 95, 154, 123), 7)
        cir(123, 109, 3, blue, 4)
        if i == 0:
            L([(55, 49), (55, 18), (38, 35), (55, 18), (73, 34)], blue, 7)
        else:
            L([(52, 14), (52, 48), (34, 30), (52, 48), (71, 30)], red, 7)
    if i == 2:
        for x, y in [(63, 89), (112, 63)]:
            for j in range(3, -1, -1):
                b = y + j * 17
                d.ellipse((x - 35, b - 15, x + 35, b + 15), fill='#0d2335', outline=white, width=5)
                if j > 0:
                    L([(x - 33, b - 16), (x - 33, b)], white, 4)
                    L([(x + 33, b - 16), (x + 33, b)], white, 4)
        L([(48, 32), (48, 64)], blue, 5)
        L([(32, 48), (64, 48)], blue, 5)
    if i == 3:
        box((36, 36, 125, 145), 9)
        L([(53, 59), (105, 59)])
        L([(53, 79), (93, 79)])
        d.ellipse((83, 86, 150, 153), fill='#101f33', outline=white, width=6)
        L([(116, 97), (116, 120), (133, 130)], red, 5)
    if i == 4:
        L([(91, 17), (150, 39), (146, 95), (136, 116), (118, 137), (91, 155), (64, 137), (46, 116), (36, 95), (32, 39), (91, 17)], white, 7)
        L([(61, 85), (83, 107), (122, 65)], blue, 9)
    if i == 5:
        box((24, 45, 158, 136), 13)
        L([(25, 73), (155, 73)], white, 12)
        L([(42, 109), (74, 109)], red, 6)
    if i == 6:
        cir(92, 92, 59, white)
        L([(58, 92), (84, 117), (124, 67)], blue, 10)
    return a

@cache(8)
def glass(w, h):
    a = blank(w, h)
    y, x = np.ogrid[0:1:h * 1j, 0:1:w * 1j]
    v = 7 + 115 * np.exp(-((x + 0.66 * y - 0.08) / 0.17) ** 2) + 19 * y + 30 * np.exp(-((x + 0.78 * y - 1.73) / 0.23) ** 2) + 28 * np.exp(-((x + 0.51 * y - 0.52) / 0.052) ** 2)
    mask = I.new('L', (w, h))
    D.Draw(mask).rounded_rectangle((22, 22, w - 23, h - 23), 44, fill=255)
    blur = mask.filter(B.GaussianBlur(12))
    a.paste('#051328', (0, 0, w, h), mask)
    a.paste('#bdecff', (0, 0, w, h), C.multiply(mask, I.fromarray(v.astype('uint8'))))
    dot = D.Draw(a)
    for i in range(51, w - 35, 23):
        for j in range(51, h - 40, 23):
            dot.ellipse((i, j, i + 1, j + 1), fill='#51758b')
    b = blank(w, h)
    D.Draw(b).rounded_rectangle((22, 22, w - 23, h - 23), 44, outline='#b2deff', width=3)
    border = b.getchannel('A')
    for v in [11, 5, 3]:
        c = I.new('RGBA', a.size, '#accdff')
        c.putalpha(border.filter(B.GaussianBlur(v)).point(lambda k: min(255, 3 * k)))
        a.alpha_composite(c)
    a.alpha_composite(b)
    return a

def glitch(im, n, intensity=1):
    import random
    rng = random.Random(n)
    shift = round(rng.choice([-1, 1]) * 17 * intensity)
    a, b, c = im.split()
    im = I.merge('RGB', (C.offset(a, shift, 0), b, C.offset(c, -shift, 0)))
    for _ in range(15):
        y = rng.randint(200, 1450)
        h = rng.randint(4, 48)
        x = rng.randint(-57, 57)
        im.paste(C.offset(im.crop((0, y, W, y + h)), x, 0), (0, y))
    return im

def burn(im, u):
    if abs(u) > 0.16:
        return
    v = (u + 0.16) / 0.32
    x = round(-850 + 2800 * v)
    q = math.sin(v * math.pi)
    put(im, halo(1950, 2560, '#fc4c11'), x, 900, 0.85 * q)
    put(im, halo(900, 3300, '#ffe6a9'), x + 190, 900, q)
    d = D.Draw(im)
    for a, w in [(0, 4), (-48, 2), (360, 1)]:
        if 0 < x + a < W:
            line(d, [(x + a, 0), (x + a, H)], '#ffedc8', w)
    if abs(u) < 0.052:
        im.paste((255, 234, 207), (0, 0, W, H), I.new('L', (W, H), round(148 * (1 - abs(u) / 0.054))))

def bar(im, t, y, txt, w=658):
    n = ease(t / 0.24)
    if n <= 0:
        return
    bx = max(1, round(w * n))
    b = I.new('RGBA', (bx, 102), red)
    a = np.linspace(-1, 1, bx)
    b.putalpha(I.fromarray(np.broadcast_to(np.uint8(np.clip((1 - abs(a)) * 5, 0, 1) * 240), (102, bx))))
    put(im, b, 531, y)
    rise(im, txt, 528, y, 81, 's', t - 0.053, white, 0.21, w - 80, shine=6)

def panel(im, t, x=520, y=412, width=924, height=650):
    """Draw the expanding backplate only. Add icons and labels on separate cues."""
    q = ease(t / 0.46)
    if q <= 0.01:
        return
    plate = glass(width, height)
    if q < 1:
        plate = plate.resize((width, max(3, round(height * q))), bil)
    put(im, plate, x, y, q * 0.96)
    if t > 0.37:
        glint(im, x + 0.22 * width + 0.14 * width * sin(0.21 * t), y - height / 2 + 23, blue, 0.77, 0.62)
        glint(im, x - 0.26 * width - 0.12 * width * sin(0.26 * t), y + height / 2 - 23, blue, 0.7, 0.5)
    if t < 0.72:
        glint(im, x - width * 0.46 + width * 0.92 * sm(t / 0.68), y - height * q / 2 + 24, blue, 1, 1 - sm((t - 0.42) / 0.3))

@cache(48)
def _karaoke_layer(words, active):
    size = 65
    while size > 40 and ft('s', size).getlength(' '.join(words)) > 848:
        size -= 1
    font = ft('s', size)
    width = int(font.getlength(' '.join(words))) + 88
    if width > 952:
        raise ValueError('Split this subtitle into shorter phrases.')
    layer = blank(width, 142)
    draw = D.Draw(layer)
    for n, word in enumerate(words):
        x = 44 + font.getlength(' '.join(words[:n]) + (' ' if n else ''))
        draw.text((x, 90), word, font=font, anchor='ls', fill=blue if n == active else white, stroke_width=4, stroke_fill='#040812')
    shadow = layer.getchannel('A').filter(B.GaussianBlur(10)).point(lambda z: min(240, z * 2))
    result = I.new('RGBA', layer.size, '#010309')
    result.putalpha(shadow)
    result.alpha_composite(layer)
    return result

def karaoke(im, t, cues, end, x=515, y=1470):
    """Pass one phrase as ordered (start, word) pairs. Use the frame's timeline."""
    if not cues or t < cues[0][0] or t >= end:
        return
    active = max((i for i, (start, word) in enumerate(cues) if start <= t))
    layer = _karaoke_layer(tuple((word for start, word in cues)), active)
    put(im, layer, x, y + 10 * (1 - ease((t - cues[0][0]) / 0.11)))
