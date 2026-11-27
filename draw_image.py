#!/usr/bin/env python3
"""Draw the news-image-20261127 broadsheet: one day of world news, 27 Nov 2026.

Layout (1024 x 823): masthead, one full-width lead story, a row of two
stories, a row of three stories, and a footer. Every panel carries a
kicker, a headline, a short summary and its source. Small geometric
illustrations are drawn with PIL shapes only - no photographs.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 823
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (164, 30, 34)
RULE = (120, 110, 95)
PANEL = (255, 253, 247)
PANEL_ALT = (240, 233, 217)
GREY = (90, 86, 78)

FONT_DIR = "/usr/share/fonts/truetype/noto"
DEJAVU = "/usr/share/fonts/truetype/dejavu"


def font(path, size):
    return ImageFont.truetype(path, size)


SERIF_B = os.path.join(FONT_DIR, "NotoSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "NotoSerif-Regular.ttf")
SANS = os.path.join(FONT_DIR, "NotoSans-Regular.ttf")
SANS_B = os.path.join(FONT_DIR, "NotoSans-Bold.ttf")

F_MAST = font(SERIF_B, 58)
F_DATE = font(SANS_B, 17)
F_KICK = font(SANS_B, 13)
F_LEAD_HEAD = font(SERIF_B, 31)
F_HEAD = font(SERIF_B, 21)
F_HEAD_SM = font(SERIF_B, 18)
F_BODY = font(SANS, 14)
F_BODY_SM = font(SANS, 13)
F_SRC = font(SANS_B, 11)
F_FOOT = font(SANS, 12)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_kicker(draw, x, y, text, color=RED):
    draw.rectangle([x, y, x + 6, y + 15], fill=color)
    draw.text((x + 12, y - 1), text, font=F_KICK, fill=color)


def draw_source(draw, x, y, text):
    draw.text((x, y), "SOURCE: " + text, font=F_SRC, fill=GREY)


# ---------------------------------------------------------------- icons
def icon_refinery(draw, x, y, w, h):
    """Refinery silhouette with a flame, on a dusk-orange block."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 122, 62))
    draw.rectangle([x, y + h - 46, x + w, y + h], fill=(58, 44, 34))
    # towers
    draw.rectangle([x + 18, y + h - 96, x + 34, y + h - 46], fill=(58, 44, 34))
    draw.rectangle([x + 44, y + h - 78, x + 58, y + h - 46], fill=(58, 44, 34))
    draw.rectangle([x + 68, y + h - 110, x + 76, y + h - 46], fill=(58, 44, 34))
    draw.rectangle([x + 84, y + h - 70, x + 120, y + h - 46], fill=(58, 44, 34))
    # flame on the tall stack - layered, with a glow, base on the stack top
    fx, fbase = x + 72, y + h - 110
    draw.ellipse([fx - 13, fbase - 30, fx + 13, fbase - 4], fill=(255, 190, 80))
    draw.polygon([(fx, fbase - 26), (fx - 11, fbase), (fx + 11, fbase)],
                 fill=(255, 214, 90))
    draw.polygon([(fx, fbase - 18), (fx - 6, fbase), (fx + 6, fbase)],
                 fill=(255, 120, 40))
    # smaller flame on the second stack, base on its top
    fx2, fbase2 = x + 51, y + h - 78
    draw.polygon([(fx2, fbase2 - 16), (fx2 - 7, fbase2), (fx2 + 7, fbase2)],
                 fill=(255, 214, 90))
    draw.polygon([(fx2, fbase2 - 10), (fx2 - 4, fbase2), (fx2 + 4, fbase2)],
                 fill=(255, 120, 40))
    # windows on the low block
    for wx in range(x + 90, x + 116, 10):
        draw.rectangle([wx, y + h - 64, wx + 5, y + h - 56], fill=(255, 226, 150))
    # sun
    draw.ellipse([x + w - 52, y + 14, x + w - 20, y + 46], fill=(255, 226, 150))


def icon_bars(draw, x, y, w, h):
    """Rising bar chart on a teal block."""
    draw.rectangle([x, y, x + w, y + h], fill=(46, 110, 104))
    base = y + h - 22
    heights = [26, 40, 34, 56, 48, 74, 66, 92]
    bw, gap = 16, 8
    for i, hh in enumerate(heights):
        bx = x + 14 + i * (bw + gap)
        draw.rectangle([bx, base - hh, bx + bw, base], fill=(255, 226, 150))
    draw.line([x + 10, base, x + w - 10, base], fill=(247, 242, 231), width=3)


def icon_mine(draw, x, y, w, h):
    """Mine entrance in a hillside, on a slate block."""
    draw.rectangle([x, y, x + w, y + h], fill=(72, 74, 84))
    draw.polygon([(x, y + h), (x + w, y + h), (x + w, y + 40), (x, y + 40)],
                 fill=(52, 54, 62))
    cx = x + w // 2
    draw.pieslice([cx - 42, y + 34, cx + 42, y + 118], 180, 360, fill=(24, 22, 20))
    draw.rectangle([cx - 42, y + 76, cx + 42, y + h - 8], fill=(24, 22, 20))
    # lamp glow inside the tunnel
    draw.ellipse([cx - 8, y + 88, cx + 8, y + 104], fill=(255, 214, 90))
    draw.ellipse([cx - 4, y + 92, cx + 4, y + 100], fill=(255, 240, 180))
    # timber posts
    draw.rectangle([cx - 48, y + 70, cx - 42, y + h - 8], fill=(120, 96, 66))
    draw.rectangle([cx + 42, y + 70, cx + 48, y + h - 8], fill=(120, 96, 66))


def icon_chip(draw, x, y, w, h):
    """Microchip with circuit pins, on a navy block."""
    draw.rectangle([x, y, x + w, y + h], fill=(38, 54, 96))
    cx, cy = x + w // 2, y + h // 2
    for dx in (-46, -23, 0, 23, 46):
        draw.line([cx + dx, y + 8, cx + dx, cy - 26], fill=(160, 180, 220), width=3)
        draw.line([cx + dx, cy + 26, cx + dx, y + h - 8], fill=(160, 180, 220), width=3)
    for dy in (-30, 0, 30):
        draw.line([x + 8, cy + dy, cx - 26, cy + dy], fill=(160, 180, 220), width=3)
        draw.line([cx + 26, cy + dy, x + w - 8, cy + dy], fill=(160, 180, 220), width=3)
    draw.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(22, 30, 58),
                   outline=(255, 226, 150), width=3)
    draw.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 226, 150))


def icon_bank(draw, x, y, w, h):
    """Bank columns with a percent sign, on a green block."""
    draw.rectangle([x, y, x + w, y + h], fill=(58, 110, 74))
    draw.polygon([(x + 14, y + 26), (x + w - 14, y + 26), (x + w // 2, y + 8)],
                 fill=(247, 242, 231))
    draw.rectangle([x + 16, y + 30, x + w - 16, y + 38], fill=(247, 242, 231))
    for i in range(4):
        colx = x + 24 + i * 34
        draw.rectangle([colx, y + 44, colx + 16, y + h - 30], fill=(247, 242, 231))
    draw.rectangle([x + 16, y + h - 28, x + w - 16, y + h - 18], fill=(247, 242, 231))
    draw.text((x + w - 62, y + h - 58), "%", font=font(SERIF_B, 44),
              fill=(255, 226, 150))


def icon_balloon(draw, x, y, w, h):
    """Parade balloon with confetti, on a sky block."""
    draw.rectangle([x, y, x + w, y + h], fill=(126, 170, 205))
    cx, cy = x + w // 2, y + h // 2 - 8
    draw.ellipse([cx - 46, cy - 34, cx + 46, cy + 30], fill=(230, 80, 90))
    draw.ellipse([cx - 46, cy - 34, cx + 46, cy + 30], outline=(255, 255, 255),
                 width=2)
    draw.ellipse([cx - 14, cy - 12, cx - 2, cy + 2], fill=(255, 255, 255))
    draw.ellipse([cx + 6, cy + 6, cx + 18, cy + 18], fill=(255, 255, 255))
    draw.line([cx - 10, cy + 30, cx - 4, cy + 52], fill=(90, 70, 60), width=2)
    draw.line([cx + 10, cy + 30, cx + 4, cy + 52], fill=(90, 70, 60), width=2)
    # confetti
    for px, py, col in [(x + 16, y + 18, (255, 214, 90)), (x + w - 22, y + 26, (255, 255, 255)),
                        (x + 26, y + h - 24, (230, 80, 90)), (x + w - 30, y + h - 18, (255, 214, 90)),
                        (x + w // 2 + 52, y + 16, (255, 255, 255))]:
        draw.rectangle([px, py, px + 7, py + 7], fill=col)



def icon_storm(draw, x, y, w, h):
    """Storm cloud with rain and lightning, on a slate-blue block."""
    draw.rectangle([x, y, x + w, y + h], fill=(52, 68, 92))
    draw.ellipse([x + 52, y + 34, x + 132, y + 86], fill=(226, 232, 240))
    draw.ellipse([x + 96, y + 18, x + 186, y + 78], fill=(226, 232, 240))
    draw.ellipse([x + 160, y + 38, x + 232, y + 88], fill=(226, 232, 240))
    draw.rectangle([x + 52, y + 62, x + 232, y + 88], fill=(226, 232, 240))
    draw.polygon([(x + 150, y + 88), (x + 118, y + 142), (x + 142, y + 142),
                  (x + 128, y + 178), (x + 172, y + 118), (x + 148, y + 118)],
                 fill=(255, 214, 90))
    for rx in (x + 78, x + 108, x + 198, x + 228):
        draw.line([rx, y + 104, rx - 8, y + 128], fill=(160, 190, 220), width=4)
        draw.line([rx, y + 136, rx - 8, y + 160], fill=(160, 190, 220), width=4)


def icon_ballot(draw, x, y, w, h):
    """Ballot box with a ticked ballot, on a green block."""
    draw.rectangle([x, y, x + w, y + h], fill=(58, 110, 74))
    draw.polygon([(x + 96, y + 12), (x + 176, y + 12), (x + 176, y + 78),
                  (x + 96, y + 78)], fill=(247, 242, 231))
    draw.line([x + 118, y + 66, x + 132, y + 80], fill=(164, 30, 34), width=5)
    draw.line([x + 132, y + 80, x + 158, y + 40], fill=(164, 30, 34), width=5)
    draw.rectangle([x + 56, y + 78, x + 216, y + 92], fill=(38, 74, 50))
    draw.rectangle([x + 66, y + 92, x + 206, y + 168], fill=(247, 242, 231))
    draw.rectangle([x + 66, y + 92, x + 206, y + 168], outline=(38, 74, 50), width=2)
    draw.line([x + 108, y + 140, x + 126, y + 156], fill=(164, 30, 34), width=6)
    draw.line([x + 126, y + 156, x + 166, y + 112], fill=(164, 30, 34), width=6)


def icon_shield(draw, x, y, w, h):
    """Shield with a star, on a navy block."""
    import math
    draw.rectangle([x, y, x + w, y + h], fill=(38, 54, 96))
    cx = x + w // 2
    pts = [(cx, y + 16), (cx + 62, y + 34), (cx + 62, y + 96),
           (cx, y + 158), (cx - 62, y + 96), (cx - 62, y + 34)]
    draw.polygon(pts, fill=(247, 242, 231))
    pts2 = [(cx, y + 28), (cx + 50, y + 42), (cx + 50, y + 92),
            (cx, y + 144), (cx - 50, y + 92), (cx - 50, y + 42)]
    draw.polygon(pts2, fill=(38, 54, 96))
    sx, sy, r = cx, y + 88, 26
    star = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        star.append((sx + rr * math.cos(ang), sy + rr * math.sin(ang)))
    draw.polygon(star, fill=(255, 214, 90))


def icon_volcano(draw, x, y, w, h):
    """Volcano with lava and an ash plume, on a dusk block."""
    draw.rectangle([x, y, x + w, y + h], fill=(96, 62, 58))
    draw.ellipse([x + 96, y + 8, x + 150, y + 42], fill=(200, 196, 188))
    draw.ellipse([x + 122, y + 2, x + 178, y + 34], fill=(220, 216, 208))
    draw.ellipse([x + 148, y + 12, x + 196, y + 44], fill=(200, 196, 188))
    draw.polygon([(x + 20, y + h - 12), (x + w // 2, y + 44), (x + w - 20, y + h - 12)],
                 fill=(58, 44, 40))
    draw.polygon([(x + w // 2 - 26, y + 62), (x + w // 2, y + 44),
                  (x + w // 2 + 26, y + 62), (x + w // 2 + 12, y + 74),
                  (x + w // 2, y + 64), (x + w // 2 - 12, y + 74)],
                 fill=(255, 226, 150))
    draw.line([x + w // 2 - 8, y + 70, x + w // 2 - 26, y + h - 30],
              fill=(255, 120, 40), width=6)
    draw.line([x + w // 2 + 10, y + 72, x + w // 2 + 34, y + h - 44],
              fill=(255, 120, 40), width=6)
    draw.ellipse([x + w // 2 - 34, y + h - 34, x + w // 2 - 10, y + h - 14],
                 fill=(255, 120, 40))

# ---------------------------------------------------------------- stories
STORIES = [
    dict(kicker="UNITED STATES  ·  WEATHER", icon=icon_storm,
         head="Thanksgiving storm cuts power to hundreds of thousands",
         body="A major storm batters the eastern US on Thanksgiving, "
              "flooding roads, shutting bridges and cancelling flights "
              "as hundreds of thousands of homes lose power.",
         src="NEWS WIRES"),
    dict(kicker="NEW ZEALAND  ·  ELECTION", icon=icon_ballot,
         head="Luxon one seat short as final count denies coalition a majority",
         body="New Zealand's ruling centre-right coalition wins 65 of "
              "130 seats, one short of a majority. PM Christopher Luxon "
              "must rely on the centrist Opportunity Party to govern.",
         src="REUTERS"),
    dict(kicker="AUSTRALIA  ·  SANCTIONS", icon=icon_bank,
         head="Australia sanctions two over antisemitic attacks blamed on Iran",
         body="Canberra places counterterrorism financing sanctions on "
              "two people it says carried out antisemitic attacks in "
              "Australia for Iran's Revolutionary Guard.",
         src="REUTERS"),
    dict(kicker="JAPAN  ·  DEFENCE", icon=icon_shield,
         head="Japan weighs $353 billion five-year defence plan",
         body="Tokyo considers 56.3 trillion yen in defence spending "
              "over five years from fiscal 2027, below the level the "
              "military sought, the Asahi newspaper reports.",
         src="REUTERS"),
    dict(kicker="MARKETS", icon=icon_bars,
         head="Shares steady after a bruising month as dollar eyes third gain",
         body="Asian shares end a bruising month on a steadier note as "
              "the dollar heads for a third monthly gain. Brent crude "
              "slips to $96.14 but is up 3.9% on the week.",
         src="REUTERS"),
    dict(kicker="PHILIPPINES  ·  VOLCANO", icon=icon_volcano,
         head="Mount Mayon erupts, sending ash 3,000 metres into the sky",
         body="The Philippines' most active volcano erupts on Friday, "
              "prompting warnings of a larger eruption to follow.",
         src="NEWS WIRES"),
]


def panel(draw, x, y, w, h, story, head_font, body_font, alt=False):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL_ALT if alt else PANEL,
                   outline=RULE, width=1)
    draw_kicker(draw, x + 14, y + 12, story["kicker"])
    lines = wrap(draw, story["head"], head_font, w - 28)
    ty = y + 36
    for ln in lines:
        draw.text((x + 14, ty), ln, font=head_font, fill=INK)
        ty += head_font.size + 4
    by = ty + 6
    for ln in wrap(draw, story["body"], body_font, w - 28):
        draw.text((x + 14, by), ln, font=body_font, fill=INK)
        by += body_font.size + 5
    draw_source(draw, x + 14, y + h - 24, story["src"])


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    # outer frame
    draw.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)

    # ---- masthead
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=F_MAST)
    draw.text(((W - tw) / 2, 16), title, font=F_MAST, fill=INK)
    draw.line([40, 92, W - 40, 92], fill=RED, width=3)
    date_line = "FRIDAY 27 NOVEMBER 2026"
    dw = draw.textlength(date_line, font=F_DATE)
    draw.text(((W - dw) / 2, 102), date_line, font=F_DATE, fill=RED)
    sub = "SIX STORIES  ·  ONE DAY  ·  FROM THE WORLD'S NEWS WIRES"
    sw = draw.textlength(sub, font=F_FOOT)
    draw.text(((W - sw) / 2, 128), sub, font=F_FOOT, fill=GREY)
    draw.line([40, 152, W - 40, 152], fill=INK, width=1)

    # ---- lead story: illustration left, text right
    lx, ly, lw, lh = 24, 164, 976, 216
    draw.rectangle([lx, ly, lx + lw, ly + lh], fill=PANEL, outline=RULE, width=1)
    s0 = STORIES[0]
    s0["icon"](draw, lx + 14, ly + 14, 300, lh - 28)
    tx = lx + 330
    draw_kicker(draw, tx, ly + 14, s0["kicker"])
    ty = ly + 38
    for ln in wrap(draw, s0["head"], F_LEAD_HEAD, lw - 330 - 28):
        draw.text((tx, ty), ln, font=F_LEAD_HEAD, fill=INK)
        ty += F_LEAD_HEAD.size + 5
    by = ty + 8
    for ln in wrap(draw, s0["body"], F_BODY, lw - 330 - 28):
        draw.text((tx, by), ln, font=F_BODY, fill=INK)
        by += F_BODY.size + 6
    draw_source(draw, tx, ly + lh - 26, s0["src"])

    # ---- middle row: two stories
    my, mh = 388, 180
    mw = (976 - 12) // 2
    panel(draw, 24, my, mw, mh, STORIES[1], F_HEAD, F_BODY)
    panel(draw, 24 + mw + 12, my, mw, mh, STORIES[2], F_HEAD, F_BODY, alt=True)

    # ---- bottom row: three stories
    byy, bh = 580, 196
    bw = (976 - 24) // 3
    for i, story in enumerate(STORIES[3:]):
        panel(draw, 24 + i * (bw + 12), byy, bw, bh, story, F_HEAD_SM,
              F_BODY_SM, alt=(i % 2 == 1))

    # ---- footer
    foot = "All six stories were first reported on Friday 27 November 2026  ·  Sources: Reuters and other wires"
    fw = draw.textlength(foot, font=F_FOOT)
    draw.text(((W - fw) / 2, 798), foot, font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
