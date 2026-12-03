#!/usr/bin/env python3
"""Compose the 3 December 2026 world-news front page (1024x1024).

Layout: masthead naming the day, a lead Beijing-summit story with the
generated hero illustration, four secondary story panels drawn as flat
icons, and an "also today" ticker. All type is rendered with PIL so
every headline stays crisp and correctly spelled at small sizes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (179, 35, 42)
NAVY = (27, 42, 74)
GOLD = (201, 148, 42)
MUTED = (90, 84, 72)
PANEL_BG = (255, 252, 245)
RULE = (20, 20, 20)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def centered(draw, cx, y, s, f, fill=INK, spacing=0):
    if spacing == 0:
        draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)
        return
    widths = [text_w(draw, ch, f) for ch in s]
    total = sum(widths) + spacing * (len(s) - 1)
    x = cx - total / 2
    for ch, w in zip(s, widths):
        draw.text((x, y), ch, font=f, fill=fill)
        x += w + spacing


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- flat icons, drawn in a 96x96 box at (x, y) ---------------------------

def icon_chart(d, x, y):
    d.rounded_rectangle([x, y, x + 96, y + 96], 10, fill=NAVY)
    pts = [(x + 12, y + 74), (x + 34, y + 58), (x + 52, y + 64),
           (x + 70, y + 38), (x + 84, y + 22)]
    d.line(pts, fill=GOLD, width=6, joint="curve")
    for px, py in pts:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(255, 255, 255))
    d.polygon([(x + 84, y + 12), (x + 88, y + 30), (x + 70, y + 26)], fill=GOLD)


def icon_fire(d, x, y):
    d.rounded_rectangle([x, y, x + 96, y + 96], 10, fill=(58, 58, 64))
    for i, (bx, bw, bh) in enumerate([(10, 20, 62), (36, 22, 76), (64, 20, 56)]):
        d.rectangle([x + bx, y + 88 - bh, x + bx + bw, y + 88], fill=(30, 30, 34))
        for wy in range(y + 88 - bh + 8, y + 82, 13):
            d.rectangle([x + bx + 5, wy, x + bx + 10, wy + 6], fill=(255, 196, 64))
            d.rectangle([x + bx + bw - 10, wy, x + bx + bw - 5, wy + 6], fill=(255, 196, 64))
    flame = [(x + 47, y + 6), (x + 60, y + 26), (x + 56, y + 40), (x + 64, y + 30),
             (x + 62, y + 52), (x + 47, y + 62), (x + 32, y + 52), (x + 30, y + 30),
             (x + 38, y + 40), (x + 34, y + 26)]
    d.polygon(flame, fill=(232, 84, 32))
    d.ellipse([x + 40, y + 38, x + 54, y + 56], fill=(255, 176, 48))


def icon_parliament(d, x, y):
    d.rounded_rectangle([x, y, x + 96, y + 96], 10, fill=(244, 233, 214))
    d.polygon([(x + 48, y + 12), (x + 88, y + 34), (x + 8, y + 34)], fill=RED)
    d.ellipse([x + 42, y + 20, x + 54, y + 32], fill=(255, 255, 255))
    for i in range(5):
        cx = x + 14 + i * 17
        d.rectangle([cx, y + 40, cx + 8, y + 76], fill=NAVY)
    d.rectangle([x + 8, y + 80, x + 88, y + 87], fill=NAVY)
    d.rectangle([x + 8, y + 36, x + 88, y + 40], fill=NAVY)


def icon_chip(d, x, y):
    d.rounded_rectangle([x, y, x + 96, y + 96], 10, fill=(16, 36, 28))
    for i in range(4):
        p = x + 24 + i * 16
        d.rectangle([p, y + 8, p + 6, y + 22], fill=GOLD)
        d.rectangle([p, y + 74, p + 6, y + 88], fill=GOLD)
        d.rectangle([x + 8, y + 24 + i * 16, x + 22, y + 30 + i * 16], fill=GOLD)
        d.rectangle([x + 74, y + 24 + i * 16, x + 88, y + 30 + i * 16], fill=GOLD)
    d.rounded_rectangle([x + 22, y + 22, x + 74, y + 74], 6, fill=(24, 92, 60),
                        outline=GOLD, width=3)
    d.rounded_rectangle([x + 36, y + 36, x + 60, y + 60], 4, fill=GOLD)


PANELS = [
    (icon_chart, "WARREN BUFFETT 1930-2026",
     "World mourns the 'Oracle of Omaha', dead at 96"),
    (icon_fire, "HONG KONG FIRE TOLL HITS 159",
     "Burned towers searched as city mourns"),
    (icon_parliament, "INDIA VOTES 33% WOMEN'S QUOTA",
     "Parliament backs an 850-seat house"),
    (icon_chip, "NVIDIA'S HUANG FACES CONGRESS",
     "Defends chip sales to China in Senate hearing"),
]


def panel(img, d, x, y, w, h, icon, title, body):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=PANEL_BG, outline=(210, 200, 178), width=2)
    icon(d, x + 14, y + (h - 96) // 2)
    tx = x + 124
    tw = w - 138
    ty = y + 14
    for line in wrap(d, title, font(SANS_B, 27), tw):
        d.text((tx, ty), line, font=font(SANS_B, 27), fill=INK)
        ty += 32
    ty += 2
    for line in wrap(d, body, font(SANS, 22), tw):
        d.text((tx, ty), line, font=font(SANS, 22), fill=MUTED)
        ty += 27


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 32
    CW = W - 2 * M

    # Masthead
    d.rectangle([M, 22, W - M, 26], fill=RULE)
    centered(d, W // 2, 34, "THE WORLD IN ONE DAY", font(SERIF_B, 52))
    centered(d, W // 2, 98, "THURSDAY 3 DECEMBER 2026", font(SANS_B, 30),
             fill=RED, spacing=3)
    d.rectangle([M, 142, W - M, 145], fill=RULE)
    d.rectangle([M, 149, W - M, 151], fill=RULE)

    # Lead story
    d.text((M, 162), "BEIJING SUMMIT", font=font(SANS_B, 22), fill=RED)
    d.text((M + 228, 162), "· FIRST NORTH KOREAN STATE VISIT IN 44 YEARS",
           font=font(SANS_B, 22), fill=MUTED)
    d.text((M, 188), "Kim's historic Beijing summit", font=font(SERIF_B, 50), fill=INK)
    sub = ("Xi pledges 'unwavering support' as Kim heads home by train "
           "after two days of pomp in the Chinese capital")
    y = 248
    for line in wrap(d, sub, font(SERIF, 25), CW):
        d.text((M, y), line, font=font(SERIF, 25), fill=(45, 42, 36))
        y += 31

    # Hero illustration (generated), cropped to a wide band keeping
    # both faces and the handshake in frame
    hero = Image.open("assets/hero.png").convert("RGB")
    crop = hero.crop((0, 345, 1920, 1005)).resize((CW, 330), Image.LANCZOS)
    crop = crop.quantize(colors=192, method=Image.MEDIANCUT).convert("RGB")
    hy = y + 6
    img.paste(crop, (M, hy))
    d.rectangle([M, hy, W - M, hy + 330], outline=(160, 148, 124), width=2)
    cap_y = hy + 336
    d.text((M, cap_y), "Kim Jong Un and Xi Jinping shake hands at the Great Hall of the People, Beijing.",
           font=font(SANS_I, 19), fill=MUTED)

    # Secondary panels, 2x2
    py = cap_y + 28
    pw = (CW - 16) // 2
    ph = 130
    for i, (icon, title, body) in enumerate(PANELS):
        px = M + (i % 2) * (pw + 16)
        pyy = py + (i // 2) * (ph + 12)
        panel(img, d, px, pyy, pw, ph, icon, title, body)

    # Ticker
    ty = py + 2 * ph + 12 + 10
    d.rectangle([M, ty, W - M, ty + 3], fill=RED)
    ticker = ("ALSO TODAY:  Flash floods swamp Southern California  ·  Lebanon and Israel "
              "hold first direct talks in decades  ·  Oxford's Word of the Year: 'slopaganda'")
    lines = wrap(d, ticker, font(SANS_B, 20), CW)
    for line in lines[:2]:
        centered(d, W // 2, ty + 8, line, font(SANS_B, 20), fill=NAVY)
        ty += 24

    img.save("assets/news.png", optimize=True)
    print("wrote assets/news.png")


if __name__ == "__main__":
    main()
