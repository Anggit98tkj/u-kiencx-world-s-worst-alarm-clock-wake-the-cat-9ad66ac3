#!/usr/bin/env python3
"""Original caption-free cartoon: a frantic alarm clock vs a blissfully asleep orange cat."""
import math
from PIL import Image, ImageDraw

W = H = 1024
INK = (43, 32, 48)
img = Image.new("RGB", (W, H), (23, 63, 79))
d = ImageDraw.Draw(img, "RGBA")


def ell(box, fill, outline=INK, width=9):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def circ(c, r, fill, outline=INK, width=9):
    ell([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill, outline, width)


def line(pts, fill=INK, width=10):
    d.line(pts, fill=fill, width=width, joint="curve")
    for p in (pts[0], pts[-1]):
        r = width / 2
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)


def capsule(a, b, width, fill):
    line([a, b], INK, width + 16)
    line([a, b], fill, width)


def rot_ell(c, rx, ry, deg, fill, outline=INK, width=9):
    a = math.radians(deg)
    pts = []
    for i in range(72):
        t = 2 * math.pi * i / 72
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((c[0] + x * math.cos(a) - y * math.sin(a),
                    c[1] + x * math.sin(a) + y * math.cos(a)))
    d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")


def arc(box, start, end, fill=INK, width=10):
    d.arc(box, start, end, fill=fill, width=width)


# --- room: calm night wall, one soft spotlight, bed ---
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(20 + 28 * t), int(58 + 30 * t), int(76 + 28 * t)))
circ((690, 470), 430, (255, 226, 165, 70), outline=None, width=1)
circ((690, 470), 345, (255, 236, 190, 55), outline=None, width=1)
# a few sleepy stars (shapes only, no text anywhere)
for x, y, r in [(90, 110, 12), (210, 70, 9), (930, 90, 11), (520, 80, 8), (60, 300, 8)]:
    line([(x - r, y), (x + r, y)], (255, 240, 190), 6)
    line([(x, y - r), (x, y + r)], (255, 240, 190), 6)

# pillow behind the cat's head
rot_ell((760, 520), 265, 105, -7, (245, 240, 228))
rot_ell((760, 520), 225, 78, -7, (255, 252, 244), outline=(214, 205, 190), width=5)

# --- the impossibly sleepy orange cat (huge, sprawled belly-up) ---
ORANGE = (244, 140, 40)
DARK_ORANGE = (205, 102, 24)
CREAM = (255, 231, 196)
# body and belly
ell([395, 455, 1025, 885], ORANGE, width=11)
# tail curling up the right edge, tip flopped over in sleep
tail = [(945, 800), (995, 680), (990, 540), (940, 450), (895, 480)]
line(tail, INK, 72)
line(tail, ORANGE, 54)
for p in [(992, 620), (965, 505)]:
    line([(p[0] - 24, p[1] + 14), (p[0] + 16, p[1] - 16)], DARK_ORANGE, 13)
ell([545, 565, 915, 855], CREAM, outline=(232, 190, 140), width=6)
for x, y in [(470, 540), (500, 640), (950, 620)]:
    arc([x - 55, y - 45, x + 55, y + 45], 300, 55, DARK_ORANGE, 14)
# hind feet kicked up in total relaxation, pink toe beans
for c, ang in [((905, 845), -18), ((700, 885), 8)]:
    rot_ell(c, 92, 58, ang, ORANGE)
    circ((c[0], c[1] + 8), 24, (255, 170, 180), outline=None, width=1)
    for dx in (-42, 0, 42):
        circ((c[0] + dx, c[1] - 30), 13, (255, 170, 180), outline=None, width=1)
# ears: one up, one flopped flat by sleep
d.polygon([(625, 350), (650, 185), (770, 295)], fill=ORANGE)
d.line([(625, 350), (650, 185), (770, 295), (625, 350)], fill=INK, width=10, joint="curve")
d.polygon([(655, 325), (668, 235), (725, 295)], fill=(255, 170, 180))
d.polygon([(800, 285), (930, 215), (920, 385)], fill=ORANGE)
d.line([(800, 285), (930, 215), (920, 385), (800, 285)], fill=INK, width=10, joint="curve")
d.polygon([(835, 295), (895, 255), (895, 345)], fill=(255, 170, 180))
# head
ell([590, 255, 940, 605], ORANGE, width=11)
for x in (700, 765, 830):
    line([(x, 278), (x - 6, 330)], DARK_ORANGE, 13)
# muzzle, nose, blissful closed eyes, tiny tongue, drool bubble
ell([675, 425, 870, 570], CREAM, outline=(232, 190, 140), width=5)
arc([640, 375, 740, 455], 15, 165, INK, 13)   # closed eye, curving down in bliss
arc([800, 375, 900, 455], 15, 165, INK, 13)
d.polygon([(748, 448), (798, 448), (773, 478)], fill=(232, 92, 120))
d.line([(748, 448), (798, 448), (773, 478), (748, 448)], fill=INK, width=6, joint="curve")
arc([700, 465, 775, 535], 20, 150, INK, 9)
arc([772, 465, 847, 535], 30, 160, INK, 9)
rot_ell((788, 540), 26, 34, 12, (255, 130, 155))  # tongue lolling out
for s in (-1, 1):
    for dy in (-18, 8, 34):
        line([(773 + s * 95, 485 + dy // 2), (773 + s * 215, 470 + dy)], (120, 85, 60), 6)
circ((688, 470), 30, (255, 165, 150, 160), outline=None, width=1)
circ((862, 470), 30, (255, 165, 150, 160), outline=None, width=1)
# sleep bubble swelling from the nose: deep sleep, zero text needed
circ((822, 478), 27, (190, 230, 255, 150), outline=(240, 252, 255), width=6)
circ((813, 468), 8, (255, 255, 255, 220), outline=None, width=1)

# bed front / blanket the cat has completely taken over
d.rounded_rectangle([-30, 835, 1054, 1054], 46, fill=(92, 74, 168), outline=INK, width=10)
for x in range(40, 1024, 120):
    arc([x, 880, x + 90, 960], 0, 180, (120, 100, 200), 10)

# --- the hopeless alarm clock, throwing its whole body into it ---
RED = (226, 54, 62)
GOLD = (250, 190, 60)
# shadow: it is mid-jump off the bed
ell([70, 838, 455, 888], (30, 40, 80, 110), outline=None, width=1)
# legs: one kicking back, one bent, both off the ground
capsule((185, 700), (120, 800), 34, RED)
capsule((300, 705), (370, 775), 34, RED)
rot_ell((105, 822), 52, 26, -18, GOLD)
rot_ell((392, 790), 52, 26, 22, GOLD)
# left arm raised high, whacking its own cracked bell with a spoon
capsule((130, 540), (92, 405), 32, RED)
line([(92, 405), (66, 278)], (170, 120, 70), 17)
rot_ell((62, 252), 30, 46, -18, (205, 212, 225))
# bells on stalks, hammer between them; left bell already cracked from effort
capsule((165, 445), (125, 375), 26, (90, 90, 105))
capsule((320, 445), (360, 375), 26, (90, 90, 105))
rot_ell((118, 352), 88, 52, -32, GOLD)
rot_ell((368, 352), 88, 52, 32, GOLD)
line([(88, 318), (112, 348), (96, 372), (126, 392)], INK, 7)  # crack
capsule((243, 430), (243, 352), 20, (90, 90, 105))
circ((243, 340), 27, RED)  # hammer ball
# body and face
circ((243, 575), 168, RED, width=12)
circ((243, 575), 140, (255, 250, 235), width=8)
for i in range(12):  # tick marks, deliberately no numerals
    a = math.radians(i * 30)
    line([(243 + 116 * math.cos(a), 575 + 116 * math.sin(a)),
          (243 + 130 * math.cos(a), 575 + 130 * math.sin(a))], (150, 140, 130), 8)
# clock hands pointing at wake-up o'clock, just above the screaming mouth
line([(243, 560), (243, 492)], INK, 13)
line([(243, 560), (300, 592)], INK, 11)
circ((243, 560), 13, RED, width=5)
# bulging eyes straining sideways at the cat, desperate brows
for cx in (185, 292):
    circ((cx, 505), 40, (255, 255, 255), width=8)
    circ((cx + 17, 508), 15, INK, outline=None, width=1)
    circ((cx + 22, 502), 5, (255, 255, 255), outline=None, width=1)
line([(148, 448), (215, 468)], INK, 13)
line([(330, 448), (262, 468)], INK, 13)
# huge screaming mouth, tongue flapping
rot_ell((243, 652), 72, 56, 0, (110, 28, 44), width=9)
rot_ell((243, 682), 44, 26, 0, (255, 120, 145), outline=None, width=1)
d.rounded_rectangle([198, 604, 288, 632], 10, fill=(255, 255, 255), outline=INK, width=6)
# right arm shoving a megaphone at the cat
capsule((385, 640), (455, 665), 32, RED)
d.polygon([(445, 615), (585, 545), (585, 745), (445, 700)], fill=(64, 170, 220))
d.line([(445, 615), (585, 545), (585, 745), (445, 700), (445, 615)], fill=INK, width=10, joint="curve")
rot_ell((585, 645), 34, 100, 0, (140, 215, 250))
rot_ell((585, 645), 18, 68, 0, (40, 110, 160), outline=None, width=1)
line([(470, 700), (470, 765)], INK, 16)  # megaphone handle

# --- the punchline: one lazy paw, eyes still shut, mashing the snooze button ---
capsule((615, 575), (470, 430), 66, ORANGE)
capsule((470, 430), (340, 322), 62, ORANGE)
circ((470, 430), 31, ORANGE, outline=None, width=1)  # smooth the elbow joint
rot_ell((318, 308), 86, 58, -28, ORANGE)  # paw flattening over the right bell
for dx, dy in [(-48, -18), (-8, -34), (34, -26)]:
    line([(318 + dx, 308 + dy), (318 + dx - 8, 308 + dy + 34)], DARK_ORANGE, 9)
# second paw draped over the belly, utterly unbothered
rot_ell((760, 745), 78, 46, 18, ORANGE)
for dx in (-36, 0, 36):
    line([(760 + dx, 772), (760 + dx - 6, 798)], DARK_ORANGE, 9)

# --- effort effects: ringing arcs, sound waves, flying sweat ---
for r, col in [(150, (255, 210, 90)), (195, (255, 160, 90))]:
    arc([118 - r, 352 - r, 118 + r, 352 + r], 150, 285, col, 13)
    arc([118 - r + 30, 352 - r + 30, 118 + r - 30, 352 + r - 30], 185, 290, col, 11)
for r in (70, 120, 170):  # megaphone blast bouncing off the cat
    arc([585 - r, 645 - r, 585 + r, 645 + r], -52, 52, (255, 215, 110), 14)
for x, y, s in [(70, 470, 1), (425, 470, -1), (95, 640, 1), (410, 800, -1), (250, 250, 1)]:
    d.polygon([(x, y - 30), (x + 20 * s, y + 16), (x - 20 * s, y + 16)], fill=(140, 215, 255))
    circ((x, y + 14), 19, (140, 215, 255), outline=None, width=1)
# little spring bursting out of the clock's side from sheer strain
spring = [(105, 660), (70, 645), (100, 625), (62, 608), (92, 588)]
line(spring, (200, 205, 220), 9)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
