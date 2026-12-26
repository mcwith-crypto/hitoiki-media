from story import *

TITLE = "帰ってきた息子｜ルカ15章"
SLUG = "prodigal_son"
END = ("どんなに遠くへ行っても、\n帰る場所がある。", "ルカによる福音書 15章11〜32節")
DAD = hexc("8C6A4F")
SON = hexc("E3A04B")
SONH = hexc("3E2E22")


def home_bg(c, t):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); cloud(c, 820, 480, 0.8, (1, 1, 1)); hills(c, 1110)


def road(c):
    c.new_path(); c.move_to(380, 1170); c.curve_to(520, 1300, 700, 1300, W + 50, 1250); c.line_to(W + 50, 1330); c.curve_to(700, 1380, 460, 1360, 300, 1190); c.close_path()
    c.set_source_rgb(*hexc("E6D3B0")); c.fill()


def s1(c, t, d, m):
    home_bg(c, t)
    house(c, 300, 1160, 1.1)
    person(c, 640, 1250, 1.15, DAD, beard=True, t=t, arm=0.3)
    person(c, 820, 1250, 0.95, SON, t=t, hair=SONH)
    a = ease((t - 0.2) / 0.5)
    text_c(c, "帰ってきた", W / 2, 480 + (1 - a) * 30, 70, INK, alpha=a)
    text_c(c, "息子", W / 2, 620 + (1 - a) * 30, 130, GREEN, 'black', alpha=a)


def s2(c, t, d, m):
    home_bg(c, t); road(c)
    house(c, 220, 1160, 1.0)
    person(c, 420, 1250, 1.1, DAD, beard=True, t=t)
    if t < m[0] + 0.3:
        person(c, 600, 1250, 0.95, SON, t=t, hair=SONH, arm=1.0)
        for i in range(4): coin(c, 520 + i * 26, 1080 - abs(math.sin(t * 3 + i)) * 20, 14)
    else:
        k = ease((t - m[0] - 0.3) / (d - m[0] - 0.8))
        x = lerp(600, 1000, k)
        person(c, x, lerp(1250, 1230, k), lerp(0.95, 0.6, k), SON, t=t, walk=True, hair=SONH)
        c.save(); c.translate(x + 30 * lerp(1, 0.6, k), lerp(1150, 1170, k)); c.scale(lerp(1, 0.6, k), lerp(1, 0.6, k)); circle(c, 0, 0, 26, hexc("C9A06A"), 4); c.restore()


def s3(c, t, d, m):
    sky(c, hexc("E6D9F0"), hexc("F6F1E7")); hills(c, 1110, hexc("D9CDB8"), hexc("C9BBA2"))
    person(c, W / 2, 1250, 1.3, SON, t=t, hair=SONH, arm=0.8, sad=t > m[0])
    lost = ease((t - 0.3) / (d - 0.6))
    for i in range(8):
        ang = i / 8 * 2 * math.pi
        r = 80 + lost * 520
        coin(c, W / 2 + math.cos(ang + t) * r, 920 + math.sin(ang + t) * r * 0.5 - lost * 120, 18)
    if t > m[0]:
        a = ease((t - m[0]) / 0.5)
        text_c(c, "0", W / 2, 700, 120, hexc("C8574E"), 'black', alpha=a)


def s4(c, t, d, m):
    sky(c, hexc("E9DCC4"), hexc("F1E6D2")); sun(c, 860, 420, 70, t)
    c.set_source_rgb(*hexc("D8C49A")); c.rectangle(0, 1120, W, 900); c.fill()
    for x in (150, 960):
        c.set_source_rgb(*hexc("9C8660")); c.set_line_width(10); c.new_path(); c.move_to(x, 1120); c.line_to(x, 980); c.stroke()
    rrect(c, 80, 1080, 920, 20, 8); stroke_fill(c, HULL, 4)
    pig(c, 250, 1260, 0.8, t, walk=False); pig(c, 420, 1300, 0.7, t + 1, walk=False); pig(c, 850, 1270, 0.75, t + 2, walk=False)
    person(c, 620, 1260, 1.05, hexc("B8A57E"), t=t, hair=SONH, sad=True)
    if t > m[0]:
        a = ease((t - m[0]) / 0.5)
        text_c(c, "ぐぅ…", 760, 1000, 48, hexc("5C554C"), alpha=a)


def s5(c, t, d, m):
    sky(c, hexc("E9DCC4"), hexc("F1E6D2"))
    c.set_source_rgb(*hexc("D8C49A")); c.rectangle(0, 1120, W, 900); c.fill()
    person(c, 380, 1260, 1.25, hexc("B8A57E"), t=t, hair=SONH, sad=t < m[0])
    a = ease((t - m[0] + 0.2) / 0.5)
    for i, (bx, by, r) in enumerate([(470, 960, 14), (520, 900, 20)]):
        circle(c, bx, by, r, (1, 1, 1), 4) if a > 0 else None
    if a > 0:
        c.save(); c.push_group()
        ellipse(c, 720, 720, 260, 190, (1, 1, 1), 5)
        house(c, 720, 800, 0.8, light=True)
        person(c, 840, 810, 0.55, DAD, beard=True, t=t, arm=1.6)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def s6(c, t, d, m):
    sky(c, hexc("F7D9B5"), hexc("F6F1E7")); sun(c, 200, 700, 80, t); road(c); hills(c, 1110)
    road(c)
    house(c, 160, 1150, 0.9, light=True)
    hug = t > m[0] + 0.8
    if not hug:
        k = ease((t - 0.3) / (m[0] + 0.5))
        person(c, lerp(980, 820, ease(t / d)), 1260, 0.85, hexc("B8A57E"), t=t, walk=True, hair=SONH)
        dx = lerp(320, 700, k)
        person(c, dx, 1270, 1.15, DAD, beard=True, t=t * 1.6, walk=k > 0, arm=1.4)
    else:
        person(c, 780, 1260, 0.9, hexc("B8A57E"), t=t, hair=SONH, arm=1.2)
        person(c, 690, 1270, 1.15, DAD, beard=True, t=t, arm=2.2)
        k = ease((t - m[0] - 0.8) / 0.6)
        for i in range(6):
            heart(c, 735 + math.cos(t * 2 + i * 1.1) * 220, 880 - ((t * 70 + i * 60) % 240), 0.55, PINK, 0.85 * k)


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7"))
    for i in range(7):
        cx = 120 + i * 140; c.set_source_rgb(*hexc(["E98C82", "F2B35E", "9CC48A", "7FB5C8"][i % 4]))
        c.new_path(); c.move_to(cx - 60, 300); c.line_to(cx + 60, 300); c.line_to(cx, 380); c.close_path(); c.fill()
    c.set_source_rgb(*hexc("C9A06A")); c.set_line_width(4); c.new_path(); c.move_to(0, 300); c.line_to(W, 300); c.stroke()
    rrect(c, 120, 1110, 840, 40, 14); stroke_fill(c, HULL, 5)
    for x in (200, 880): rrect(c, x - 12, 1150, 24, 110, 8); stroke_fill(c, HULL2, 4)
    for i, fx in enumerate([260, 420, 600, 760]):
        ellipse(c, fx, 1100, 60, 18, (1, 1, 1), 4); circle(c, fx, 1085, 26, hexc(["E98C82", "F3D36B", "9CC48A", "F2B35E"][i]), 4)
    person(c, 380, 1010, 1.0, hexc("C8574E"), t=t, hair=SONH, arm=1.4)
    sparkle(c, 452, 900, 16, t)
    person(c, 640, 1010, 1.1, DAD, beard=True, t=t, arm=1.6 + math.sin(t * 4) * 0.2)
    for i, px in enumerate([820, 940]):
        person(c, px, 1040, 0.8, hexc(["7FA0B8", "C98E8A"][i]), t=t, hair=hexc("6B4A33"), arm=1.6 + math.sin(t * 6 + i) * 0.3)
    if t > m[0]:
        for i in range(10): sparkle(c, 150 + (i * 91) % 800, 480 + (i * 61) % 300, 20, t, i)


def s8(c, t, d, m):
    sky(c, hexc("F7D9B5"), hexc("F6F1E7")); beams(c, t, 0.3); hills(c, 1150)
    house(c, W / 2, 1180, 1.3, light=True)
    g = cairo.RadialGradient(W / 2, 1040, 10, W / 2, 1040, 360); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.45); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    c.set_source(g); c.paint()


SCENES = [
    dict(k="s1", voice=["家を出た息子と、おとうさんのお話。", "イエスさまが話した、たとえ話です。"], cap=["家を出た息子と\nお父さんのお話。", "イエスさまが話した\nたとえ話です。"], en="The Prodigal Son — a parable Jesus told.", fn=s1),
    dict(k="s2", voice=["弟は、おとうさんから、財産をもらって、", "遠い国へ、出ていきました。"], cap=["弟は、お父さんから\n財産をもらって、", "遠い国へ\n出ていきました。"], en="The younger son took his share and left for a far country.", fn=s2),
    dict(k="s3", voice=["でも、お金を、むだづかいして、", "ぜんぶ、なくしてしまいました。"], cap=["でも、お金を\nむだづかいして、", "ぜんぶ、\nなくしてしまいました。"], en="But he wasted it all.", fn=s3),
    dict(k="s4", voice=["その国は、ききんになり、", "弟は、ぶたの世話をしながら、おなかをすかせていました。"], cap=["その国は、\nききんになり、", "弟は、ぶたの世話をしながら\nおなかをすかせていました。"], en="A famine came. He fed pigs, and he was hungry.", fn=s4),
    dict(k="s5", voice=["弟は、思いました。", "おとうさんのところへ、帰ろう。"], cap=["弟は、思いました。", "「お父さんのところへ\n帰ろう。」"], en="He thought, “I will go home to my father.”", fn=s5),
    dict(k="s6", voice=["まだ遠くにいるのに、おとうさんは、息子を見つけて、", "走りよって、だきしめました。"], cap=["まだ遠くにいるのに、\nお父さんは息子を見つけて、", "走りよって、\nだきしめました。"], en="While he was still far away, his father ran and hugged him.", fn=s6),
    dict(k="s7", voice=["おとうさんは、言いました。", "いなくなっていたのに、見つかった。お祝いしよう。"], cap=["お父さんは\n言いました。", "「いなくなっていたのに\n見つかった。お祝いしよう。」"], en="“He was lost, and is found. Let's celebrate!”", fn=s7),
    dict(k="s8", voice=["神さまは、あなたが帰ってくるのを、", "いつも、待っている。"], cap=["神さまは、あなたが\n帰ってくるのを、", "いつも、\n待っている。"], en="God is always waiting for you to come home.", fn=s8),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, None, 3)
