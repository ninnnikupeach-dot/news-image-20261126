#!/usr/bin/env python3
"""Deterministic 1024x1024 world-news mosaic for 26 Nov 2026."""

import os

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
OUT_NAME = "entry.png"

NAVY = (16, 20, 28)
NAVY_2 = (24, 30, 40)
CRIMSON = (138, 28, 36)
CRIMSON_DARK = (96, 18, 26)
GOLD = (212, 175, 106)
GOLD_DIM = (168, 138, 78)
CREAM = (244, 236, 220)
CREAM_2 = (236, 226, 206)
INK = (28, 24, 20)
INK_SOFT = (78, 68, 58)
WHITE = (248, 244, 236)
FLAME_Y = (238, 186, 62)
FLAME_O = (214, 96, 36)
FLAME_R = (176, 42, 32)
NILE = (46, 98, 148)
STEEL = (72, 78, 88)
STEEL_D = (42, 46, 54)
SKY = (92, 148, 178)
BALLOON = (196, 64, 72)
WIND = (210, 222, 230)
OLIVE = (92, 86, 52)
KHAKI = (168, 156, 108)
MISSILE = (64, 68, 58)
SPACE = (28, 48, 86)
EARTH = (48, 92, 128)
SAT = (200, 208, 220)
TEAL = (36, 112, 92)
TEAL_2 = (64, 148, 118)
LAW = (86, 70, 102)
PARCH = (232, 220, 190)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

STORIES = [
    {
        "title": "CAIRO TANKER INFERNO",
        "body": "Fuel tanker fire lights up the Nile corniche; crews battle the blaze for hours.",
        "bar": (196, 72, 32),
        "icon": "tanker",
    },
    {
        "title": "MACY'S PARADE POSTPONED",
        "body": "High winds ground the giant balloons; the Thanksgiving parade is delayed a day.",
        "bar": (64, 122, 158),
        "icon": "parade",
    },
    {
        "title": "KIM'S TACTICAL NUKES",
        "body": "North Korea parades tactical nuclear units as Kim Jong Un vows faster deployment.",
        "bar": (120, 92, 40),
        "icon": "nukes",
    },
    {
        "title": "SPACEX STARMIND",
        "body": "SpaceX unveils Starmind: a million-satellite AI constellation plan.",
        "bar": (44, 72, 132),
        "icon": "starmind",
    },
    {
        "title": "SOLOMONS-AUSTRALIA PACT",
        "body": "Solomon Islands and Australia sign a new security and policing treaty.",
        "bar": (32, 118, 92),
        "icon": "pact",
    },
    {
        "title": "CASE 4000 DROPPED",
        "body": "Prosecutors drop the Case 4000 charges against Netanyahu.",
        "bar": (92, 70, 118),
        "icon": "case",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def measure(draw, text, fnt):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]


def wrap_text(draw, text, fnt, max_width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if current == "" else current + " " + word
        tw, _ = measure(draw, trial, fnt)
        if tw <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit_size(draw, text, path, max_size, min_size, max_width):
    for size in range(max_size, min_size - 1, -1):
        fnt = font(path, size)
        tw, _ = measure(draw, text, fnt)
        if tw <= max_width:
            return fnt
    return font(path, min_size)


def draw_spaced(draw, text, x, y, fnt, fill, spacing, anchor_center=True):
    widths = [measure(draw, ch, fnt)[0] for ch in text]
    total = sum(widths) + spacing * (len(text) - 1 if len(text) else 0)
    cx = x - total // 2 if anchor_center else x
    cursor = cx
    for ch, ww in zip(text, widths):
        draw.text((cursor, y), ch, font=fnt, fill=fill)
        cursor += ww + spacing


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def poly(draw, pts, fill, outline=None):
    draw.polygon(pts, fill=fill, outline=outline)


def icon_tanker(draw, x, y, w, h):
    cx = x + w // 2
    cy = y + h // 2 + 8
    # Nile band
    draw.rectangle([x + 10, y + h - 28, x + w - 10, y + h - 10], fill=NILE)
    for i, yy in enumerate((y + h - 24, y + h - 16)):
        x0 = x + 18 + i * 10
        draw.arc([x0, yy - 4, x0 + 36, yy + 8], 0, 180, fill=(120, 170, 200), width=2)
        draw.arc([x0 + 50, yy - 4, x0 + 86, yy + 8], 0, 180, fill=(120, 170, 200), width=2)
        draw.arc([x0 + 100, yy - 4, x0 + 136, yy + 8], 0, 180, fill=(120, 170, 200), width=2)
    # tanker body
    rounded(draw, [cx - 86, cy - 4, cx + 54, cy + 28], 7, STEEL_D, STEEL, 2)
    # tank ribs
    for rx in (cx - 70, cx - 42, cx - 14, cx + 14):
        draw.line([(rx, cy - 2), (rx, cy + 26)], fill=STEEL, width=2)
    # cab
    rounded(draw, [cx + 50, cy - 22, cx + 88, cy + 28], 4, (58, 62, 70), STEEL, 2)
    draw.rectangle([cx + 58, cy - 14, cx + 80, cy + 2], fill=(140, 190, 210))
    # bumper
    draw.rectangle([cx + 84, cy + 16, cx + 94, cy + 26], fill=STEEL)
    # wheels
    for wx in (cx - 62, cx - 18, cx + 62):
        draw.ellipse([wx - 12, cy + 22, wx + 12, cy + 46], fill=(28, 28, 30), outline=STEEL, width=2)
        draw.ellipse([wx - 5, cy + 29, wx + 5, cy + 39], fill=(90, 90, 96))
    # flames
    flames = [
        (FLAME_R, [(cx - 70, cy - 4), (cx - 52, cy - 78), (cx - 34, cy - 4)]),
        (FLAME_O, [(cx - 50, cy - 4), (cx - 28, cy - 96), (cx - 6, cy - 4)]),
        (FLAME_Y, [(cx - 28, cy - 4), (cx - 8, cy - 72), (cx + 12, cy - 4)]),
        (FLAME_O, [(cx - 8, cy - 4), (cx + 14, cy - 88), (cx + 34, cy - 4)]),
        (FLAME_R, [(cx + 10, cy - 4), (cx + 28, cy - 60), (cx + 46, cy - 4)]),
    ]
    for color, pts in flames:
        poly(draw, pts, color)
    # inner yellow cores
    poly(draw, [(cx - 36, cy - 8), (cx - 26, cy - 54), (cx - 14, cy - 8)], FLAME_Y)
    poly(draw, [(cx - 4, cy - 8), (cx + 8, cy - 50), (cx + 20, cy - 8)], WHITE)


def icon_parade(draw, x, y, w, h):
    cx = x + w // 2 - 8
    cy = y + h // 2 - 6
    # wind streaks
    for i, (x1, y1, x2) in enumerate(((18, 18, 110), (28, 38, 130), (22, 58, 100), (40, 78, 140))):
        yy = y + y1 + i * 2
        draw.line([(x + x1, yy), (x + x2, yy)], fill=SKY, width=3)
        draw.line([(x + x2, yy), (x + x2 + 14, yy - 8)], fill=SKY, width=3)
    # balloon
    draw.ellipse([cx - 48, cy - 58, cx + 48, cy + 28], fill=BALLOON, outline=CRIMSON_DARK, width=3)
    draw.ellipse([cx - 22, cy - 48, cx + 8, cy - 18], fill=(220, 110, 118))
    # gondola
    draw.polygon(
        [(cx - 16, cy + 40), (cx + 16, cy + 40), (cx + 22, cy + 62), (cx - 22, cy + 62)],
        fill=(92, 58, 36),
        outline=INK,
    )
    draw.line([(cx - 28, cy + 24), (cx - 16, cy + 40)], fill=INK, width=2)
    draw.line([(cx + 28, cy + 24), (cx + 16, cy + 40)], fill=INK, width=2)
    draw.line([(cx, cy + 28), (cx, cy + 40)], fill=INK, width=2)
    # grounded mark
    draw.line([(cx + 58, cy - 50), (cx + 98, cy + 20)], fill=CRIMSON, width=8)
    draw.line([(cx + 98, cy - 50), (cx + 58, cy + 20)], fill=CRIMSON, width=8)


def icon_nukes(draw, x, y, w, h):
    def missile(mx, my, scale):
        bw = int(18 * scale)
        bh = int(70 * scale)
        body = [mx - bw, my - bh // 2 + 8, mx + bw, my + bh // 2]
        rounded(draw, body, 4, MISSILE, KHAKI, 2)
        poly(
            draw,
            [
                (mx, my - bh // 2 - int(22 * scale)),
                (mx - bw, my - bh // 2 + 10),
                (mx + bw, my - bh // 2 + 10),
            ],
            (140, 48, 40),
        )
        # fins
        fy = my + bh // 2 - 8
        poly(draw, [(mx - bw, fy - 10), (mx - bw - int(14 * scale), fy + 14), (mx - bw, fy + 8)], OLIVE)
        poly(draw, [(mx + bw, fy - 10), (mx + bw + int(14 * scale), fy + 14), (mx + bw, fy + 8)], OLIVE)
        draw.rectangle([mx - 4, my - 6, mx + 4, my + 10], fill=GOLD_DIM)
        # star
        draw.regular_polygon((mx, my - 8, 6), 5, rotation=0, fill=FLAME_Y)

    missile(x + w // 2 - 46, y + h // 2 + 8, 1.0)
    missile(x + w // 2 + 8, y + h // 2 - 6, 0.82)
    missile(x + w // 2 + 54, y + h // 2 + 14, 0.7)
    # ground parade line
    draw.rectangle([x + 16, y + h - 22, x + w - 16, y + h - 14], fill=KHAKI)


def icon_starmind(draw, x, y, w, h):
    cx = x + w // 2
    cy = y + h // 2 + 6
    draw.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=EARTH, outline=SKY, width=3)
    draw.ellipse([cx - 18, cy - 20, cx + 22, cy + 8], fill=(56, 120, 96))
    draw.arc([cx - 36, cy - 12, cx + 36, cy + 28], 200, 340, fill=(180, 210, 230), width=2)
    # orbital ring
    draw.ellipse([cx - 78, cy - 28, cx + 78, cy + 28], outline=GOLD_DIM, width=2)
    draw.ellipse([cx - 58, cy - 58, cx + 58, cy + 58], outline=(80, 110, 160), width=1)
    sats = [
        (cx - 78, cy - 4),
        (cx + 78, cy + 2),
        (cx - 40, cy - 54),
        (cx + 36, cy - 56),
        (cx - 22, cy + 56),
        (cx + 48, cy + 50),
        (cx, cy - 70),
        (cx + 64, cy - 24),
        (cx - 64, cy + 26),
    ]
    for sx, sy in sats:
        draw.rectangle([sx - 5, sy - 3, sx + 5, sy + 3], fill=SAT, outline=WHITE)
        draw.line([(sx - 9, sy), (sx + 9, sy)], fill=GOLD, width=1)
    # constellation ticks
    for sx, sy in sats[:6]:
        draw.line([(cx, cy), (sx, sy)], fill=(90, 120, 170), width=1)


def icon_pact(draw, x, y, w, h):
    cx = x + w // 2
    cy = y + h // 2
    # two shield shapes
    left = [
        (cx - 78, cy - 40),
        (cx - 18, cy - 40),
        (cx - 18, cy + 8),
        (cx - 48, cy + 48),
        (cx - 78, cy + 8),
    ]
    right = [
        (cx + 18, cy - 40),
        (cx + 78, cy - 40),
        (cx + 78, cy + 8),
        (cx + 48, cy + 48),
        (cx + 18, cy + 8),
    ]
    poly(draw, left, TEAL, INK)
    poly(draw, right, (48, 88, 148), INK)
    # stars / southern cross-ish dots on left, stripes on right
    draw.regular_polygon((cx - 48, cy - 12, 9), 5, rotation=0, fill=GOLD)
    draw.ellipse([cx - 58, cy + 8, cx - 50, cy + 16], fill=WHITE)
    draw.ellipse([cx - 42, cy + 14, cx - 36, cy + 20], fill=WHITE)
    draw.ellipse([cx - 46, cy + 2, cx - 42, cy + 6], fill=WHITE)
    for i, yy in enumerate((cy - 28, cy - 16, cy - 4)):
        color = WHITE if i != 1 else CRIMSON
        draw.rectangle([cx + 28, yy, cx + 68, yy + 8], fill=color)
    # handshake bar
    rounded(draw, [cx - 34, cy - 8, cx + 34, cy + 16], 8, CREAM_2, GOLD, 2)
    draw.line([(cx, cy - 6), (cx, cy + 14)], fill=GOLD_DIM, width=2)


def icon_case(draw, x, y, w, h):
    cx = x + w // 2
    cy = y + h // 2
    # document
    rounded(draw, [cx - 70, cy - 48, cx + 10, cy + 50], 4, PARCH, INK, 2)
    for i, yy in enumerate(range(cy - 28, cy + 36, 12)):
        x2 = cx - 8 if i != 2 else cx - 22
        draw.line([(cx - 58, yy), (x2, yy)], fill=INK_SOFT, width=2)
    draw.rectangle([cx - 58, cy - 40, cx - 10, cy - 32], fill=LAW)
    # gavel
    gx, gy = cx + 28, cy + 6
    draw.polygon(
        [(gx - 8, gy - 36), (gx + 36, gy - 18), (gx + 30, gy - 4), (gx - 14, gy - 22)],
        fill=(92, 62, 36),
        outline=INK,
    )
    draw.rectangle([gx + 8, gy - 8, gx + 22, gy + 42], fill=(120, 86, 50), outline=INK)
    draw.ellipse([gx + 4, gy + 38, gx + 26, gy + 52], fill=(72, 50, 32))
    # dropped stamp on the document
    fnt = font(FONT_BOLD, 11)
    sw, sh = measure(draw, "DROPPED", fnt)
    sx = cx - 54
    sy = cy + 20
    draw.ellipse([sx - 8, sy - 6, sx + sw + 8, sy + sh + 6], outline=CRIMSON, width=3)
    draw.text((sx, sy), "DROPPED", font=fnt, fill=CRIMSON)


ICONS = {
    "tanker": icon_tanker,
    "parade": icon_parade,
    "nukes": icon_nukes,
    "starmind": icon_starmind,
    "pact": icon_pact,
    "case": icon_case,
}


def draw_header(draw):
    draw.rectangle([0, 0, W, 128], fill=CRIMSON)
    draw.rectangle([0, 128, W, 136], fill=CRIMSON_DARK)
    draw.line([(0, 128), (W, 128)], fill=GOLD, width=2)
    date_fnt = font(FONT_BOLD, 18)
    title_fnt = font(FONT_BOLD, 36)
    draw_spaced(draw, "26 NOV 2026", W // 2, 18, date_fnt, GOLD, 6, True)
    # gold rules beside the date
    dw, _ = measure(draw, "26 NOV 2026", date_fnt)
    extra = 6 * 9
    half = (dw + extra) // 2
    draw.line([(40, 30), (W // 2 - half - 18, 30)], fill=GOLD, width=2)
    draw.line([(W // 2 + half + 18, 30), (W - 40, 30)], fill=GOLD, width=2)
    tw, th = measure(draw, "WORLD NEWS IN ONE IMAGE", title_fnt)
    draw.text(
        ((W - tw) // 2, 58),
        "WORLD NEWS IN ONE IMAGE",
        font=title_fnt,
        fill=WHITE,
    )
    draw.line([(80, 112), (W - 80, 112)], fill=GOLD_DIM, width=1)


def draw_panel(draw, box, story, index):
    x0, y0, x1, y1 = box
    rounded(draw, box, 14, CREAM, GOLD_DIM, 2)
    # accent bar
    draw.rectangle([x0 + 2, y0 + 2, x1 - 2, y0 + 10], fill=story["bar"])
    pad = 16
    inner_w = x1 - x0 - pad * 2
    tx = x0 + pad
    ty = y0 + 18
    num_fnt = font(FONT_BOLD, 12)
    num = "{:02d}".format(index + 1)
    draw.text((tx, ty + 4), num, font=num_fnt, fill=story["bar"])
    nw, _ = measure(draw, num, num_fnt)
    title_fnt = fit_size(
        draw, story["title"], FONT_BOLD, 17, 12, inner_w - nw - 12
    )
    title_x = tx + nw + 10
    tw, th = measure(draw, story["title"], title_fnt)
    # if still too wide, wrap to two lines
    if tw > inner_w - nw - 12:
        lines = wrap_text(draw, story["title"], title_fnt, inner_w - nw - 12)
        for i, line in enumerate(lines[:2]):
            draw.text((title_x, ty + i * (th + 2)), line, font=title_fnt, fill=INK)
        title_bottom = ty + min(len(lines), 2) * (th + 2) + 4
    else:
        draw.text((title_x, ty + 2), story["title"], font=title_fnt, fill=INK)
        title_bottom = ty + th + 10
    draw.line([(tx, title_bottom), (x1 - pad, title_bottom)], fill=GOLD_DIM, width=1)

    body_fnt = font(FONT_REG, 13)
    body_lines = wrap_text(draw, story["body"], body_fnt, inner_w)
    body_lines = body_lines[:3]
    _, bh = measure(draw, "Ag", body_fnt)
    line_h = bh + 4
    body_block = len(body_lines) * line_h
    body_top = y1 - pad - body_block
    icon_top = title_bottom + 8
    icon_bot = body_top - 6
    if icon_bot > icon_top + 40:
        ICONS[story["icon"]](draw, x0 + pad, icon_top, inner_w, icon_bot - icon_top)
    for i, line in enumerate(body_lines):
        draw.text((tx, body_top + i * line_h), line, font=body_fnt, fill=INK_SOFT)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)
    draw_header(draw)
    # subtle inner field
    draw.rectangle([0, 136, W, H], fill=NAVY_2)
    draw.rectangle([0, 136, W, 140], fill=GOLD)

    margin = 20
    grid_top = 154
    grid_bot = H - 20
    gutter = 14
    cols, rows = 2, 3
    grid_w = W - margin * 2
    grid_h = grid_bot - grid_top
    pw = (grid_w - gutter) // cols
    ph = (grid_h - gutter * (rows - 1)) // rows
    # center leftover pixels
    used_w = pw * cols + gutter
    used_h = ph * rows + gutter * (rows - 1)
    ox = margin + (grid_w - used_w) // 2
    oy = grid_top + (grid_h - used_h) // 2

    for i, story in enumerate(STORIES):
        row = i // cols
        col = i % cols
        x0 = ox + col * (pw + gutter)
        y0 = oy + row * (ph + gutter)
        draw_panel(draw, [x0, y0, x0 + pw, y0 + ph], story, i)

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), OUT_NAME)
    img.save(out_path, format="PNG", optimize=True, compress_level=9)


if __name__ == "__main__":
    main()
