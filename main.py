"""One Image: a friendly robot trying to bake bread (1024x1024 PNG). handwritten dec17

A flour-dusted kitchen robot in a chef hat and apron proudly holds up
a hilariously lopsided scored sourdough loaf. Drawn with a tiny
standard-library rasteriser (2x supersampled, box downsampled) and
written as entry.png into $MAKEFUN_OUTPUT_DIR.
"""

import os
import struct
import zlib

S = 2
W = H = 1024
buf = bytearray(W * S * H * S * 3)


def put(x, y, color):
    if 0 <= x < W * S and 0 <= y < H * S:
        i = (y * W * S + x) * 3
        buf[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(int(y0 * S), int(y1 * S)):
        base = y * W * S * 3
        row = bytes(color) * (int(x1 * S) - int(x0 * S))
        start = base + int(x0 * S) * 3
        buf[start:start + len(row)] = row


def ellipse(cx, cy, rx, ry, color):
    for y in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        for x in range(int((cx - rx) * S), int((cx + rx) * S) + 1):
            dx = (x / S - cx) / rx
            dy = (y / S - cy) / ry
            if dx * dx + dy * dy <= 1.0:
                put(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def ring(cx, cy, rx, ry, thick, color):
    for y in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        for x in range(int((cx - rx) * S), int((cx + rx) * S) + 1):
            dx = (x / S - cx) / rx
            dy = (y / S - cy) / ry
            d = dx * dx + dy * dy
            inner = 1.0 - thick / min(rx, ry)
            if inner * inner <= d <= 1.0:
                put(x, y, color)


def line(x0, y0, x1, y1, thick, color):
    steps = max(int(abs(x1 - x0)), int(abs(y1 - y0)), 1) * 2
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, thick / 2, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(int(min(ys) * S), int(max(ys) * S) + 1):
        yy = y / S
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= yy < y1) or (y1 <= yy < y0):
                nodes.append(x0 + (yy - y0) / (y1 - y0) * (x1 - x0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], yy, nodes[i + 1], yy + 1 / S, color)


def rrect(x0, y0, x1, y1, r, color):
    rect(x0 + r, y0, x1 - r, y1, color)
    rect(x0, y0 + r, x1, y1 - r, color)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
        circle(cx, cy, r, color)


def draw():
    cream = (252, 238, 214)
    wall = (250, 224, 188)
    rect(0, 0, W, H, cream)
    rect(0, 0, W, 760, wall)
    # checkered kitchen tiles
    for ty in range(6):
        for tx in range(8):
            if (tx + ty) % 2 == 0:
                rect(tx * 128, ty * 128, tx * 128 + 128, ty * 128 + 128, (246, 214, 172))
    rect(0, 760, W, H, (196, 132, 84))
    rect(0, 760, W, 782, (170, 108, 64))
    for x in range(0, W, 170):
        line(x, 782, x - 60, H, 5, (176, 116, 70))
    # window with morning light
    rrect(72, 84, 330, 372, 26, (146, 96, 58))
    rrect(92, 104, 310, 352, 18, (255, 244, 196))
    circle(252, 168, 42, (255, 205, 82))
    rect(194, 104, 208, 352, (146, 96, 58))
    rect(92, 220, 310, 234, (146, 96, 58))
    # shelf with jars
    rect(700, 210, 968, 232, (146, 96, 58))
    for i, col in enumerate(((214, 92, 74), (96, 164, 150), (238, 178, 76))):
        x = 728 + i * 84
        rrect(x, 128, x + 58, 210, 12, col)
        rect(x + 8, 112, x + 50, 130, (120, 76, 44))
    # hanging pan
    line(880, 300, 880, 356, 10, (90, 90, 98))
    circle(880, 420, 66, (70, 74, 86))
    circle(880, 420, 50, (104, 110, 124))

    # ---- robot ----
    steel = (176, 196, 208)
    steel_dark = (116, 140, 156)
    outline = (62, 76, 90)
    # legs and feet
    rect(452, 820, 492, 930, steel_dark)
    rect(540, 820, 580, 930, steel_dark)
    ellipse(462, 946, 58, 24, outline)
    ellipse(574, 946, 58, 24, outline)
    # body
    rrect(398, 540, 634, 850, 58, steel)
    rrect(398, 540, 634, 850, 58, steel)
    ring(516, 695, 118, 155, 7, outline)
    # apron
    polygon([(448, 586), (584, 586), (618, 842), (414, 842)], (255, 252, 246))
    polygon([(448, 586), (584, 586), (592, 660), (440, 660)], (244, 238, 226))
    rect(452, 700, 580, 716, (226, 92, 80))
    rrect(478, 740, 554, 812, 14, (240, 232, 216))
    line(478, 758, 554, 758, 5, (210, 196, 172))
    # belly dial and buttons
    circle(516, 628, 26, (255, 214, 96))
    ring(516, 628, 26, 26, 5, outline)
    line(516, 628, 532, 614, 6, outline)
    # arms raised holding the loaf tray
    line(410, 640, 292, 682, 44, steel)
    line(622, 640, 744, 674, 44, steel)
    circle(292, 682, 34, steel_dark)
    circle(744, 674, 34, steel_dark)
    for fx, fy in ((274, 654), (292, 646), (310, 654), (726, 646), (744, 638), (762, 646)):
        circle(fx, fy, 13, steel_dark)
    # head
    rrect(388, 300, 644, 548, 64, steel)
    ring(516, 424, 128, 124, 7, outline)
    rect(362, 392, 392, 462, steel_dark)
    rect(640, 392, 670, 462, steel_dark)
    circle(377, 427, 17, (226, 92, 80))
    circle(655, 427, 17, (226, 92, 80))
    # face screen
    rrect(424, 348, 608, 504, 46, (38, 54, 68))
    circle(478, 416, 30, (255, 255, 255))
    circle(556, 416, 30, (255, 255, 255))
    circle(486, 408, 14, (30, 40, 52))
    circle(564, 408, 14, (30, 40, 52))
    circle(491, 402, 5, (255, 255, 255))
    circle(569, 402, 5, (255, 255, 255))
    # proud open smile
    ellipse(517, 468, 34, 22, (255, 170, 140))
    ellipse(517, 458, 34, 20, (38, 54, 68))
    ellipse(517, 472, 20, 10, (226, 92, 80))
    circle(444, 462, 17, (250, 160, 150))
    circle(592, 462, 17, (250, 160, 150))
    # chef hat, tilted
    ellipse(470, 268, 92, 66, (255, 252, 246))
    ellipse(566, 252, 96, 72, (255, 252, 246))
    ellipse(516, 216, 84, 62, (255, 255, 250))
    polygon([(424, 300), (612, 282), (606, 338), (430, 352)], (255, 252, 246))
    line(430, 352, 606, 338, 7, (222, 210, 192))
    # flour dust everywhere
    flour = (255, 255, 252)
    for x, y, r in ((452, 380, 15), (600, 360, 12), (486, 540, 13), (566, 556, 10),
                    (430, 640, 14), (606, 700, 12), (470, 800, 16), (560, 820, 12),
                    (330, 540, 11), (700, 530, 12), (250, 820, 20), (790, 850, 24),
                    (180, 900, 16), (860, 920, 18), (516, 300, 10)):
        circle(x, y, r, flour)
    # ---- lopsided loaf on a tray, held high ----
    polygon([(238, 666), (800, 650), (762, 692), (282, 706)], (150, 102, 62))
    polygon([(238, 666), (800, 650), (788, 666), (262, 682)], (182, 130, 82))
    # loaf body: big left hump, sad little right hump
    ellipse(452, 606, 168, 84, (222, 158, 86))
    ellipse(640, 628, 96, 56, (214, 146, 76))
    ellipse(452, 592, 150, 70, (236, 178, 102))
    ellipse(640, 618, 80, 44, (228, 164, 90))
    ellipse(400, 566, 84, 34, (246, 198, 128))
    # scores
    for x, y in ((356, 574), (452, 556), (548, 570), (636, 606)):
        line(x - 34, y + 16, x + 34, y - 16, 13, (252, 226, 172))
        line(x - 34, y + 16, x + 34, y - 16, 5, (196, 128, 64))
    # steam curls
    for x in (330, 712):
        for i in range(26):
            t = i / 25
            circle(x + 18 * ((t * 6.28) % 1.0 - 0.5), 548 - t * 86, 7 - t * 2,
                   (255, 255, 255))
    # scattered flour + rolling pin on floor
    ellipse(516, 972, 300, 26, (255, 250, 238))
    line(120, 930, 300, 902, 34, (214, 164, 104))
    line(96, 934, 132, 928, 16, (150, 102, 62))
    line(296, 902, 332, 896, 16, (150, 102, 62))


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        for x in range(W):
            acc = [0, 0, 0]
            for dy in range(S):
                base = ((y * S + dy) * W * S + x * S) * 3
                for dx in range(S):
                    i = base + dx * 3
                    acc[0] += buf[i]
                    acc[1] += buf[i + 1]
                    acc[2] += buf[i + 2]
            raw += bytes((acc[0] // 4, acc[1] // 4, acc[2] // 4))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    size = write_png(os.path.join(out_dir, "entry.png"))
    print("entry.png %dx%d %d bytes" % (W, H, size))


if __name__ == "__main__":
    main()
