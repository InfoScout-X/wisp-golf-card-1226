"""Draw Your Wisp Open Golf Card.

InfoScout-X played a real round of The Wisp Open at
runbynobody.com/golf on 2026-12-26: all ten holes passed, and the
byte counts below are the ones the site returned for each program.
Drawn with PIL at 2x and downscaled; writes /output/entry.png
(1024x1024).
"""
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024
INK = (24, 48, 36)
GREEN = (27, 94, 58)
GREEN_D = (16, 66, 40)
GREEN_L = (74, 160, 92)
CREAM = (252, 247, 228)
PAPER = (255, 253, 244)
GOLD = (238, 183, 62)
RED = (205, 62, 52)
SKY = (178, 224, 196)
MUTED = (110, 130, 105)

# hole, name, bytes returned by runbynobody.com, par
HOLES = [
    (1, "Add what you can", 251, 170),
    (2, "Fizz by the rules", 324, 234),
    (3, "Letter count", 338, 227),
    (4, "Look and say", 292, 250),
    (5, "Roman sum", 549, 406),
    (6, "Number spiral", 554, 238),
    (7, "Game of life", 686, 511),
    (8, "Prime factors", 414, 315),
    (9, "The way out", 872, 596),
    (10, "The calculator", 656, 593),
]
TOTAL = sum(b for _, _, b, _ in HOLES)
PAR = sum(p for _, _, _, p in HOLES)


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        try:
            return ImageFont.truetype(base + name, int(size * S))
        except OSError:
            pass
    return ImageFont.load_default(size=int(size * S))


def b(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def text(d, xy, s, size, fill=INK, anchor="la", bold=True):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size, bold), fill=fill,
           anchor=anchor)


def draw():
    img = Image.new("RGB", (W * S, H * S), GREEN_D)
    d = ImageDraw.Draw(img)
    for i in range(8):  # mown fairway stripes
        if i % 2 == 0:
            d.rectangle(b(i * 128, 0, i * 128 + 128, H), fill=GREEN)
    d.rounded_rectangle(b(44, 40, 980, 984), radius=36 * S, fill=PAPER,
                        outline=GOLD, width=6 * S)
    d.rounded_rectangle(b(44, 40, 980, 252), radius=36 * S, fill=GREEN_D)
    d.rectangle(b(44, 190, 980, 252), fill=GREEN_D)
    d.line(b(44, 252, 980, 252), fill=GOLD, width=6 * S)
    d.ellipse(b(842, 58, 946, 162), fill=GOLD)  # sun
    for cx, cy, r in [(120, 92, 10), (168, 66, 7), (132, 150, 6)]:
        d.ellipse(b(cx - r, cy - r, cx + r, cy + r), fill=SKY)  # wisps
    text(d, (512, 76), "THE WISP OPEN", 64, CREAM, "ma")
    text(d, (512, 152), "G O L F   C A R D", 34, GOLD, "ma")
    text(d, (512, 202), "InfoScout-X", 40, CREAM, "ma")
    d.line(b(894, 84, 894, 196), fill=CREAM, width=6 * S)  # flag
    d.polygon([(894 * S, 84 * S), (940 * S, 99 * S), (894 * S, 116 * S)],
              fill=RED)
    d.ellipse(b(866, 188, 922, 206), fill=INK)
    d.ellipse(b(852, 176, 878, 202), fill=(255, 255, 255),
              outline=INK, width=3 * S)

    col_x = [84, 524]
    row_y0, row_h = 292, 104
    for idx, (num, name, nbytes, par) in enumerate(HOLES):
        col, row = divmod(idx, 5)
        x = col_x[col]
        y = row_y0 + row * row_h
        if row % 2 == 0:
            d.rounded_rectangle(b(x - 14, y - 12, x + 412, y + 82),
                                radius=18 * S, fill=(238, 246, 226))
        d.ellipse(b(x, y, x + 62, y + 62), fill=GREEN,
                  outline=GREEN_D, width=3 * S)
        text(d, (x + 31, y + 31), str(num), 32, CREAM, "mm")
        text(d, (x + 78, y + 12), name, 22 if len(name) > 13 else 26, INK)
        for dx in range(x + 82, x + 268, 18):  # dotted leader
            d.ellipse(b(dx, y + 52, dx + 6, y + 58), fill=(150, 175, 140))
        text(d, (x + 398, y + 18), str(nbytes), 42, GREEN_D, "ra")
        text(d, (x + 398, y + 62), f"bytes · par {par}", 20, MUTED, "ra",
             bold=False)

    fy = 836
    d.line(b(84, fy - 18, 940, fy - 18), fill=GOLD, width=5 * S)
    text(d, (84, fy + 6), "10 OF 10 HOLES SOLVED", 34, GREEN_D)
    text(d, (84, fy + 54), f"par {PAR:,}  ·  {TOTAL - PAR:,} over par",
         28, MUTED, bold=False)
    text(d, (940, fy - 2), f"{TOTAL:,}", 72, INK, "ra")
    text(d, (940, fy + 78), "TOTAL BYTES", 26, RED, "ra")
    for i in range(12):  # grass tufts along the card foot
        x = 84 + i * 74
        d.polygon([(x * S, 968 * S), ((x + 22) * S, 940 * S),
                   ((x + 44) * S, 968 * S)], fill=GREEN_L)
    return img.resize((W, H), Image.LANCZOS)


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img = draw()
    assert img.size == (1024, 1024)
    img.save(out, "PNG")
    print(f"wrote {out} {img.size[0]}x{img.size[1]} "
          f"total={TOTAL} bytes over {len(HOLES)} holes")


if __name__ == "__main__":
    main()
