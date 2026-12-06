#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Every fact on the page was verified against a named source on 6 Dec 2026
(Reuters, Al Jazeera, NPR, CNN, Kyodo). The script draws flat pictograms
with PIL ImageDraw only; no photo or outside artwork is used.
Run: python3 make_image.py  -> writes entry.png next to this file.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
RED = (179, 35, 27)
GREY = (90, 86, 76)
RULE = (26, 26, 26)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting `width` px."""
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


def draw_text_block(draw, x, y, text, fnt, color, width, leading):
    lines = wrap(draw, text, fnt, width)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def panel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)


# ---------------------------------------------------------------- pictograms
def art_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 176))
    d.ellipse([x + w - 52, y + 10, x + w - 12, y + 50], fill=(240, 180, 60))
    d.polygon([(x, y + h), (x + w * 0.32, y + h * 0.25), (x + w * 0.62, y + h)],
              fill=(150, 104, 58))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.78, y + h * 0.15),
               (x + w, y + h)], fill=(120, 80, 44))
    # mine headframe
    bx, by = x + w * 0.52, y + h * 0.42
    d.line([(bx, by + 78), (bx + 26, by), (bx + 52, by + 78)], fill=INK, width=5)
    d.line([(bx + 8, by + 40), (bx + 44, by + 40)], fill=INK, width=4)
    d.line([(bx + 26, by), (bx + 26, by - 22)], fill=INK, width=4)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(96, 64, 36))


def art_city_smoke(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 210, 196))
    base = y + h
    for i, (bx, bw, bh) in enumerate([(0, 52, 96), (58, 44, 130), (108, 58, 88),
                                     (172, 46, 118), (224, 52, 80), (282, 44, 104)]):
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(74, 72, 66))
        for wy in range(base - bh + 12, base - 8, 22):
            d.rectangle([x + bx + 8, wy, x + bx + bw - 8, wy + 8], fill=(214, 210, 196))
    for cx, cy, r in [(90, 34, 20), (118, 20, 24), (150, 36, 18)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(140, 134, 122))
    d.polygon([(x + 200, y + 66), (x + 214, y + 30), (x + 228, y + 66)],
              fill=(179, 35, 27))


def art_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 214, 196))
    d.polygon([(x + 30, y + 26), (x + w // 2, y + 4), (x + w - 30, y + 26)],
              fill=(52, 74, 52))
    for i in range(5):
        cx = x + 42 + i * 56
        d.rectangle([cx, y + 34, cx + 18, y + h - 18], fill=(52, 74, 52))
    d.rectangle([x + 24, y + h - 18, x + w - 24, y + h - 8], fill=(52, 74, 52))
    d.text((x + w - 92, y + h - 62), "1.5%", font=font(SANS_B, 34), fill=RED)


def art_flag(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 206, 196))
    fx, fy, fw, fh = x + 26, y + 18, w - 52, h - 36
    for i in range(7):
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7],
                    fill=(178, 34, 52) if i % 2 == 0 else (246, 241, 229))
    d.rectangle([fx, fy, fx + fw * 0.42, fy + fh * 4 // 7], fill=(42, 56, 102))
    for sx in range(3):
        for sy in range(3):
            d.ellipse([fx + 10 + sx * 34, fy + 8 + sy * 20,
                       fx + 18 + sx * 34, fy + 16 + sy * 20], fill=(246, 241, 229))


def art_crowd(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 196))
    cols = [(52, 74, 52), (120, 60, 60), (60, 80, 110), (150, 120, 60)]
    for i in range(9):
        cx = x + 30 + i * 34
        c = cols[i % 4]
        d.ellipse([cx - 11, y + h - 78, cx + 11, y + h - 56], fill=(210, 170, 140))
        d.pieslice([cx - 22, y + h - 58, cx + 22, y + h - 6], 180, 360, fill=c)
    d.rectangle([x + w - 78, y + 12, x + w - 70, y + h - 40], fill=(120, 90, 60))
    d.polygon([(x + w - 70, y + 12), (x + w - 26, y + 26), (x + w - 70, y + 42)],
              fill=(200, 40, 40))


# ------------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # Masthead
    d.text((W // 2, 22), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 56),
           fill=INK, anchor="ma")
    d.text((W // 2, 88), "SUNDAY, 6 DECEMBER 2026  •  ONE DAY, ONE PAGE",
           font=font(SANS_B, 21), fill=RED, anchor="ma")
    d.line([(M, 122), (W - M, 122)], fill=RULE, width=3)

    # ---- Lead story: Pakistan
    ly, lh = 136, 238
    panel(d, M, ly, W - 2 * M, lh)
    ax, ay, aw, ah = W - M - 330, ly + 14, 316, lh - 28
    art_mine(d, ax, ay, aw, ah)
    tx = M + 16
    d.text((tx, ly + 12), "PAKISTAN  •  LEAD", font=font(SANS_B, 19), fill=RED)
    y = draw_text_block(d, tx, ly + 38,
                        "Eight killed at Reko Diq mine — Barrick halts work",
                        font(SERIF_B, 34), INK, 600, 40)
    draw_text_block(d, tx, y + 6,
                    "Militants took hostages at the copper-gold mine in "
                    "Balochistan; eight were killed, including one "
                    "Australian and two South Africans. Barrick halted all "
                    "work; the Balochistan Liberation Front claimed the "
                    "attack.",
                    font(SERIF, 20), INK, 600, 27)

    # ---- Two-column story rows
    def story(x, y, w, h, kicker, head, body, art):
        panel(d, x, y, w, h)
        art(d, x + 10, y + 10, w - 20, 78)
        d.text((x + 14, y + 96), kicker, font=font(SANS_B, 17), fill=RED)
        yy = draw_text_block(d, x + 14, y + 118, head, font(SERIF_B, 25),
                             INK, w - 28, 28)
        draw_text_block(d, x + 14, yy + 4, body, font(SERIF, 17), INK,
                        w - 28, 21)

    row2, rh = 388, 222
    colw = (W - 2 * M - 16) // 2
    story(M, row2, colw, rh, "SOMALIA",
          "Fighting erupts in Baidoa",
          "Heavy fighting broke out in the southern city on Sunday, "
          "with conflicting accounts of who held parts of it.",
          art_city_smoke)
    story(M + colw + 16, row2, colw, rh, "JAPAN  •  ECONOMY",
          "Bank of Japan to lift rate to 1.5%",
          "The Bank of Japan told the government it plans to raise its "
          "policy rate from 1.25% next week.",
          art_bank)

    row3 = 624
    story(M, row3, colw, rh, "UNITED STATES",
          "Fort Hood gunman executed",
          "Nidal Hasan was pronounced dead at 1:17 p.m. on Saturday — "
          "the first US military execution in 65 years.", art_flag)
    story(M + colw + 16, row3, colw, rh, "LEBANON",
          "Protests turn violent in Beirut",
          "Hezbollah supporters clashed with security forces; "
          "President Aoun urged calm on Sunday.", art_crowd)

    # ---- Bottom strip: three briefs
    by, bh = 858, 104
    bw = (W - 2 * M - 32) // 3
    briefs = [
        ("GAZA", "Israel says it killed Hamas commander Nafez Sabih in a "
         "Gaza City strike; at least four people were killed."),
        ("FLOODS", "Floods hit the Azores and Ecuador: at least five hurt "
         "on São Miguel; one dead, three missing in Ecuador."),
        ("SPORT", "Canada beat Jamaica 3–1 to win the CONCACAF women's "
         "title; the US took third, 3–1 over Mexico."),
    ]
    for i, (kick, txt) in enumerate(briefs):
        bx = M + i * (bw + 16)
        if i:
            d.line([(bx - 8, by + 4), (bx - 8, by + bh - 4)], fill=GREY, width=1)
        d.text((bx, by), kick, font=font(SANS_B, 17), fill=RED)
        draw_text_block(d, bx, by + 26, txt, font(SERIF, 18), INK, bw, 23)

    d.line([(M, 974), (W - M, 974)], fill=RULE, width=2)
    d.text((W // 2, 980),
           "Sources: Reuters  •  Al Jazeera  •  NPR  •  CNN  •  Kyodo  —  6 December 2026",
           font=font(SANS, 16), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
