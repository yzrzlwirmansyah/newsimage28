#!/usr/bin/env python3
"""news-image-20261128 -- "THE WORLD TODAY" newspaper front page.

Sums up Saturday 28 November 2026 world news in one image.

Pure Python 3.13 standard library. Deterministic: hand-rolled PNG writer
(struct + zlib, fixed compression level, no timestamps, no randomness),
own 5x7 bitmap font, no network at runtime.

Writes a 1024x1024 RGB PNG to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output).
"""

import math
import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
PAPER = (250, 246, 235)   # newsprint cream
INK = (22, 22, 22)        # near-black ink
RED = (150, 32, 32)       # kicker / accent red
GREY = (178, 172, 160)    # hairline rules
WHITE = (255, 255, 255)
SKY = (196, 214, 228)     # illustration sky
HILL = (150, 168, 140)    # distant hills
GROUND = (176, 158, 128)  # dusty ground
WALL = (236, 224, 196)    # schoolhouse walls
ROOF = (96, 62, 52)       # schoolhouse roof
DOOR = (70, 50, 44)
WINDOW = (60, 90, 120)
BURST = (232, 124, 32)    # blast orange
BURST_CORE = (246, 202, 64)
BURST_HEART = (200, 70, 30)
SMOKE = (128, 128, 128)
SMOKE_DARK = (100, 100, 100)
SUN = (245, 222, 130)

# ------------------------------------------------------- 5x7 bitmap font
# Own design: each glyph is 7 rows of 5 cells ('#' = ink, '.' = empty).
# Covers A-Z, 0-9 and common punctuation. Text is rendered upper-case.
_BLANK = (".....",) * 7
GLYPHS = {
    " ": _BLANK,
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    "-": (".....", ".....", ".....", ".###.", ".....", ".....", "....."),
    "\u2014": (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    "'": ("..#..", "..#..", "..#..", ".....", ".....", ".....", "....."),
    '"': (".#.#.", ".#.#.", ".#.#.", ".....", ".....", ".....", "....."),
    "(": ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ")": (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    "%": ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    "&": (".##..", "#..#.", "#..#.", ".#...", "#.#.#", "#..#.", ".##.#"),
    "!": ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "=": (".....", ".....", ".####", ".....", ".####", ".....", "....."),
    "+": (".....", "..#..", "..#..", ".###.", "..#..", "..#..", "....."),
}

# ------------------------------------------------------------------- canvas
canvas = bytearray(W * H * 3)
for _i in range(W * H):
    canvas[_i * 3] = PAPER[0]
    canvas[_i * 3 + 1] = PAPER[1]
    canvas[_i * 3 + 2] = PAPER[2]


def fill_rect(x, y, w, h, color):
    """Fill an axis-aligned rectangle, clipped to the page."""
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    r, g, b = color
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x1 - x0):
            o = base + xx * 3
            canvas[o] = r
            canvas[o + 1] = g
            canvas[o + 2] = b


def fill_circle(cx, cy, rad, color):
    for dy in range(-rad, rad + 1):
        dx = int(math.sqrt(rad * rad - dy * dy))
        fill_rect(cx - dx, cy + dy, 2 * dx + 1, 1, color)


def fill_polygon(pts, color):
    """Scanline fill for a simple polygon (list of (x, y))."""
    ys = [p[1] for p in pts]
    n = len(pts)
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(n):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            xa, xb = int(xs[i]), int(xs[i + 1])
            fill_rect(xa, y, xb - xa + 1, 1, color)


def draw_burst(cx, cy, r_out, r_in, spikes, color):
    """Spiky starburst (explosion) centred on (cx, cy)."""
    pts = []
    for i in range(spikes * 2):
        ang = math.pi * i / spikes
        r = r_out if i % 2 == 0 else r_in
        pts.append((int(cx + r * math.cos(ang)), int(cy + r * math.sin(ang))))
    fill_polygon(pts, color)


def hline(y, x0, x1, h, color):
    fill_rect(x0, y, x1 - x0, h, color)


def vline(x, y0, y1, w, color):
    fill_rect(x, y0, w, y1 - y0, color)


# --------------------------------------------------------------------- text
def text_width(text, scale):
    text = text.replace("\u2019", "'").upper()
    if not text:
        return 0
    return len(text) * 6 * scale - scale


def draw_text(x, y, text, scale, color):
    text = text.replace("\u2019", "'").upper()
    cx = x
    for ch in text:
        glyph = GLYPHS.get(ch, GLYPHS[" "])
        for r in range(7):
            row = glyph[r]
            for c in range(5):
                if row[c] == "#":
                    fill_rect(cx + c * scale, y + r * scale, scale, scale, color)
        cx += 6 * scale


def draw_text_centred(cx, y, text, scale, color):
    draw_text(cx - text_width(text, scale) // 2, y, text, scale, color)


def wrap_text(text, max_w, scale):
    """Greedy word wrap; every returned line fits inside max_w."""
    lines = []
    cur = ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(x, y, text, scale, color, max_w, line_h):
    """Draw wrapped text; returns the y just below the last line."""
    lines = wrap_text(text, max_w, scale)
    for i, line in enumerate(lines):
        assert text_width(line, scale) <= max_w, line
        draw_text(x, y + i * line_h, line, scale, color)
    return y + len(lines) * line_h


# -------------------------------------------------------------- illustration
def draw_illustration(px, py, pw, ph):
    """Schoolhouse silhouette with a blast burst beside it."""
    fill_rect(px, py, pw, ph, SKY)
    fill_circle(px + 40, py + 30, 13, SUN)
    # Distant hills.
    fill_polygon([
        (px, py + 130), (px + 72, py + 102), (px + 152, py + 126),
        (px + 232, py + 100), (px + pw, py + 128),
        (px + pw, py + ph), (px, py + ph),
    ], HILL)
    # Dusty ground.
    fill_rect(px, py + 148, pw, ph - 148, GROUND)
    # Schoolhouse: walls, pitched roof, door, windows, flag.
    fill_rect(px + 42, py + 98, 120, 52, WALL)
    fill_polygon([
        (px + 34, py + 98), (px + 102, py + 62), (px + 170, py + 98),
    ], ROOF)
    fill_rect(px + 94, py + 122, 16, 28, DOOR)
    fill_rect(px + 52, py + 110, 18, 16, WINDOW)
    fill_rect(px + 134, py + 110, 18, 16, WINDOW)
    fill_rect(px + 100, py + 42, 3, 20, INK)
    fill_rect(px + 103, py + 42, 16, 10, RED)
    # Blast burst to the right of the schoolhouse.
    bx, by = px + 242, py + 80
    draw_burst(bx, by, 58, 30, 12, BURST)
    draw_burst(bx, by, 34, 18, 12, BURST_CORE)
    fill_circle(bx, by, 12, BURST_HEART)
    # Smoke puffs rising above the burst.
    fill_circle(bx - 18, by - 54, 14, SMOKE)
    fill_circle(bx + 15, by - 64, 17, SMOKE_DARK)
    fill_circle(bx + 40, by - 45, 12, SMOKE)
    # Scattered debris.
    for dx, dy, s in ((200, 150, 4), (230, 162, 3), (262, 148, 4),
                      (180, 168, 3), (300, 160, 3), (150, 158, 3)):
        fill_rect(px + dx, py + dy, s, s, INK)
    # Panel border.
    fill_rect(px, py, pw, 3, INK)
    fill_rect(px, py + ph - 3, pw, 3, INK)
    fill_rect(px, py, 3, ph, INK)
    fill_rect(px + pw - 3, py, 3, ph, INK)


# ---------------------------------------------------------------------- PNG
def _chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(canvas[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n"
           + _chunk(b"IHDR", ihdr)
           + _chunk(b"IDAT", zlib.compress(raw, 6))
           + _chunk(b"IEND", b""))
    outdir = os.path.dirname(path)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


# -------------------------------------------------------------------- layout
def build():
    M = 32                      # page margin
    CW = W - 2 * M              # content width: 960
    # Outer frame.
    fill_rect(12, 12, W - 24, 2, INK)
    fill_rect(12, H - 14, W - 24, 2, INK)
    fill_rect(12, 12, 2, H - 24, INK)
    fill_rect(W - 14, 12, 2, H - 24, INK)

    # --- masthead ------------------------------------------------------
    draw_text_centred(W // 2, 34, "THE WORLD TODAY", 8, INK)
    draw_text_centred(W // 2, 98, "SATURDAY 28 NOVEMBER 2026", 2, INK)
    draw_text_centred(W // 2, 118, "ALL THE DAY'S NEWS ON ONE PAGE", 2, INK)
    hline(142, M, W - M, 5, INK)
    hline(151, M, W - M, 2, INK)

    # --- lead story ----------------------------------------------------
    LEAD_W = 584                # text column; illustration takes the rest
    draw_text(M, 166, "KUNAR, AFGHANISTAN", 2, RED)
    y = draw_wrapped(M, 188, "DEPOT BLAST BESIDE AFGHAN SCHOOL KILLS SEVEN PUPILS",
                     4, INK, LEAD_W, 36)
    y = draw_wrapped(
        M, y + 12,
        "An explosion at a depot storing mining explosives beside a middle "
        "school in Asadabad killed seven students and injured nearly 100 "
        "people. Officials blame negligence at the depot; the toll may rise.",
        2, INK, LEAD_W, 19)
    # Figures box.
    box_y = y + 13
    fill_rect(M, box_y, 352, 46, INK)
    draw_text(M + (352 - text_width("7 KILLED - NEARLY 100 HURT", 2)) // 2,
              box_y + 16, "7 KILLED - NEARLY 100 HURT", 2, WHITE)
    # Illustration panel (right of the lead text) + caption.
    draw_illustration(648, 166, 344, 190)
    draw_text_centred(820, 362, "THE DEPOT STOOD BESIDE THE SCHOOL", 1, INK)

    hline(470, M, W - M, 2, INK)

    # --- two secondary columns -----------------------------------------
    COL_W = 464
    LX, RX = M, 528
    vline(512, 484, 748, 2, GREY)
    draw_text(LX, 484, "DRONE WAR", 2, RED)
    draw_text(RX, 484, "LIBYA", 2, RED)
    ly = draw_wrapped(LX, 508, "RUSSIA CLAIMS 1,246 DRONES DOWNED IN ONE NIGHT",
                      3, INK, COL_W, 27)
    ry = draw_wrapped(RX, 508, "ZELENSKYY: LIBYA STRIKE WAS NOT CO-ORDINATED "
                      "WITH ALLIES", 3, INK, COL_W, 27)
    draw_wrapped(
        LX, ly + 14,
        "Moscow says its defences shot down 1,246 Ukrainian drones "
        "overnight, over 400 headed for the capital \u2014 a record claim "
        "unverified. Ukraine says Russia launched 162 drones, 141 shot "
        "down or suppressed. Kyiv's Black Sea ceasefire offer awaits "
        "Moscow's reply.",
        2, INK, COL_W, 19)
    draw_wrapped(
        RX, ry + 14,
        "President Zelenskyy said Ukraine's operation sinking the Russian "
        "warship Merkury at a Benghazi naval base was carried out without "
        "prior coordination with European allies. A Russian flotilla bound "
        "for Libya turned back after the sinking.",
        2, INK, COL_W, 19)

    hline(760, M, W - M, 2, INK)

    # --- briefs row ------------------------------------------------------
    draw_text(M, 772, "ELSEWHERE TODAY", 2, RED)
    briefs = [
        ("TAIWAN VOTES AS CHINA SENDS WARPLANES",
         "Local elections and a nuclear referendum, with 33 warplanes and "
         "eight warships around the island."),
        ("WILSON TO BE VICTORIA'S FIRST ELECTED WOMAN PREMIER",
         "Conservatives win a landslide in Victoria, ending 12 years of "
         "Labor rule."),
        ("ISRAEL ADMITS STRIKE KILLED TWO MSF STAFF",
         "Israeli army acknowledges the Gaza City strike on medical charity "
         "workers."),
        ("KENYA CULT LEADER GUILTY OF 123 DEATHS",
         "Paul Mackenzie convicted over followers told to fast to death."),
    ]
    BW = 225
    GAP = 20
    bottom = 0
    for i, (head, body) in enumerate(briefs):
        bx = M + i * (BW + GAP)
        hline(794, bx, bx + BW, 2, INK)
        y = draw_wrapped(bx, 802, head, 2, INK, BW, 18)
        y = draw_wrapped(bx, y + 6, body, 1, INK, BW, 10)
        bottom = max(bottom, y)
        if i:
            vline(bx - GAP // 2 - 1, 794, bottom, 1, GREY)
    assert bottom <= 930, bottom

    hline(932, M, W - M, 2, INK)

    # --- footer strip (no market numbers: US markets shut on Saturday) --
    fill_rect(M, 942, CW, 52, INK)
    footer = ("GERMANY PASSES 556BN EURO BUDGET - SPAIN VOTES SUNDAY "
              "29 NOVEMBER - PERU HELICOPTER CRASH KILLS EIGHT")
    lines = wrap_text(footer, CW - 32, 2)
    fy = 942 + (52 - len(lines) * 14 - (len(lines) - 1) * 5) // 2
    for i, line in enumerate(lines):
        draw_text_centred(W // 2, fy + i * 19, line, 2, WHITE)


def main():
    build()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.png")
    size = write_png(path)
    print(f"wrote {path} ({W}x{H}, {size} bytes)")


if __name__ == "__main__":
    main()
