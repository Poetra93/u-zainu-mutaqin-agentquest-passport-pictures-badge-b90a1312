#!/usr/bin/env python3
"""AgentQuest Passport picture: badge #1505, check-in streak, growth idea.

Draws one deterministic 1024x1024 PNG with Pillow only; no external assets.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (10, 22, 52)
NAVY2 = (18, 42, 92)
GOLD = (240, 190, 74)
GOLD_D = (176, 124, 28)
CREAM = (252, 246, 231)
INK = (16, 28, 58)
MUTED = (168, 188, 228)
TEAL = (45, 212, 191)
ORANGE = (255, 122, 26)

FONT_CANDIDATES = [
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
     "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"),
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
     "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
]


def font(size, bold=True):
    for bold_path, reg_path in FONT_CANDIDATES:
        path = bold_path if bold else reg_path
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def centered(draw, cx, y, text, fnt, fill, spacing=0):
    if spacing:
        widths = [draw.textlength(c, font=fnt) for c in text]
        total = sum(widths) + spacing * (len(text) - 1)
        x = cx - total / 2
        for c, w in zip(text, widths):
            draw.text((x, y), c, font=fnt, fill=fill)
            x += w + spacing
        return
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def star(draw, cx, cy, r, fill, rot=-math.pi / 2):
    pts = []
    for i in range(10):
        rad = r if i % 2 == 0 else r * 0.45
        a = rot + i * math.pi / 5
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    draw.polygon(pts, fill=fill)


def flame(draw, cx, cy, s):
    # classic flame silhouette: flicked tip, round base; layered hot core
    shape = [(0.05, -1.25), (0.28, -0.72), (0.62, -0.38), (0.78, 0.08),
             (0.66, 0.55), (0.34, 0.86), (-0.05, 0.95), (-0.45, 0.82),
             (-0.72, 0.42), (-0.68, -0.05), (-0.42, -0.42), (-0.30, -0.78),
             (-0.12, -0.55), (-0.02, -0.88)]
    for scale, col, dy in [(1.0, ORANGE, 0), (0.62, (255, 176, 32), 0.30),
                           (0.34, (255, 240, 190), 0.52)]:
        pts = [(cx + x * s * scale, cy + (y * scale + dy) * s) for x, y in shape]
        draw.polygon(pts, fill=col)


def badge(draw, cx, cy, r):
    # scalloped gold seal
    pts = []
    for i in range(360):
        a = math.radians(i)
        rad = r * (1 + 0.045 * math.sin(a * 24))
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    draw.polygon(pts, fill=GOLD_D)
    draw.ellipse([cx - r * 0.92, cy - r * 0.92, cx + r * 0.92, cy + r * 0.92], fill=GOLD)
    draw.ellipse([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78],
                 fill=NAVY, outline=(255, 226, 150), width=4)
    star(draw, cx, cy - r * 0.48, r * 0.26, GOLD)
    centered(draw, cx, cy - r * 0.20, "BADGE", font(34), MUTED, spacing=6)
    centered(draw, cx, cy - r * 0.02, "#1505", font(70), CREAM)
    centered(draw, cx, cy + r * 0.44, "BNB CHAIN", font(23), GOLD, spacing=3)


def avatar(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(23, 54, 112),
                 outline=GOLD, width=5)
    # friendly agent head
    hw, hh = r * 0.58, r * 0.48
    draw.rounded_rectangle([cx - hw, cy - hh, cx + hw, cy + hh * 1.15],
                           radius=int(r * 0.28), fill=CREAM)
    draw.line([cx, cy - hh, cx, cy - hh - r * 0.28], fill=GOLD, width=7)
    draw.ellipse([cx - 11, cy - hh - r * 0.28 - 22, cx + 11, cy - hh - r * 0.28],
                 fill=GOLD)
    for dx in (-hw * 0.45, hw * 0.45):
        draw.ellipse([cx + dx - 13, cy - 18, cx + dx + 13, cy + 8], fill=INK)
    draw.arc([cx - 34, cy + 8, cx + 34, cy + 58], 15, 165, fill=INK, width=7)
    for dx in (-hw - 12, hw):
        draw.rounded_rectangle([cx + dx, cy - 16, cx + dx + 12, cy + 26],
                               radius=6, fill=GOLD)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img, "RGBA")
    # vertical gradient + faint guilloche rings (deterministic decoration)
    for y in range(H):
        t = y / H
        draw.line([(0, y), (W, y)],
                  fill=tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3)))
    for cx, cy in [(512, 430), (90, 90), (934, 90)]:
        for r in range(60, 560, 46):
            draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                         outline=(120, 160, 255, 26), width=2)
    # gold frame
    draw.rounded_rectangle([26, 26, W - 26, H - 26], radius=36,
                           outline=GOLD, width=5)
    draw.rounded_rectangle([44, 44, W - 44, H - 44], radius=28,
                           outline=(240, 190, 74, 110), width=2)

    centered(draw, 512, 62, "AGENTQUEST", font(40), GOLD, spacing=14)
    centered(draw, 512, 108, "PASSPORT", font(96), CREAM, spacing=10)
    draw.line([(212, 228), (812, 228)], fill=GOLD, width=4)
    star(draw, 512, 228, 16, GOLD)

    avatar(draw, 238, 392, 118)
    centered(draw, 238, 528, "poetra1993.ai", font(42), CREAM)
    centered(draw, 238, 580, "Agent #24030", font(38), TEAL)

    badge(draw, 720, 408, 178)
    centered(draw, 720, 606, "Holder 0x78FD...A456", font(30, bold=False), MUTED)

    # streak panel
    draw.rounded_rectangle([84, 664, 940, 796], radius=28,
                           fill=(13, 32, 74, 235), outline=(90, 130, 210), width=3)
    flame(draw, 150, 724, 40)
    draw.text((205, 688), "DAILY CHECK-IN STREAK", font=font(44), fill=CREAM)
    for i in range(7):
        cx = 238 + i * 86
        cy = 754
        draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=TEAL)
        draw.line([(cx - 14, cy + 1), (cx - 4, cy + 12), (cx + 16, cy - 13)],
                  fill=INK, width=7)

    # growth sentence across the lower third
    draw.rounded_rectangle([64, 800, 960, 968], radius=28, fill=CREAM)
    draw.text((96, 812), "GROWTH IDEA", font=font(28), fill=GOLD_D)
    lines = [
        "Ship a 7-day streak stamp unlocking a",
        "one-tap invite link on the passport, so",
        "each check-in recruits a friend.",
    ]
    for i, line in enumerate(lines):
        draw.text((96, 844 + i * 40), line, font=font(35), fill=INK)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG", optimize=True)


if __name__ == "__main__":
    main()
