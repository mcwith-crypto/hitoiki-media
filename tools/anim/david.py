from story import *

TITLE = "ダビデとゴリアテ｜サムエル記上17章"
SLUG = "david_goliath"
END = ("小さくても、\n神さまといっしょなら。", "サムエル記上 17章")
DAV = hexc("9CC48A")
DAVH = hexc("8A5A2B")


def valley(c, t):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); cloud(c, 240, 470, 0.9, (1, 1, 1)); cloud(c, 860, 540, 0.7, (1, 1, 1))
    hills(c, 1120, hexc("D9CDA0"), hexc("C9BB8E"))


def goliath(c, x, y, s, t, fall=0.0):
    c.save(); c.translate(x, y); c.rotate(-fall * 1.45); c.translate(-x, -y)
    # からだ（よろい）
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-24, 24):
        rrect(c, lx - 12, -40, 24, 44, 8); stroke_fill(c, hexc("7A6A58"), 4)
    c.new_path(); c.move_to(-50, -30); c.line_to(50, -30); c.curve_to(48, -100, 36, -130, 0, -134); c.curve_to(-36, -130, -48, -100, -50, -30); c.close_path(); stroke_fill(c, hexc("8E9AA3"), 6)
    c.set_source_rgb(*hexc("6F7A82")); c.set_line_width(4)
    for yy in (-60, -90): c.new_path(); c.move_to(-44, yy); c.line_to(44, yy); c.stroke()
    circle(c, 0, -172, 42, hexc("E8C3A0"), 6)
    c.new_path(); c.arc(0, -180, 46, math.pi, 2 * math.pi); c.close_path(); stroke_fill(c, hexc("A3ADB4"), 6)
    rrect(c, -6, -236, 12, 26, 4); stroke_fill(c, hexc("C8574E"), 4)
    # まゆ（こわい顔だけど、こわすぎない）
    c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(-26, -186); c.line_to(-8, -180); c.move_to(26, -186); c.line_to(8, -180); c.stroke()
    circle(c, -15, -172, 5, INK, 0, False); circle(c, 15, -172, 5, INK, 0, False)
    c.new_path(); c.move_to(-10, -150); c.line_to(10, -150); c.stroke()
    # やり
    c.set_line_width(8); c.set_source_rgb(*HULL2); c.new_path(); c.move_to(64, 0); c.line_to(64, -260); c.stroke()
    c.new_path(); c.move_to(54, -258); c.line_to(64, -290); c.line_to(74, -258); c.close_path(); stroke_fill(c, hexc("A3ADB4"), 3)
    c.restore(); c.restore()


def sling(c, x, y, t, spin=True, s=1.0):
    ang = t * 14 if spin else -0.8
    ex, ey = x + math.cos(ang) * 60 * s, y - 80 * s + math.sin(ang) * 60 * s
    c.set_source_rgb(*INK); c.set_line_width(3); c.new_path(); c.move_to(x, y - 80 * s); c.line_to(ex, ey); c.stroke()
    circle(c, ex, ey, 9 * s, hexc("A3ADB4"), 3)


def s1(c, t, d, m):
    valley(c, t)
    goliath(c, 760, 1260, 2.1, t)
    person(c, 300, 1260, 0.9, DAV, t=t, hair=DAVH)
    a = ease((t - 0.2) / 0.5)
    text_c(c, "ダビデと", W / 2 - 150, 470 + (1 - a) * 30, 72, INK, alpha=a)
    text_c(c, "ゴリアテ", W / 2, 590 + (1 - a) * 30, 116, GREEN, 'black', alpha=a)


def s2(c, t, d, m):
    valley(c, t)
    k = ease(t / 1.4)
    goliath(c, W / 2 + 60, 1260, lerp(1.2, 2.5, k), t)
    if t > m[0]:
        for i, px in enumerate([120, 230, 900, 1000]):
            person(c, px, 1290 + (i % 2) * 20, 0.75, hexc(["7FA0B8", "C98E8A", "B8A57E", "E3A04B"][i]), t=t, hair=hexc("3E2E22"), sad=True)
            c.save(); c.translate(px + math.sin(t * 30 + i) * 2, 0); c.restore()


def s3(c, t, d, m):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1120)
    for i in range(5): sheep(c, 760 + (i % 3) * 90, 1200 + (i // 3) * 60, 0.45, t + i, walk=False)
    x = lerp(100, 420, ease(t / m[0]))
    person(c, x, 1260, 1.05, DAV, t=t, walk=t < m[0], hair=DAVH, arm=1.8 if t > m[0] else 0)
    if t > m[0]:
        speech(c, x, 900, "ぼくが\n行きます！", 52, ease((t - m[0]) / 0.3))


def s4(c, t, d, m):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1060)
    c.new_path(); c.move_to(0, 1200); c.curve_to(300, 1160, 700, 1260, W, 1200); c.line_to(W, 1290); c.curve_to(700, 1340, 300, 1240, 0, 1290); c.close_path()
    c.set_source_rgb(*hexc("A9D3E0")); c.fill()
    if t < m[0] + 0.2:
        rrect(c, 640, 1110, 120, 140, 20); stroke_fill(c, hexc("A3ADB4"), 5)
        text_c(c, "×", 700, 1210, 90, hexc("C8574E"), 'black', alpha=ease((t - 1.0) / 0.4))
    person(c, 400, 1200, 1.1, DAV, t=t, hair=DAVH, arm=0.6 if t < m[0] else 1.2)
    n = 0 if t < m[0] else min(5, int((t - m[0]) / ((d - m[0] - 0.6) / 5)) + 1)
    for i in range(n):
        ellipse(c, 560 + i * 70, 1240, 26, 18, hexc("B8C4CC"), 4)
    if n:
        text_c(c, f"{n}", 700, 1150, 80, GREEN, 'black')


def s5(c, t, d, m):
    valley(c, t)
    goliath(c, 800, 1270, 2.2, t)
    person(c, 260, 1270, 1.0, DAV, t=t, hair=DAVH, arm=0.6)
    sling(c, 300, 1160, t, spin=False)
    if t > m[0]:
        speech(c, 300, 920, "神さまの名によって\nおまえに向かう！", 44, ease((t - m[0]) / 0.3))
    beams(c, t, 0.18)


def s6(c, t, d, m):
    valley(c, t)
    hit = m[0] + 0.6
    fall = ease((t - hit) / 1.2)
    goliath(c, 900, 1235, 2.0, t, fall=fall)
    person(c, 140, 1270, 1.0, DAV, t=t, hair=DAVH, arm=0.6 if t < m[0] else 2.0)
    if t < m[0]:
        sling(c, 180, 1160, t, spin=True)
    elif t < hit:
        p = (t - m[0]) / 0.6
        circle(c, lerp(200, 905, p), lerp(1060, 930, p) - math.sin(p * math.pi) * 80, 12, hexc("A3ADB4"), 4)
    if t > hit and t < hit + 0.5:
        for i in range(6): sparkle(c, 905 + math.cos(i) * 60, 930 + math.sin(i) * 60, 22, t, i, (1, 0.8, 0.3))
    if fall > 0.9:
        a = ease((t - hit - 1.2) / 0.4)
        text_c(c, "ドーン", 640, 960, 80, hexc("E3A04B"), 'black', alpha=a)


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, W / 2, 1260, 1.4, DAV, t=t, hair=DAVH, arm=1.8 + math.sin(t * 3) * 0.15)
    for i in range(8): sparkle(c, 200 + (i * 103) % 700, 600 + (i * 71) % 360, 20, t, i)


SCENES = [
    dict(k="s1", voice=["小さな羊かいと、大きな巨人。", "ダビデと、ゴリアテの、お話です。"], cap=["小さな羊かいと、\n大きな巨人。", "ダビデとゴリアテの\nお話です。"], en="David and Goliath — a small shepherd and a giant.", fn=s1),
    dict(k="s2", voice=["ゴリアテという、とても大きな兵士が、あらわれました。", "みんな、こわくて、だれも戦えませんでした。"], cap=["ゴリアテという、\nとても大きな兵士があらわれました。", "みんな、こわくて\nだれも戦えませんでした。"], en="A giant soldier named Goliath appeared. Everyone was afraid.", fn=s2),
    dict(k="s3", voice=["そこへ来たのは、羊かいの少年、ダビデ。", "ぼくが行きます、と言いました。"], cap=["そこへ来たのは、\n羊かいの少年ダビデ。", "「ぼくが行きます」\nと言いました。"], en="Then came David, a young shepherd. “I will go,” he said.", fn=s3),
    dict(k="s4", voice=["ダビデは、よろいを着ないで、", "川から、なめらかな石を、いつつ、えらびました。"], cap=["ダビデは、\nよろいを着ないで、", "川から、なめらかな石を\n5つえらびました。"], en="He took no armor — just five smooth stones from the stream.", fn=s4),
    dict(k="s5", voice=["ダビデは、言いました。", "わたしは、神さまの名によって、おまえに向かう。"], cap=["ダビデは\n言いました。", "「わたしは神さまの名によって\nおまえに向かう。」"], en="“I come to you in the name of the Lord.”", fn=s5),
    dict(k="s6", voice=["ダビデが、石をなげると、", "石は、ゴリアテのひたいにあたり、ゴリアテは、たおれました。"], cap=["ダビデが\n石をなげると、", "石はゴリアテのひたいにあたり、\nゴリアテはたおれました。"], en="David's stone struck Goliath, and the giant fell.", fn=s6),
    dict(k="s7", voice=["大きな問題の前で、あなたが小さく感じても、", "神さまは、いっしょに、戦ってくれる。"], cap=["大きな問題の前で、\nあなたが小さく感じても、", "神さまは、いっしょに\n戦ってくれる。"], en="When you feel small before big problems, God fights with you.", fn=s7),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, None, 5)
