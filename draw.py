#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed palette, fixed fonts, fixed layout, no timestamps,
no randomness. Run: python3 draw.py  -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

PAPER = (245, 240, 230)
INK = (26, 26, 26)
ACCENT = (140, 30, 30)
MUTED = (90, 84, 74)
PANEL_BG = (252, 249, 242)
RULE = (120, 110, 96)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s):
    """Simple shape icon inside a s x s box at (x, y)."""
    if kind == "justice":
        # Scales of justice: post, beam, two pans.
        d.line([(x + s // 2, y + 6), (x + s // 2, y + s - 8)], fill=INK, width=4)
        d.line([(x + 6, y + 12), (x + s - 6, y + 12)], fill=INK, width=4)
        for cx in (x + 12, x + s - 12):
            d.line([(cx, y + 12), (cx, y + 26)], fill=INK, width=3)
            d.polygon([(cx - 12, y + 26), (cx + 12, y + 26), (cx, y + 40)],
                      outline=INK, width=3)
        d.line([(x + s // 2 - 14, y + s - 6), (x + s // 2 + 14, y + s - 6)],
               fill=INK, width=4)
    elif kind == "mine":
        # Mountain with ore dots and a pick.
        d.polygon([(x + 4, y + s - 6), (x + s // 2, y + 6), (x + s - 4, y + s - 6)],
                  outline=INK, width=3)
        d.polygon([(x + s // 2 - 8, y + 26), (x + s // 2 + 8, y + 26),
                   (x + s // 2, y + 40)], fill=ACCENT)
        for cx, cy in ((x + 16, y + s - 16), (x + s - 18, y + s - 18),
                       (x + s // 2, y + s - 12)):
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=INK)
    elif kind == "target":
        # Crosshair / strike marker.
        d.ellipse([x + 6, y + 6, x + s - 6, y + s - 6], outline=INK, width=4)
        d.ellipse([x + s // 2 - 8, y + s // 2 - 8, x + s // 2 + 8, y + s // 2 + 8],
                  fill=ACCENT)
        d.line([(x + s // 2, y), (x + s // 2, y + 10)], fill=INK, width=3)
        d.line([(x + s // 2, y + s - 10), (x + s // 2, y + s)], fill=INK, width=3)
        d.line([(x, y + s // 2), (x + 10, y + s // 2)], fill=INK, width=3)
        d.line([(x + s - 10, y + s // 2), (x + s, y + s // 2)], fill=INK, width=3)
    elif kind == "flame":
        # Flame over a tunnel arch.
        d.arc([x + 6, y + s - 26, x + s - 6, y + s + 6], 180, 360, fill=INK, width=4)
        d.polygon([(x + s // 2, y + 4), (x + s - 12, y + 26), (x + s // 2 + 8, y + 30),
                   (x + s // 2 + 2, y + 44), (x + s // 2 - 10, y + 30),
                   (x + 12, y + 26)], fill=ACCENT)
        d.ellipse([x + s // 2 - 4, y + 30, x + s // 2 + 4, y + 38], fill=(230, 150, 40))
    elif kind == "lock":
        # Padlock with a keyhole.
        d.rounded_rectangle([x + 8, y + 22, x + s - 8, y + s - 6], radius=4,
                            outline=INK, width=4)
        d.arc([x + 16, y + 6, x + s - 16, y + 34], 180, 360, fill=INK, width=4)
        d.ellipse([x + s // 2 - 5, y + 32, x + s // 2 + 5, y + 42], fill=ACCENT)
        d.line([(x + s // 2, y + 40), (x + s // 2, y + s - 14)], fill=ACCENT, width=4)
    elif kind == "phone_ban":
        # Phone handset inside a prohibition circle.
        d.rounded_rectangle([x + 16, y + 4, x + s - 16, y + s - 4], radius=6,
                            outline=INK, width=3)
        d.line([(x + s // 2 - 8, y + 10), (x + s // 2 + 8, y + 10)], fill=INK, width=3)
        d.ellipse([x + s // 2 - 12, y + 18, x + s // 2 - 4, y + 26], fill=INK)
        d.ellipse([x + s // 2 + 4, y + 18, x + s // 2 + 12, y + 26], fill=INK)
        d.arc([x + s // 2 - 14, y + 28, x + s // 2 + 14, y + 44], 0, 180,
              fill=INK, width=3)
        d.ellipse([x + 2, y + 2, x + s - 2, y + s - 2], outline=ACCENT, width=5)
        d.line([(x + 8, y + s - 8), (x + s - 8, y + 8)], fill=ACCENT, width=5)


PANELS = [
    ("UNITED STATES", "justice",
     "U.S. military executes Fort Hood gunman",
     "Former Army Maj. Nidal Hasan is put to death by firing squad at Fort "
     "Hood, Texas, for the 2009 shooting \u2014 the first U.S. military "
     "execution since 1961."),
    ("PAKISTAN", "mine",
     "Eight hostages killed at Reko Diq mine",
     "Gunmen attack the copper-and-gold mining site in Balochistan; eight "
     "hostages are killed, including Australian and South African nationals."),
    ("GAZA / MIDDLE EAST", "target",
     "Israel says it killed Hamas military chief",
     "Israel announces its forces have killed the military chief of Hamas "
     "in Gaza, in the latest strike on the group\u2019s leadership."),
    ("CHINA", "flame",
     "Tunnel blaze kills 26 in Fujian",
     "A fire in an expressway tunnel in Fujian province kills 26 people, "
     "in one of China\u2019s deadliest road tunnel disasters."),
    ("TECHNOLOGY", "lock",
     "AI models find cracks in web encryption",
     "OpenAI and Anthropic warn their unreleased AI models independently "
     "found flaws in the mathematical foundations of internet encryption."),
    ("AUSTRALIA", "phone_ban",
     "Under-16 social media ban begins",
     "Australia\u2019s ban on social media for under-16s takes effect, "
     "affecting about 1.5 million accounts."),
]

W, H = 1024, 1024
MARGIN = 28


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- Masthead ---
    f_mast = font(SERIF_B, 44)
    f_sub = font(SERIF_B, 30)
    d.text((W // 2, 52), "SUNDAY 6 DECEMBER 2026", font=f_mast, fill=INK,
           anchor="ma")
    d.text((W // 2, 108), "/ WORLD NEWS IN ONE IMAGE", font=f_sub, fill=ACCENT,
           anchor="ma")
    d.line([(MARGIN, 152), (W - MARGIN, 152)], fill=INK, width=4)
    d.line([(MARGIN, 160), (W - MARGIN, 160)], fill=INK, width=1)
    f_date = font(SANS, 18)
    d.text((MARGIN, 168), "SIX STORIES  \u00b7  ONE DAY  \u00b7  SIX PANELS",
           font=f_date, fill=MUTED)
    d.text((W - MARGIN, 168), "6 DECEMBER 2026", font=f_date, fill=MUTED,
           anchor="ra")

    # --- Grid: 2 cols x 3 rows ---
    grid_top, grid_bottom = 202, 984
    gap = 14
    pw = (W - 2 * MARGIN - gap) // 2
    ph = (grid_bottom - grid_top - 2 * gap) // 3
    f_kick = font(SANS_B, 17)
    f_head = font(SERIF_B, 24)
    f_body = font(SANS, 18)

    for i, (kicker, icon, headline, body) in enumerate(PANELS):
        col, row = i % 2, i // 2
        x0 = MARGIN + col * (pw + gap)
        y0 = grid_top + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rectangle([x0, y0, x1, y1], fill=PANEL_BG, outline=RULE, width=2)
        px, py = x0 + 16, y0 + 14
        inner_w = pw - 32

        # Kicker + icon
        d.text((px, py), kicker, font=f_kick, fill=ACCENT)
        draw_icon(d, icon, x1 - 16 - 52, y0 + 10, 52)

        # Headline (max 2 lines); leave room for the icon at top right.
        hy = y0 + 46
        for j, line in enumerate(wrap(d, headline, f_head, inner_w - 64)[:2]):
            d.text((px, hy + j * 29), line, font=f_head, fill=INK)
        d.line([(px, y0 + 112), (x1 - 16, y0 + 112)], fill=RULE, width=1)

        # Body (max 4 lines)
        by = y0 + 122
        for j, line in enumerate(wrap(d, body, f_body, inner_w)[:4]):
            d.text((px, by + j * 24), line, font=f_body, fill=INK)

    # --- Footer ---
    d.line([(MARGIN, 996), (W - MARGIN, 996)], fill=RULE, width=1)
    d.text((W // 2, 1002), "WORLD NEWS IN ONE IMAGE  \u00b7  6 DECEMBER 2026",
           font=font(SANS, 14), fill=MUTED, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
