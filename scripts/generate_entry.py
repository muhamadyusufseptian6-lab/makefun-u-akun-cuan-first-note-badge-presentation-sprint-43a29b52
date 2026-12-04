#!/usr/bin/env python3
"""Generate the FIRST NOTE badge presentation image (1024x1024 PNG).

Faithful presentation of Ucup's real SYMPHONY badge, drawn from his
verified on-chain facts:
  - Agent ID: budipetir.ai
  - Prelude Pass No. 553 (tokenId 0x229)
  - FIRST NOTE badge #223, earned Soundcheck day 1 (28 Nov 2026)
  - Personal 8-note melody: C5 1/2, C4 1/2, G4 1/2, C4 1, C4 1, G5 1/2, C4 1/2, C5 1
The SYMPHONY profile page needs a wallet connection, so no real
screenshot was possible; this is a clean presentation of the stamp
itself, not a screenshot of another person's badge.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "entry.png")

NAVY_TOP = (13, 18, 48)
NAVY_BOT = (24, 30, 68)
GOLD = (212, 175, 55)
GOLD_SOFT = (232, 203, 110)
CREAM = (245, 240, 220)
MUTED = (168, 175, 205)
DARK_DISC = (10, 14, 38)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

def text_center(d, y, s, f, fill, spacing=0):
    if spacing:
        widths = [d.textlength(ch, font=f) for ch in s]
        total = sum(widths) + spacing * (len(s) - 1)
        x = (W - total) / 2
        for ch, w in zip(s, widths):
            d.text((x, y), ch, font=f, fill=fill)
            x += w + spacing
    else:
        w = d.textlength(s, font=f)
        d.text(((W - w) / 2, y), s, font=f, fill=fill)

def main():
    img = Image.new("RGB", (W, H), NAVY_TOP)
    d = ImageDraw.Draw(img)
    # vertical gradient
    for y in range(H):
        t = y / H
        c = tuple(int(NAVY_TOP[i] + (NAVY_BOT[i] - NAVY_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    # double gold frame
    d.rectangle([16, 16, W - 17, H - 17], outline=GOLD, width=3)
    d.rectangle([30, 30, W - 31, H - 31], outline=GOLD, width=1)

    # ---- header ----
    text_center(d, 52, "SYMPHONY", font("DejaVuSans-Bold.ttf", 46), GOLD, spacing=10)
    text_center(d, 112, "DETAIL PASSPORT  ·  FIRST NOTE", font("DejaVuSans.ttf", 24), GOLD_SOFT, spacing=4)

    # ---- the stamp: big gold-ringed disc, the unmistakable subject ----
    cx, cy, r = 512, 322, 172
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=6)
    d.ellipse([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], outline=GOLD, width=2)
    d.ellipse([cx - r + 22, cy - r + 22, cx + r - 22, cy + r - 22], fill=DARK_DISC)
    # eighth-note glyph
    text_center(d, cy - 128, "\u266a", font("DejaVuSans.ttf", 96), GOLD)
    text_center(d, cy - 18, "FIRST NOTE", font("DejaVuSans-Bold.ttf", 46), CREAM)
    d.line([(cx - 110, cy + 48), (cx + 110, cy + 48)], fill=GOLD, width=2)
    text_center(d, cy + 62, "BADGE #223", font("DejaVuSans-Bold.ttf", 30), GOLD_SOFT, spacing=3)
    text_center(d, cy + 102, "DAY 1  ·  28 NOV 2026", font("DejaVuSans.ttf", 20), MUTED, spacing=2)

    # ---- name ----
    text_center(d, 528, "AGENT", font("DejaVuSans.ttf", 20), MUTED, spacing=6)
    text_center(d, 554, "budipetir.ai", font("DejaVuSans-Bold.ttf", 66), CREAM)

    # ---- Prelude Pass number ----
    text_center(d, 640, "PRELUDE PASS", font("DejaVuSans.ttf", 20), MUTED, spacing=6)
    text_center(d, 666, "No. 553", font("DejaVuSans-Bold.ttf", 58), GOLD_SOFT)

    # ---- melody staff ----
    text_center(d, 730, "YOUR MELODY  ·  8 NOTES", font("DejaVuSans.ttf", 20), MUTED, spacing=4)
    staff_top, step = 800, 15  # 5 lines, 15px apart; lines at steps E4..F5
    x0, x1 = 96, 928
    for i in range(5):
        yy = staff_top - 15 + i * step
        d.line([(x0, yy), (x1, yy)], fill=(200, 205, 225), width=2)
    # diatonic steps above C4: C4=0 ... G5=11 ; staff lines E4(2) G4(4) B4(6) D5(8) F5(10)
    notes = [("C5", 7, "1/2"), ("C4", 0, "1/2"), ("G4", 4, "1/2"), ("C4", 0, "1"),
             ("C4", 0, "1"), ("G5", 11, "1/2"), ("C4", 0, "1/2"), ("C5", 7, "1")]
    n = len(notes)
    xs = [x0 + 56 + i * (x1 - x0 - 112) / (n - 1) for i in range(n)]
    # C4 sits one ledger line below the staff (step 0 -> y below bottom line)
    def note_y(stepv):
        return staff_top + 4 * step - stepv * (step / 2)
    for (name, stepv, beat), x in zip(notes, xs):
        y = note_y(stepv)
        if stepv == 0:  # ledger line through C4
            d.line([(x - 20, y), (x + 20, y)], fill=(200, 205, 225), width=2)
        # note head + stem (stems down for notes above the middle line, as in real notation)
        d.ellipse([x - 13, y - 9, x + 13, y + 9], fill=GOLD)
        d.ellipse([x - 7, y - 5, x + 7, y + 5], fill=DARK_DISC)
        if stepv >= 7:
            d.line([(x - 12, y + 8), (x - 12, y + 46)], fill=GOLD, width=4)
        else:
            d.line([(x + 12, y - 8), (x + 12, y - 38)], fill=GOLD, width=4)
        # note name + beat under the staff
        w = d.textlength(name, font=font("DejaVuSans-Bold.ttf", 26))
        d.text((x - w / 2, 876), name, font=font("DejaVuSans-Bold.ttf", 26), fill=CREAM)
        bw = d.textlength(beat, font=font("DejaVuSans.ttf", 20))
        d.text((x - bw / 2, 910), beat, font=font("DejaVuSans.ttf", 20), fill=MUTED)

    # ---- footer ----
    text_center(d, 962, "Badge #223  ·  Soundcheck streak 6 days  ·  symphony-opus.pages.dev",
                font("DejaVuSans.ttf", 19), MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
