# 「聖書と今」シリーズ用：今の生活の小物（スマホ・机・街など）
import story
from story import *

story.SERIES = "聖書と今"
story.ENDQ = "同じ気持ちになったこと、ある？\nコメントで教えてね"

SHIRT = hexc("8FB3D9")
SHIRT2 = hexc("E3A0A0")
SHIRT3 = hexc("A7C99A")
HAIR = hexc("3A2E28")
ROOM = hexc("F3EBDD")
NIGHT = hexc("2A3150")


def room(c, wall=ROOM, floor=hexc("D9C6A6")):
    c.set_source_rgb(*wall); c.paint()
    c.set_source_rgb(*floor); c.rectangle(0, 1160, W, 800); c.fill()
    c.set_source_rgb(*mix(floor, INK, 0.25)); c.rectangle(0, 1156, W, 8); c.fill()


def office(c, t=0, late=False):
    room(c, hexc("E9EEF2") if not late else hexc("3C4258"), hexc("C9CFD6") if not late else hexc("2E3346"))
    for i in range(3):
        x = 140 + i * 300
        rrect(c, x, 330, 220, 300, 10); stroke_fill(c, hexc("CFE6F2") if not late else hexc("1E2233"), 5)
        if late:
            stars(c, t, 0)
            for j in range(3): circle(c, x + 40 + j * 70, 400 + (i * 37 + j * 53) % 160, 6, (1, 0.9, 0.5), 0, False)


def desk(c, x, y, w=520):
    rrect(c, x - w / 2, y, w, 34, 8); stroke_fill(c, hexc("B98B5E"), 5)
    for dx in (-w / 2 + 30, w / 2 - 50):
        rrect(c, x + dx, y + 30, 20, 150, 6); stroke_fill(c, hexc("9C734C"), 4)


def laptop(c, x, y, s=1.0, glow_on=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -150, 220, 140, 12); stroke_fill(c, hexc("5C6670"), 5)
    rrect(c, -96, -138, 192, 116, 8); stroke_fill(c, hexc("CFE6F2") if glow_on else hexc("2A3040"), 3)
    rrect(c, -130, -14, 260, 18, 8); stroke_fill(c, hexc("8A949C"), 4)
    c.restore()


def papers(c, x, y, n, s=1.0):
    for i in range(n):
        rrect(c, x - 60 * s + (i % 2) * 6, y - (i + 1) * 14 * s, 120 * s, 16 * s, 3); stroke_fill(c, (1, 1, 1), 3)


def phone(c, x, y, s=1.0, rot=0.0, screen=hexc("CFE6F2"), lines=3):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -70, -130, 140, 260, 24); stroke_fill(c, hexc("3A3F48"), 6)
    rrect(c, -58, -112, 116, 220, 14); stroke_fill(c, screen, 3)
    for i in range(lines):
        rrect(c, -44, -92 + i * 44, 88 - (i % 2) * 24, 22, 8); c.set_source_rgba(1, 1, 1, 0.85); c.fill()
    c.restore()


def badge(c, x, y, txt, col=hexc("E85D5D"), size=36):
    c.select_font_face(R.JP, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w = max(size * 1.6, c.text_extents(txt)[4] + size)
    rrect(c, x - w / 2, y - size * 0.9, w, size * 1.5, size * 0.75); stroke_fill(c, col, 4)
    text_c(c, txt, x, y + size * 0.25, size, (1, 1, 1))


def bubble(c, x, y, w, txt, size=38, col=(1, 1, 1), alpha=1.0, left=True):
    n = txt.count("\n") + 1
    h = 40 + n * size * 1.35
    c.save(); c.push_group()
    rrect(c, x - w / 2, y - h / 2, w, h, 28); stroke_fill(c, col, 5)
    tx = x - w / 2 + 50 if left else x + w / 2 - 50
    c.new_path(); c.move_to(tx - 16, y + h / 2 - 3); c.line_to(tx - 30, y + h / 2 + 30); c.line_to(tx + 16, y + h / 2 - 3); c.close_path(); stroke_fill(c, col, 5)
    rrect(c, x - w / 2 + 4, y - h / 2 + 4, w - 8, h - 8, 24); c.set_source_rgb(*col); c.fill()
    text_c(c, txt, x, y - h / 2 + 22 + size, size, INK)
    c.pop_group_to_source(); c.paint_with_alpha(alpha); c.restore()


def city(c, base=1160, night=False, t=0):
    cols = [hexc("B7C4D1"), hexc("A5B4C3"), hexc("C9D3DC")] if not night else [hexc("3E4560"), hexc("353B54"), hexc("464E6A")]
    xs = [(0, 160, 420), (150, 140, 560), (280, 180, 360), (450, 150, 640), (590, 190, 460), (770, 140, 540), (900, 180, 400)]
    for i, (x, w, h) in enumerate(xs):
        c.set_source_rgb(*cols[i % 3]); c.rectangle(x, base - h, w, h); c.fill()
        c.set_source_rgb(*mix(cols[i % 3], INK, 0.3)); c.set_line_width(4); c.rectangle(x, base - h, w, h); c.stroke()
        for r in range(int(h / 70)):
            for k in range(int(w / 50)):
                on = ((i * 7 + r * 3 + k) % 4 == 0) if night else True
                c.set_source_rgba(*((1, 0.88, 0.5) if (night and on) else (1, 1, 1)), 0.9 if (night and on) else 0.5)
                c.rectangle(x + 16 + k * 50, base - h + 24 + r * 70, 24, 34); c.fill()


def bed(c, x, y, s=1.0, sleeper=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -260, -60, 520, 90, 14); stroke_fill(c, hexc("B98B5E"), 5)
    rrect(c, -280, -170, 40, 230, 10); stroke_fill(c, hexc("9C734C"), 5)
    ellipse(c, -190, -78, 60, 30, (1, 1, 1), 5)
    if sleeper:
        circle(c, -180, -110, 40, hexc("F5D3B3"), 5)
        c.new_path(); c.arc(-180, -118, 41, math.pi * 1.05, math.pi * 1.95); c.close_path(); stroke_fill(c, HAIR, 4)
    rrect(c, -150, -110, 390, 70, 30); stroke_fill(c, sleeper or hexc("BFD9A8"), 5)
    c.restore()


def boat(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(-280, -40); c.line_to(280, -40); c.curve_to(240, 40, 160, 70, 0, 70); c.curve_to(-160, 70, -240, 40, -280, -40); c.close_path()
    stroke_fill(c, HULL, 6)
    c.set_source_rgb(*INK); c.set_line_width(6); c.new_path(); c.move_to(0, -40); c.line_to(0, -330); c.stroke()
    c.new_path(); c.move_to(8, -320); c.line_to(170, -80); c.line_to(8, -80); c.close_path(); stroke_fill(c, CREAM, 5)
    c.restore()


def tree(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -34, -380, 68, 380, 20); stroke_fill(c, hexc("9C734C"), 6)
    c.set_source_rgb(*INK); c.set_line_width(14); c.new_path(); c.move_to(0, -260); c.line_to(150, -360); c.stroke()
    c.set_source_rgb(*hexc("9C734C")); c.set_line_width(8); c.new_path(); c.move_to(0, -260); c.line_to(150, -360); c.stroke()
    for dx, dy, r in [(-120, -430, 110), (40, -480, 130), (170, -420, 110), (-30, -380, 100), (120, -340, 90)]:
        circle(c, dx, dy, r, hexc("8DB255"), 6)
    c.restore()


def presence(c, x, y, t, r=170, a=0.7):
    """イエスさまは姿を描かず、あたたかい光で表す"""
    glow(c, x, y, r * 2.2, (1, 0.93, 0.62), a * 0.7)
    glow(c, x, y, r, (1, 0.97, 0.8), a)
    for i in range(6): sparkle(c, x + math.cos(i + t) * r * 0.9, y + math.sin(i * 1.7 + t) * r * 0.7, 16, t, i)


def tomb(c, x, y, s=1.0, open_=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-260, 0); c.curve_to(-260, -300, 260, -300, 260, 0); c.close_path(); stroke_fill(c, hexc("C9B79A"), 6)
    c.new_path(); c.arc(0, -10, 100, math.pi, 2 * math.pi); c.close_path(); stroke_fill(c, hexc("3A3328"), 5)
    if not open_:
        circle(c, 0, -90, 110, hexc("A89A80"), 6)
    else:
        circle(c, 230, -90, 110, hexc("A89A80"), 6)
    c.restore()


def road(c, base=1160, col=hexc("E3D3B5")):
    c.new_path(); c.move_to(W / 2 - 60, base); c.line_to(W / 2 + 60, base); c.line_to(W / 2 + 380, 1960); c.line_to(W / 2 - 380, 1960); c.close_path()
    c.set_source_rgb(*col); c.fill()


def signpost(c, x, y, labels):
    rrect(c, x - 12, y - 360, 24, 360, 8); stroke_fill(c, hexc("9C734C"), 5)
    for i, (lab, d) in enumerate(labels):
        yy = y - 330 + i * 90
        c.new_path()
        if d > 0:
            c.move_to(x, yy); c.line_to(x + 210, yy); c.line_to(x + 250, yy + 32); c.line_to(x + 210, yy + 64); c.line_to(x, yy + 64)
        else:
            c.move_to(x, yy); c.line_to(x - 210, yy); c.line_to(x - 250, yy + 32); c.line_to(x - 210, yy + 64); c.line_to(x, yy + 64)
        c.close_path(); stroke_fill(c, hexc("F6E2B4"), 5)
        text_c(c, lab, x + d * 115, yy + 46, 32, INK)


def basket(c, x, y, s=1.0, n_bread=5, n_fish=2, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-120, -60); c.line_to(120, -60); c.line_to(95, 30); c.line_to(-95, 30); c.close_path(); stroke_fill(c, hexc("D9A35F"), 6)
    for i in range(n_bread):
        ellipse(c, -80 + i * 40, -70 - (i % 2) * 14, 30, 20, hexc("E8C07A"), 4)
    for i in range(n_fish):
        small_fish(c, -30 + i * 70, -110, 0.9, hexc("9FB8C8"), t, flip=i == 1)
    c.restore()


def crowd(c, base, t, n=9, s=0.7, seed=3, sad=False):
    import random
    rnd = random.Random(seed)
    cols = [SHIRT, SHIRT2, SHIRT3, hexc("D9B98A"), hexc("B9A3D3"), hexc("9FC7C2")]
    for i in range(n):
        x = 80 + i * (W - 160) / max(1, n - 1) + rnd.uniform(-20, 20)
        person(c, x, base + rnd.uniform(-20, 20), s * rnd.uniform(0.9, 1.05), cols[i % len(cols)], t=t, hair=HAIR if i % 3 else hexc("6A4A30"), sad=sad)


def tie(c, x, y, s=1.0, col=hexc("2F4A3A")):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-10, -118); c.line_to(10, -118); c.line_to(16, -40); c.line_to(0, -22); c.line_to(-16, -40); c.close_path(); stroke_fill(c, col, 4)
    c.restore()


def worker(c, x, y, s, col=SHIRT, t=0, sad=False, arm=0.0, hair=HAIR, tiecol=hexc("2F4A3A")):
    person(c, x, y, s, col, t=t, sad=sad, arm=arm, hair=hair)
    if tiecol: tie(c, x, y, s, tiecol)


def bridge_card(c, t, small="聖書にも、", big="同じような人がいる", y=820):
    """今の話 → 聖書の話 へ切りかわる合図"""
    a = ease(t / 0.35)
    c.set_source_rgba(*GREEN, 0.92 * a); c.paint()
    text_c(c, small, W / 2, y - 120, 56, CREAM, alpha=a)
    text_c(c, big, W / 2, y, 84, hexc("F3D36B"), 'black', alpha=a)
