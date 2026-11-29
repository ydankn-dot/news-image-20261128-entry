#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Build script only: run once locally to produce entry.png. The submitted
program (main.py) just copies entry.png, so the graded run is stdlib-only
and byte-deterministic.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 24)
RED = (178, 34, 34)
NAVY = (23, 42, 68)
NAVY_LT = (38, 62, 96)
GOLD = (198, 145, 38)
GREY = (90, 86, 78)
LINE = (180, 172, 156)
CARD = (255, 255, 255)
TEAL = (18, 110, 105)
PURPLE = (94, 60, 128)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def icon(draw, kind, cx, cy, r, color):
    """Small geometric pictogram inside a coloured disc."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    s = r * 0.55
    if kind == "blast":  # starburst
        pts = []
        import math
        for i in range(12):
            ang = i * math.pi / 6
            rad = s if i % 2 == 0 else s * 0.45
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(pts, fill=(255, 255, 255))
    elif kind == "drone":  # quadcopter
        draw.line([cx - s, cy, cx + s, cy], fill=(255, 255, 255), width=4)
        draw.line([cx, cy - s * 0.7, cx, cy + s * 0.7], fill=(255, 255, 255), width=4)
        for dx, dy in [(-s, 0), (s, 0), (0, -s * 0.7), (0, s * 0.7)]:
            draw.ellipse([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6],
                         outline=(255, 255, 255), width=3)
        draw.rectangle([cx - 9, cy - 7, cx + 9, cy + 7], fill=(255, 255, 255))
    elif kind == "ship":  # hull + mast
        draw.polygon([(cx - s, cy + 2), (cx + s, cy + 2), (cx + s * 0.6, cy + s * 0.7),
                      (cx - s * 0.6, cy + s * 0.7)], fill=(255, 255, 255))
        draw.line([cx, cy - s, cx, cy + 2], fill=(255, 255, 255), width=4)
        draw.polygon([(cx, cy - s), (cx + s * 0.6, cy - s * 0.45), (cx, cy - s * 0.35)],
                     fill=(255, 255, 255))
    elif kind == "vote":  # ballot box + tick
        draw.rectangle([cx - s, cy - s * 0.3, cx + s, cy + s * 0.7],
                       outline=(255, 255, 255), width=4)
        draw.line([cx - s * 0.4, cy + s * 0.2, cx - s * 0.05, cy + s * 0.55,
                   cx + s * 0.6, cy - s * 0.5], fill=(255, 255, 255), width=5)
    elif kind == "gavel":  # scales of justice
        draw.line([cx, cy - s, cx, cy + s * 0.7], fill=(255, 255, 255), width=4)
        draw.line([cx - s, cy - s * 0.6, cx + s, cy - s * 0.6],
                  fill=(255, 255, 255), width=4)
        for dx in (-s, s):
            draw.line([cx + dx, cy - s * 0.6, cx + dx, cy - s * 0.1],
                      fill=(255, 255, 255), width=3)
            draw.polygon([(cx + dx - 12, cy - s * 0.1), (cx + dx + 12, cy - s * 0.1),
                          (cx + dx, cy + s * 0.35)], outline=(255, 255, 255), width=3)
    elif kind == "cross":  # medical cross
        draw.rectangle([cx - 7, cy - s, cx + 7, cy + s], fill=(255, 255, 255))
        draw.rectangle([cx - s, cy - 7, cx + s, cy + 7], fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((512, 18), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
           fill=(255, 255, 255), anchor="ma")
    d.text((512, 88), "SATURDAY  28  NOVEMBER  2026", font=font(SANS_B, 30),
           fill=(255, 205, 90), anchor="ma")
    d.line([28, 148, 996, 148], fill=GOLD, width=4)

    # ---------- lead story ----------
    lx, ly, lw, lh = 28, 164, 968, 252
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=10, fill=(255, 255, 255),
                        outline=LINE, width=2)
    d.rounded_rectangle([lx, ly, lx + lw, ly + 34], radius=10, fill=RED)
    d.rectangle([lx, ly + 20, lx + lw, ly + 34], fill=RED)
    d.text((lx + 16, ly + 6), "LEAD STORY  ·  KUNAR, AFGHANISTAN",
           font=font(SANS_B, 20), fill=(255, 255, 255))
    # big number block on the right
    d.rectangle([lx + 700, ly + 34, lx + lw, ly + lh], fill=(253, 238, 226))
    d.text((lx + 834, ly + 58), "7", font=font(SERIF_B, 110), fill=RED, anchor="ma")
    d.text((lx + 834, ly + 178), "pupils killed", font=font(SANS_B, 24),
           fill=INK, anchor="ma")
    d.text((lx + 834, ly + 210), "about 100 hurt", font=font(SANS, 22),
           fill=GREY, anchor="ma")
    d.line([lx + 700, ly + 34, lx + 700, ly + lh], fill=LINE, width=2)
    # lead headline + body
    hx, hw = lx + 16, 668
    d.text((hx, ly + 46), "Blast beside Afghan school", font=font(SERIF_B, 40), fill=INK)
    d.text((hx, ly + 96), "kills seven children", font=font(SERIF_B, 40), fill=INK)
    body = ("An explosion at a depot storing mining explosives beside "
            "a middle school in Asadabad killed seven students on "
            "Saturday morning and injured nearly 100 people. "
            "Officials blame negligence.")
    lines = wrap(d, body, font(SANS, 20), hw)
    draw_lines(d, lines, hx, ly + 150, font(SANS, 20), (52, 52, 52), 26)

    # ---------- story cards: 2 cols x 3 rows ----------
    cards = [
        ("UKRAINE", "Record drone night over Russia", RED,
         "Russia claims a record 1,246 Ukrainian drones downed "
         "overnight; Kyiv offers a Black Sea ceasefire.", "drone"),
        ("LIBYA FALLOUT", "Zelensky: Benghazi strike was ours alone", NAVY,
         "Kyiv admits sinking the Russian warship Merkury in Libya "
         "without telling its allies. Italy warns Kyiv.", "ship"),
        ("TAIWAN", "Taiwan votes as China sends warplanes", TEAL,
         "Local elections and a nuclear referendum, as Beijing "
         "sends 33 warplanes and eight warships around Taiwan.",
         "vote"),
        ("AUSTRALIA", "Victoria turns after 12 years", PURPLE,
         "Labor loses in a landslide; Liberal Jess Wilson is set "
         "to be Victoria's first elected female premier.", "vote"),
        ("KENYA", "Cult leader guilty of 123 deaths", (122, 74, 18),
         "Preacher Paul Mackenzie is convicted over the deaths "
         "of 123 followers he told to fast to death in Shakahola.",
         "gavel"),
        ("GAZA", "Strike kills two MSF staff", (150, 30, 30),
         "Israel's army acknowledges a Gaza City strike that "
         "killed two guards of Doctors Without Borders.", "cross"),
    ]
    gx, gy = 28, 428
    cw, ch, gap = 478, 166, 10
    for i, (tag, head, color, body, kind) in enumerate(cards):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=8, fill=CARD,
                            outline=LINE, width=2)
        d.rectangle([cx, cy, cx + 8, cy + ch], fill=color)
        icon(d, kind, cx + 42, cy + 34, 22, color)
        d.text((cx + 72, cy + 21), tag, font=font(SANS_B, 17), fill=color)
        hl = wrap(d, head, font(SERIF_B, 24), cw - 92)
        y = draw_lines(d, hl, cx + 16, cy + 56, font(SERIF_B, 24), INK, 28)
        bl = wrap(d, body, font(SANS, 16), cw - 32)
        draw_lines(d, bl[:2], cx + 16, y + 4, font(SANS, 16), (52, 52, 52), 20)

    # ---------- bottom strip ----------
    by = 428 + 3 * ch + 2 * gap + 8  # 950
    d.rectangle([28, by, 996, by + 40], fill=NAVY)
    d.text((512, by + 6), "ALSO TODAY  ·  Spain votes Sunday in a snap election as the right leads the polls",
           font=font(SANS_B, 20), fill=(255, 255, 255), anchor="ma")
    d.text((512, by + 46), "Markets rebound on Black Friday:  S&P 500 +1.6%  ·  Brent crude $90.84  ·  Sources: Reuters, AP, AFP",
           font=font(SANS, 16), fill=GREY, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
