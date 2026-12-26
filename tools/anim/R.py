"""ノアの方舟アニメーション（縦 1080x1920, 30fps）
使い方: python3 render.py            → 全場面を描いて join
        python3 render.py still s5 3.0 → s5 の 3.0 秒目を PNG で1枚
"""
import cairocffi as cairo, math, json, sys, subprocess, os, random

W, H, FPS = 1080, 1920, 30
T = json.load(open("timing.json")) if os.path.exists("timing.json") else {}
INK = (0.165, 0.149, 0.133)
CREAM = (0.965, 0.945, 0.906)
GREEN = (0.184, 0.290, 0.227)
HULL = (0.788, 0.545, 0.353)
HULL2 = (0.690, 0.455, 0.263)
CAB = (0.945, 0.867, 0.722)
PINK = (0.914, 0.549, 0.510)
JP = "Noto Sans CJK JP"


def hexc(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def lerp(a, b, t): return a + (b - a) * t


def mix(c1, c2, t): return tuple(lerp(a, b, t) for a, b in zip(c1, c2))


# ---------------- 基本の形 ----------------
def stroke_fill(c, fill, lw=6, stroke=True):
    if isinstance(fill, cairo.Pattern): c.set_source(fill)
    else: c.set_source_rgb(*fill)
    if stroke:
        c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    else:
        c.fill()


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def circle(c, x, y, r, fill, lw=5, stroke=True):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); stroke_fill(c, fill, lw, stroke)


def ellipse(c, x, y, rx, ry, fill, lw=5, stroke=True, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    stroke_fill(c, fill, lw, stroke)


def sky(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.paint()


def cloud(c, x, y, s, col, alpha=1.0):
    c.save(); c.push_group()
    for dx, dy, r in [(-60, 10, 45), (-15, -20, 60), (40, -5, 50), (80, 15, 38), (0, 20, 50)]:
        c.new_path(); c.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); c.set_source_rgb(*col); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(alpha); c.restore()


def waves(c, base, t, col, amp=14, speed=1.0, outline=None):
    c.new_path(); c.move_to(0, H)
    for x in range(0, W + 21, 20):
        c.line_to(x, base + amp * math.sin(x / 70 + t * 2.2 * speed))
    c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill_preserve()
    if outline:
        c.new_path()
        for x in range(0, W + 21, 20):
            yy = base + amp * math.sin(x / 70 + t * 2.2 * speed)
            (c.move_to if x == 0 else c.line_to)(x, yy)
        c.set_source_rgb(*outline); c.set_line_width(6); c.stroke()
    c.new_path()


def sun(c, x, y, r, t):
    c.save(); c.translate(x, y); c.rotate(t * 0.3)
    c.set_source_rgba(1, 0.85, 0.4, 0.35)
    for i in range(12):
        c.rotate(math.pi / 6); c.new_path(); c.move_to(r + 12, -8); c.line_to(r + 50, 0); c.line_to(r + 12, 8); c.close_path(); c.fill()
    c.restore(); circle(c, x, y, r, hexc("F3D36B"), 5, False)


def rainbow(c, cx, cy, r, prog, alpha=1.0):
    cols = ["E98C82", "F2B35E", "F3D36B", "9CC48A", "7FB5C8", "A99BD1"]
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, h in enumerate(cols):
        rr = r - i * 26
        c.new_path(); c.arc(cx, cy, rr, math.pi, math.pi + math.pi * ease(prog))
        c.set_source_rgba(*hexc(h), alpha); c.set_line_width(26); c.stroke()
    c.restore()


# ---------------- 方舟 ----------------
def ark(c, x, y, s=1.0, rot=0.0, build=1.0, door=False, windows=None, t=0):
    """x,y = 船底の中心。build: 0→1 で下から組み上がる"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if build < 1.0:
        c.rectangle(-400, -600 + (1 - build) * 560, 800, 700); c.clip()
    # 小屋
    rrect(c, -150, -330, 300, 150, 18); stroke_fill(c, CAB, 8)
    c.new_path(); c.move_to(-185, -320); c.line_to(0, -420); c.line_to(185, -320); c.close_path(); stroke_fill(c, GREEN, 8)
    wins = windows if windows is not None else [None, None, None]
    for i, wx in enumerate([-90, 0, 90]):
        circle(c, wx, -258, 34, hexc("DCEBEF"), 7)
        if wins[i]:
            c.save(); c.new_path(); c.arc(wx, -258, 31, 0, 2 * math.pi); c.clip()
            wins[i](c, wx, -250, 0.9, t); c.restore()
            circle(c, wx, -258, 34, (0, 0, 0), 7, True) if False else None
            c.new_path(); c.arc(wx, -258, 34, 0, 2 * math.pi); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    # 船体
    c.new_path(); c.move_to(-330, -190); c.line_to(330, -190)
    c.curve_to(310, -60, 180, 0, 0, 0); c.curve_to(-180, 0, -310, -60, -330, -190); c.close_path()
    stroke_fill(c, HULL, 9)
    c.set_source_rgb(*HULL2); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for yy, w in [(-140, 290), (-90, 250), (-45, 180)]:
        c.new_path(); c.move_to(-w, yy); c.line_to(w, yy); c.stroke()
    if door:
        rrect(c, -230, -178, 84, 112, 14); stroke_fill(c, hexc("4A3426"), 7)
    c.restore()


# ---------------- 人と動物 ----------------
def person(c, x, y, s, robe, beard=False, t=0, walk=False, arm=0.0, hammer=False, hair=None, sad=False):
    bob = abs(math.sin(t * 7)) * 6 if walk else 0
    c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.scale(1, 0.2); c.new_path(); c.arc(0, 0, 58, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, 0.12); c.fill(); c.restore()
    c.save(); c.translate(x, y - bob); c.scale(s, s)
    # からだ（ローブ）
    c.new_path(); c.move_to(-48, 0); c.line_to(48, 0); c.curve_to(44, -70, 34, -120, 0, -125); c.curve_to(-34, -120, -44, -70, -48, 0); c.close_path()
    stroke_fill(c, robe, 6)
    # 腕
    c.save(); c.translate(30, -95); c.rotate(-0.4 - arm)
    rrect(c, -10, 0, 20, 62, 10); stroke_fill(c, robe, 5)
    if hammer:
        c.set_source_rgb(*HULL2); c.rectangle(-4, 50, 8, 52); c.fill()
        rrect(c, -22, 92, 44, 24, 5); stroke_fill(c, hexc("9AA3A8"), 5)
    c.restore()
    # 頭
    circle(c, 0, -160, 44, hexc("F5D3B3"), 6)
    if hair:
        c.new_path(); c.arc(0, -168, 45, math.pi * 1.05, math.pi * 1.95); c.close_path(); stroke_fill(c, hair, 5)
    WHITE = (0.97, 0.97, 0.95)
    if beard:
        circle(c, -42, -172, 14, WHITE, 4); circle(c, 42, -172, 14, WHITE, 4)
        c.new_path(); c.move_to(-40, -150); c.curve_to(-38, -110, -16, -92, 0, -90); c.curve_to(16, -92, 38, -110, 40, -150)
        c.curve_to(24, -136, -24, -136, -40, -150); c.close_path(); stroke_fill(c, WHITE, 5)
        ellipse(c, -11, -142, 13, 7, WHITE, 3, rot=0.2); ellipse(c, 11, -142, 13, 7, WHITE, 3, rot=-0.2)
    circle(c, -15, -168, 5, INK, 0, False); circle(c, 15, -168, 5, INK, 0, False)
    if not beard and sad:
        c.new_path(); c.arc(0, -138, 12, 1.2 * math.pi, 1.8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.new_path(); c.move_to(-26, -182); c.line_to(-8, -186); c.move_to(26, -182); c.line_to(8, -186); c.stroke()
    elif not beard:
        c.new_path(); c.arc(0, -158, 12, 0.2 * math.pi, 0.8 * math.pi); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    ellipse(c, -28, -154, 9, 5, PINK, 0, False); ellipse(c, 28, -154, 9, 5, PINK, 0, False)
    c.restore()


def legs(c, xs, base, t, col, h=34):
    for i, lx in enumerate(xs):
        k = math.sin(t * 9 + i * math.pi) * 6
        rrect(c, lx - 8 + k * 0.4, base - 4, 16, h + k * 0.2, 7); stroke_fill(c, col, 4)


def eye(c, x, y, r=4.5):
    circle(c, x, y, r, INK, 0, False); circle(c, x - 1.2, y - 1.5, 1.4, (1, 1, 1), 0, False)


def sheep(c, x, y, s, t, walk=True):
    c.save(); c.translate(x, y - (abs(math.sin(t * 9)) * 5 if walk else 0)); c.scale(s, s)
    legs(c, [-25, 22], 0, t if walk else 0, hexc("5C554C"))
    for dx, dy in [(-30, -30), (0, -42), (30, -30), (-38, -8), (38, -8), (0, -10)]:
        circle(c, dx, dy, 26, (1, 1, 1), 4)
    ellipse(c, 48, -40, 20, 24, hexc("5C554C"), 4)
    eye(c, 44, -44, 3.5); eye(c, 56, -44, 3.5)
    c.restore()


def elephant(c, x, y, s, t, walk=True):
    c.save(); c.translate(x, y - (abs(math.sin(t * 7)) * 4 if walk else 0)); c.scale(s, s)
    col = hexc("B8C4CC")
    legs(c, [-40, -12, 18, 42], 0, t if walk else 0, col, 40)
    ellipse(c, 0, -45, 70, 48, col, 5)
    ellipse(c, 58, -70, 28, 34, hexc("9FB0BA"), 5)
    circle(c, 74, -66, 34, col, 5)
    c.new_path(); c.move_to(100, -60); c.curve_to(118, -30, 112, 0, 96, 6)
    c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(13); c.stroke()
    eye(c, 82, -74)
    c.restore()


def giraffe(c, x, y, s, t, walk=True):
    c.save(); c.translate(x, y - (abs(math.sin(t * 8)) * 4 if walk else 0)); c.scale(s, s)
    col = hexc("F3C75F")
    legs(c, [-28, -8, 14, 32], 0, t if walk else 0, col, 52)
    ellipse(c, 0, -60, 48, 30, col, 5)
    c.new_path(); c.move_to(22, -78); c.line_to(52, -190); c.line_to(72, -186); c.line_to(48, -70); c.close_path(); stroke_fill(c, col, 5)
    ellipse(c, 72, -200, 30, 20, col, 5, rot=0.25)
    for sx, sy in [(-12, -62), (14, -54), (40, -110), (52, -150), (-24, -50)]:
        circle(c, sx, sy, 7, hexc("C9843E"), 0, False)
    c.set_source_rgb(*INK); c.set_line_width(5)
    for ox in (60, 76):
        c.new_path(); c.move_to(ox, -214); c.line_to(ox - 2, -236); c.stroke(); circle(c, ox - 2, -238, 6, hexc("C9843E"), 0, False)
    eye(c, 80, -204)
    c.restore()


def rabbit(c, x, y, s, t, walk=True):
    hop = abs(math.sin(t * 6)) * 22 if walk else 0
    c.save(); c.translate(x, y - hop); c.scale(s, s)
    ellipse(c, 0, -28, 34, 28, (1, 1, 1), 4)
    for ex in (18, 34):
        ellipse(c, ex, -88, 9, 26, (1, 1, 1), 4, rot=0.15)
    circle(c, 30, -52, 22, (1, 1, 1), 4)
    eye(c, 36, -56, 3.5); ellipse(c, 42, -46, 5, 3, PINK, 0, False)
    c.restore()


def lion(c, x, y, s, t, walk=True):
    c.save(); c.translate(x, y - (abs(math.sin(t * 8)) * 5 if walk else 0)); c.scale(s, s)
    col = hexc("F6CF7A")
    legs(c, [-30, -8, 16, 36], 0, t if walk else 0, col, 36)
    ellipse(c, 0, -42, 52, 30, col, 5)
    circle(c, 56, -62, 40, hexc("E3A04B"), 5)
    circle(c, 60, -60, 26, col, 4)
    eye(c, 52, -66, 3.5); eye(c, 70, -66, 3.5)
    c.restore()


def head_sheep(c, x, y, s, t):
    for dx, dy in [(-18, -14), (0, -22), (18, -14)]:
        circle(c, x + dx * s, y + dy * s, 13 * s, (1, 1, 1), 3)
    ellipse(c, x, y + 4 * s, 16 * s, 18 * s, hexc("5C554C"), 3); eye(c, x - 6 * s, y, 2.5); eye(c, x + 6 * s, y, 2.5)


def head_rabbit(c, x, y, s, t):
    ellipse(c, x - 8 * s, y - 26 * s, 6 * s, 16 * s, (1, 1, 1), 3); ellipse(c, x + 8 * s, y - 26 * s, 6 * s, 16 * s, (1, 1, 1), 3)
    circle(c, x, y + 2 * s, 18 * s, (1, 1, 1), 3); eye(c, x - 6 * s, y, 2.5); eye(c, x + 6 * s, y, 2.5)


def head_lion(c, x, y, s, t):
    circle(c, x, y, 26 * s, hexc("E3A04B"), 3); circle(c, x, y + 2 * s, 17 * s, hexc("F6CF7A"), 3); eye(c, x - 6 * s, y, 2.5); eye(c, x + 6 * s, y, 2.5)


def head_eleph(c, x, y, s, t):
    ellipse(c, x - 20 * s, y, 12 * s, 16 * s, hexc("9FB0BA"), 3); ellipse(c, x + 20 * s, y, 12 * s, 16 * s, hexc("9FB0BA"), 3)
    circle(c, x, y, 19 * s, hexc("B8C4CC"), 3); eye(c, x - 7 * s, y - 3 * s, 2.5); eye(c, x + 7 * s, y - 3 * s, 2.5)


def dove(c, x, y, s, t, branch=False, flap=True, face_left=False, col=None, item=None):
    body = col or (1, 1, 1); wing = col or hexc("EEF2F4"); beak = hexc("3A3A3A") if col else hexc("F2A65A")
    c.save(); c.translate(x, y); c.scale(-s if face_left else s, s)
    ellipse(c, 0, 0, 44, 26, body, 5)
    c.new_path(); c.move_to(-36, -4); c.line_to(-68, -18); c.line_to(-62, 10); c.close_path(); stroke_fill(c, body, 5)
    a = math.sin(t * 14) * 0.7 if flap else 0.2
    c.save(); c.translate(-6, -10); c.rotate(-0.4 + a)
    c.new_path(); c.move_to(0, 0); c.curve_to(-10, -50, -40, -64, -46, -60); c.curve_to(-30, -30, -18, -8, 0, 0); c.close_path(); stroke_fill(c, wing, 5)
    c.restore()
    circle(c, 38, -14, 20, body, 5)
    c.new_path(); c.move_to(55, -18); c.line_to(72, -12); c.line_to(55, -6); c.close_path(); stroke_fill(c, beak, 4)
    if col:
        circle(c, 42, -18, 5, (1, 1, 1), 0, False); circle(c, 43, -18, 2.6, INK, 0, False)
    else:
        eye(c, 42, -18, 3.5)
    if branch:
        c.set_source_rgb(*hexc("5E7A3A")); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(66, -10); c.curve_to(80, -4, 96, -2, 112, -12); c.stroke()
        for lx, ly, r in [(80, -14, -0.6), (92, 0, 0.5), (104, -20, -0.7), (112, -4, 0.4)]:
            ellipse(c, lx, ly, 11, 5, hexc("8DB255"), 0, False, rot=r)
    if item == "bread":
        ellipse(c, 84, -6, 22, 13, hexc("D9A35F"), 4)
        c.set_source_rgb(*hexc("B07A3A")); c.set_line_width(3)
        for dx in (-8, 2, 12): c.new_path(); c.move_to(84 + dx, -14); c.line_to(80 + dx, 0); c.stroke()
    c.restore()


# ---------------- 文字 ----------------
def text_c(c, s, cx, y, size, col=INK, weight=cairo.FONT_WEIGHT_BOLD, alpha=1.0, lh=1.35):
    if weight == 'black':
        c.select_font_face(JP + " Black", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    else:
        c.select_font_face(JP, cairo.FONT_SLANT_NORMAL, weight)
    c.set_font_size(size)
    for i, line in enumerate(s.split("\n")):
        ext = c.text_extents(line)
        c.move_to(cx - ext[4] / 2, y + i * size * lh); c.set_source_rgba(*col, alpha); c.show_text(line)


CAP = {
 "s1": (["ノアの方舟。", "どんなお話か、知ってる？"], "Noah's Ark — do you know the story?"),
 "s2": (["むかし、世界は\n争いや悪いことでいっぱいに。", "神さまは、それを見て\n心を痛めました。"], "Long ago, the world was full of wrong. It grieved God's heart."),
 "s3": (["でも、ノアという人は", "神さまといっしょに\n歩んでいました。"], "But Noah walked with God."),
 "s4": (["神さまはノアに言いました。", "「大きな方舟を\n作りなさい。」"], "God told Noah, “Make a great ark.”"),
 "s5": (["ノアは、家族と", "動物たちを2匹ずつ\n方舟に乗せました。"], "Noah brought his family, and the animals two by two."),
 "s6": (["そして、雨がふりはじめました。", "40日40夜、\n雨はふりつづけました。"], "Then rain fell for forty days and forty nights."),
 "s7": (["雨がやんで、\nノアはハトを放しました。", "ハトは、オリーブの葉を\nくわえて帰ってきました。"], "When the rain stopped, the dove came back with an olive leaf."),
 "s8": (["神さまは空に虹をかけて\n約束しました。", "「もう二度と、洪水で\n世界をほろぼさない。」"], "God set a rainbow in the sky as a promise."),
 "s9": (["あらしの中でも、\n神さまは見すてない。", "雨のあとには、\n虹が出る。"], "Even in the storm, God does not let go. After the rain comes a rainbow."),
}


def caption(c, k, t):
    jp, en = CAP[k]; m = T[k]["marks"]
    idx = 0 if t < m[0] + 0.15 else 1
    line = jp[idx]
    start = 0.35 if idx == 0 else m[0] + 0.15
    a = ease((t - start) / 0.25)
    n = line.count("\n") + 1
    bh = 60 + n * 74 + 56
    y0 = 1330
    c.save(); rrect(c, 70, y0, W - 140, bh, 36); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); c.restore()
    text_c(c, line, W / 2, y0 + 30 + 58 + (1 - a) * 12, 56, INK, alpha=a)
    text_c(c, en, W / 2, y0 + bh - 34, 28, hexc("5C554C"), cairo.FONT_WEIGHT_NORMAL)


def header(c, k):
    rrect(c, W / 2 - 200, 200, 400, 64, 32); c.set_source_rgba(*GREEN, 0.92); c.fill()
    text_c(c, "ノアの方舟｜創世記", W / 2, 245, 30, CREAM)


# ---------------- 場面 ----------------
def s1(c, t, d):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7"))
    sun(c, 860, 470, 70, t)
    rainbow(c, W / 2, 1100, 430, min(1, t / 2.2), 0.9)
    cloud(c, 230, 520, 1.0, (1, 1, 1)); cloud(c, 820, 700, 0.8, (1, 1, 1))
    waves(c, 1060, t, hexc("A9D3E0"), outline=hexc("7FB5C8"))
    ark(c, W / 2, 1110 + math.sin(t * 2) * 8, 1.0, math.sin(t * 1.6) * 0.03,
        windows=[head_sheep, head_lion, head_rabbit], t=t)
    waves(c, 1110, t + 1, hexc("8FC3D6"), amp=12)
    a = ease((t - 0.2) / 0.5)
    text_c(c, "ノアの方舟", W / 2, 420 + (1 - a) * 30, 118, GREEN, 'black', alpha=a)
    text_c(c, "って、どんなお話？", W / 2, 530 + (1 - a) * 30, 64, INK, alpha=a)


def s2(c, t, d):
    k = ease(t / d)
    sky(c, mix(hexc("C9C6CF"), hexc("A8A4B0"), k), hexc("E9E3DA"))
    cloud(c, 260 + t * 10, 420, 1.3, hexc("8E8A96"), 0.9); cloud(c, 780 - t * 8, 520, 1.1, hexc("9D99A6"), 0.9)
    c.set_source_rgb(*hexc("D8D2C6")); c.rectangle(0, 1100, W, 300); c.fill()
    for i, (hx, hh) in enumerate([(160, 120), (330, 160), (520, 110), (700, 170), (890, 130)]):
        rrect(c, hx - 70, 1100 - hh, 140, hh, 8); stroke_fill(c, hexc("B9B2A6"), 5)
        c.new_path(); c.move_to(hx - 84, 1100 - hh + 6); c.line_to(hx, 1100 - hh - 60); c.line_to(hx + 84, 1100 - hh + 6); c.close_path(); stroke_fill(c, hexc("8E8A96"), 5)
        rrect(c, hx - 20, 1100 - hh + 40, 40, 40, 6); stroke_fill(c, hexc("6E6A76"), 4)
    # ハート（あとから痛む）
    hp = ease((t - T["s2"]["marks"][0]) / 0.8)
    hx, hy, hs = W / 2, 760, 1.0 + math.sin(t * 3) * 0.02
    c.save(); c.translate(hx, hy); c.scale(hs * 2.2, hs * 2.2)
    c.new_path(); c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -32); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path()
    stroke_fill(c, mix(PINK, hexc("C98E8A"), hp), 3)
    if hp > 0:
        c.set_source_rgba(*INK, hp); c.set_line_width(3); c.new_path(); c.move_to(2, -30); c.line_to(-6, -14); c.line_to(6, -4); c.line_to(-2, 12); c.stroke()
    c.restore()
    if hp > 0:
        ty = 860 + ((t - T["s2"]["marks"][0]) * 60) % 80
        c.save(); c.translate(W / 2 + 70, ty); c.new_path(); c.move_to(0, -18); c.curve_to(12, 0, 12, 14, 0, 14); c.curve_to(-12, 14, -12, 0, 0, -18)
        c.set_source_rgba(*hexc("7FB5C8"), hp); c.fill(); c.restore()


def beams(c, t, alpha=0.35):
    for i in range(5):
        a = -0.35 + i * 0.17 + math.sin(t * 0.8 + i) * 0.02
        c.save(); c.translate(W / 2, -80); c.rotate(a)
        g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgba(0, 1, 0.93, 0.7, alpha); g.add_color_stop_rgba(1, 1, 0.93, 0.7, 0)
        c.new_path(); c.move_to(-30, 0); c.line_to(30, 0); c.line_to(110, 1400); c.line_to(-110, 1400); c.close_path(); c.set_source(g); c.fill()
        c.restore()


def ground(c, y, col=hexc("BFD9A8"), line=hexc("9CC48A")):
    c.new_path(); c.move_to(0, y + 20); c.curve_to(300, y - 30, 700, y + 40, W, y); c.line_to(W, H); c.line_to(0, H); c.close_path()
    c.set_source_rgb(*col); c.fill()


def s3(c, t, d):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7"))
    beams(c, t, 0.4)
    ground(c, 1130)
    for fx in (140, 300, 820, 960):
        circle(c, fx, 1190 + (fx % 3) * 20, 12, hexc("F3D36B"), 3); circle(c, fx, 1190 + (fx % 3) * 20, 5, hexc("E3A04B"), 0, False)
    x = lerp(300, 620, ease(t / d))
    person(c, x, 1180, 1.6, hexc("8C6A4F"), beard=True, t=t, walk=True)
    for i in range(6):
        sx = 200 + i * 140 + math.sin(t + i) * 10; sy = 560 + (i % 3) * 120 + math.sin(t * 2 + i) * 14
        c.save(); c.translate(sx, sy); c.rotate(t * 0.5 + i); c.set_source_rgba(1, 0.86, 0.45, 0.7)
        c.new_path(); c.move_to(0, -14); c.line_to(4, -4); c.line_to(14, 0); c.line_to(4, 4); c.line_to(0, 14); c.line_to(-4, 4); c.line_to(-14, 0); c.line_to(-4, -4); c.close_path(); c.fill(); c.restore()


def s4(c, t, d):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7"))
    cloud(c, 230, 480, 0.9, (1, 1, 1)); cloud(c, 850, 400, 0.7, (1, 1, 1))
    ground(c, 1150)
    m = T["s4"]["marks"][0]
    b = ease((t - m + 0.3) / (d - m - 0.4))
    ark(c, 600, 1180, 0.95, 0, build=max(0.04, b))
    # 足場の木材
    for i in range(3):
        rrect(c, 80 + i * 18, 1130 - i * 22, 200, 20, 6); stroke_fill(c, HULL, 4)
    sw = max(0.0, math.sin(t * 9)) * 0.9
    person(c, 220, 1260, 1.3, hexc("8C6A4F"), beard=True, t=t, arm=sw - 0.6, hammer=True)
    if b > 0 and b < 1 and math.sin(t * 9) > 0.85:
        text_c(c, "トン", 330, 1020, 56, hexc("E3A04B"), 'black')
    if t < m + 0.2:
        a = 1 - ease((t - m) / 0.3) if t > m else ease((t - 0.3) / 0.4)
        c.save(); rrect(c, 260, 620, 560, 120, 60); c.set_source_rgba(1, 1, 1, 0.85 * a); c.fill(); c.restore()
        text_c(c, "ノア、", W / 2, 700, 60, GREEN, alpha=a)


def s5(c, t, d):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7"))
    cloud(c, 820, 420, 0.8, (1, 1, 1)); cloud(c, 200, 520, 0.7, (1, 1, 1))
    ground(c, 1150)
    m = T["s5"]["marks"][0]
    prog = ease((t - m + 0.8) / (d - m - 0.2))
    inside = int(prog * 9)
    ark(c, 700, 1130, 0.9, door=True,
        windows=[head_sheep if inside >= 2 else None, head_rabbit if inside >= 4 else None, head_eleph if inside >= 8 else None], t=t)
    # 坂（スロープ）
    c.new_path(); c.move_to(470, 1010); c.line_to(540, 1010); c.line_to(420, 1235); c.line_to(300, 1235); c.close_path(); stroke_fill(c, HULL, 6)
    c.set_source_rgb(*HULL2); c.set_line_width(4)
    for i in range(1, 5):
        f = i / 5; c.new_path(); c.move_to(lerp(470, 300, f), lerp(1010, 1235, f)); c.line_to(lerp(540, 420, f), lerp(1010, 1235, f)); c.stroke()
    # 家族（右で見守る）
    fa = ease(t / 0.6)
    for i, (px, col, hair) in enumerate([(790, hexc("8C6A4F"), None), (885, hexc("C98E8A"), hexc("6B4A33")), (965, hexc("7FA0B8"), hexc("3E2E22"))]):
        c.save(); c.push_group()
        person(c, px, 1295, 1.0 if i == 0 else 0.85, col, beard=(i == 0), t=t, hair=hair, arm=(0.9 + math.sin(t * 5) * 0.3) if i == 0 else 0)
        c.pop_group_to_source(); c.paint_with_alpha(fa); c.restore()
    # 2匹ずつ行進 → 坂をのぼって中へ
    animals = [(sheep, 0.6), (sheep, 0.6), (rabbit, 0.7), (rabbit, 0.7), (giraffe, 0.55), (giraffe, 0.55), (elephant, 0.55), (elephant, 0.55)]
    for i, (fn, s) in enumerate(animals):
        pos = prog * 1600 - i * 150          # 進んだ距離
        if pos < 0: x, y = -140 + pos, 1290 + (i % 2) * 30
        elif pos < 400: x, y = -140 + pos, 1290 + (i % 2) * 30
        elif pos < 650:
            f = (pos - 400) / 250; x, y = lerp(260, 470, f), lerp(1250, 1015, f)
        else: continue
        if x < -200: continue
        fn(c, x, y, s, t + i * 0.3)


def rain(c, t, n=90, alpha=0.6):
    rnd = random.Random(3)
    c.set_source_rgba(*hexc("6E8FA8"), alpha); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        x0 = rnd.uniform(-100, W); sp = rnd.uniform(900, 1300); ph = rnd.uniform(0, 3000)
        y = (ph + t * sp) % (H + 200) - 100; x = x0 + (y * 0.15)
        c.new_path(); c.move_to(x, y); c.line_to(x + 7, y + 44); c.stroke()


def s6(c, t, d):
    k = ease(t / d)
    sky(c, mix(hexc("9AA6B4"), hexc("6F7C8E"), k), mix(hexc("C9D2DA"), hexc("9DAAB6"), k))
    cloud(c, 200 + t * 6, 330, 1.5, hexc("7A8594")); cloud(c, 760 - t * 5, 400, 1.3, hexc("8794A3")); cloud(c, 480, 260, 1.2, hexc("6D7887"))
    level = lerp(1320, 1080, k)
    rain(c, t, 110)
    waves(c, level - 10, t, hexc("6FA3BA"), amp=18, speed=1.4)
    lift = ease((t - 1.2) / 2.5)
    ark(c, W / 2, lerp(1240, level + 50, lift) + math.sin(t * 2.2) * 10 * lift, 0.95, math.sin(t * 1.7) * 0.06 * lift)
    waves(c, level + 40, t + 2, hexc("5C8FA8"), amp=16, speed=1.6)
    rain(c, t + 5, 40, 0.45)
    # 日数カウンター
    if t > T["s6"]["marks"][0] - 0.2:
        a = ease((t - T["s6"]["marks"][0] + 0.2) / 0.4)
        n = int(min(40, max(1, (t - T["s6"]["marks"][0]) / (d - T["s6"]["marks"][0] - 0.8) * 40)))
        c.save(); rrect(c, W / 2 - 170, 560, 340, 150, 30); c.set_source_rgba(1, 1, 1, 0.85 * a); c.fill(); c.restore()
        text_c(c, f"{n}日目", W / 2, 662, 80, hexc("4F6E8C"), 'black', alpha=a)


def s7(c, t, d):
    k = ease(t / 2.0)
    sky(c, mix(hexc("9DAAB6"), hexc("BFE0EE"), k), mix(hexc("C9D2DA"), hexc("F6F1E7"), k))
    sun(c, 860, 460, 70 * k + 1, t)
    cloud(c, 230 - t * 20, 420, 1.1, (1, 1, 1), 0.6 + 0.4 * k)
    waves(c, 1090, t, hexc("A9D3E0"), amp=10, speed=0.7, outline=hexc("7FB5C8"))
    ark(c, W / 2, 1150 + math.sin(t * 1.6) * 6, 0.95, math.sin(t * 1.2) * 0.02, windows=[head_sheep, None, head_rabbit], t=t)
    waves(c, 1140, t + 1, hexc("8FC3D6"), amp=9, speed=0.8)
    m = T["s7"]["marks"][0]
    # 1回目：飛んでいく  2回目：枝をもって帰る
    if t < m + 0.6:
        p = ease((t - 1.0) / (m - 0.6))
        if p > 0:
            x = lerp(540, 1250, p); y = 880 - math.sin(p * math.pi) * 380
            dove(c, x, y, 1.1, t)
    else:
        p = ease((t - m - 0.6) / (d - m - 1.6))
        x = lerp(-150, 640, p); y = 520 + math.sin(p * math.pi) * -120 + p * 200
        dove(c, x, y, 1.25, t, branch=True, flap=p < 0.98)


def mountain(c):
    c.new_path(); c.move_to(-50, 1500); c.line_to(300, 980); c.curve_to(380, 900, 520, 880, 600, 960); c.line_to(1150, 1500); c.close_path()
    stroke_fill(c, hexc("9CC48A"), 6)
    c.new_path(); c.move_to(650, 1500); c.line_to(900, 1140); c.line_to(1180, 1500); c.close_path(); stroke_fill(c, hexc("B5D49B"), 6)


def s8(c, t, d):
    sky(c, hexc("BFE0EE"), hexc("F6F1E7"))
    sun(c, 900, 360, 60, t)
    m = T["s8"]["marks"][0]
    rainbow(c, W / 2, 1180, 560, ease((t - 0.8) / 3.0))
    cloud(c, 180, 620, 0.9, (1, 1, 1)); cloud(c, 900, 700, 0.7, (1, 1, 1))
    mountain(c)
    ark(c, 450, 1010, 0.6, -0.05)
    person(c, 690, 1210, 0.95, hexc("8C6A4F"), beard=True, t=t, arm=0.9 + math.sin(t * 5) * 0.3)
    sheep(c, 820, 1260, 0.55, t, walk=False); rabbit(c, 920, 1270, 0.6, t, walk=True)
    dove(c, 780, 820 + math.sin(t * 2) * 12, 0.7, t)
    if t > m:
        a = ease((t - m) / 0.6)
        for i in range(8):
            ang = i * math.pi / 4 + t * 0.5
            circle(c, W / 2 + math.cos(ang) * (420 + 20 * math.sin(t * 3 + i)), 700 + math.sin(ang) * 200, 7, hexc("F3D36B"), 0, False) if a > 0 else None


def s9(c, t, d):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7"))
    rainbow(c, W / 2, 1150, 470, 1.0, 0.95)
    cloud(c, 210, 1140, 1.0, (1, 1, 1)); cloud(c, 870, 1140, 1.0, (1, 1, 1))
    waves(c, 1200, t, hexc("A9D3E0"), amp=10, speed=0.6, outline=hexc("7FB5C8"))
    ark(c, W / 2, 1230 + math.sin(t * 1.6) * 6, 0.62, math.sin(t * 1.2) * 0.02, windows=[head_lion, head_sheep, head_eleph], t=t)
    waves(c, 1235, t + 1, hexc("8FC3D6"), amp=8, speed=0.7)
    dove(c, 300, 560 + math.sin(t * 2) * 10, 0.8, t, branch=True)
    end = d - 2.0
    if t > end:
        a = ease((t - end) / 0.5)
        c.set_source_rgba(*CREAM, 0.92 * a); c.paint()
        text_c(c, "雨のあとには、\n虹が出る。", W / 2, 760, 84, GREEN, 'black', alpha=a)
        text_c(c, "創世記 6〜9章", W / 2, 1010, 36, hexc("5C554C"), cairo.FONT_WEIGHT_NORMAL, alpha=a)
        c.save(); rrect(c, W / 2 - 240, 1110, 480, 90, 45); c.set_source_rgba(*GREEN, a); c.fill(); c.restore()
        text_c(c, "保存して、また見てね", W / 2, 1170, 36, CREAM, alpha=a)
        # 芽のロゴ
        c.save(); c.translate(W / 2 - 150, 1320); c.set_source_rgba(*GREEN, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(0, 20); c.line_to(0, -10); c.stroke()
        ellipse(c, -16, -16, 18, 10, hexc("BFD9A8"), 0, False, rot=0.3); ellipse(c, 16, -22, 18, 10, hexc("F3D36B"), 0, False, rot=-0.3)
        c.restore()
        text_c(c, "ひといき聖書", W / 2 + 20, 1336, 44, GREEN, 'black', alpha=a)
        return True
    return False


SCENES = [("s1", s1), ("s2", s2), ("s3", s3), ("s4", s4), ("s5", s5), ("s6", s6), ("s7", s7), ("s8", s8), ("s9", s9)]


def draw(k, fn, t, d, surf):
    c = cairo.Context(surf)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    # ゆっくりズーム
    z = 1.0 + 0.035 * (t / d)
    c.save(); c.translate(W / 2, H * 0.45); c.scale(z, z); c.translate(-W / 2, -H * 0.45)
    endcard = fn(c, t, d)
    c.restore()
    if not endcard:
        header(c, k)
        caption(c, k, t)
    # 場面のつなぎ（クリーム色でふわっと）
    fi = 1 - ease(t / 0.35) if k != "s1" else 0
    fo = ease((t - (d - 0.3)) / 0.3) if k != "s9" else 0
    a = max(fi, fo)
    if a > 0:
        c.set_source_rgba(*CREAM, a); c.paint()


def render_scene(k, fn):
    d = T[k]["dur"]; n = int(round(d * FPS))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    tmp = f"seg/{k}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n):
        draw(k, fn, i / FPS, d, surf); surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, f"seg/{k}.mp4")
    return n


if __name__ == "__main__":
    os.makedirs("seg", exist_ok=True); os.makedirs("still", exist_ok=True)
    if len(sys.argv) > 1 and sys.argv[1] == "still":
        k, t = sys.argv[2], float(sys.argv[3]); fn = dict(SCENES)[k]
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); draw(k, fn, t, T[k]["dur"], surf)
        surf.write_to_png(f"still/{k}_{t}.png"); print("ok")
    else:
        want = sys.argv[1:]
        for k, fn in SCENES:
            if want and k not in want: continue
            print(k, render_scene(k, fn), flush=True)
