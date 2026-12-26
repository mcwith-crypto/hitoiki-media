from story import *

TITLE = "いなくなった1匹の羊｜ルカ15章"
SLUG = "lost_sheep"
END = ("あなたも、\nさがされている1匹。", "ルカによる福音書 15章3〜7節")
ROBE = hexc("7FA07A")


def field(c, t, top=hexc("D7ECF3"), bot=hexc("F6F1E7")):
    sky(c, top, bot); cloud(c, 230, 480, 0.9, (1, 1, 1)); cloud(c, 860, 560, 0.7, (1, 1, 1)); hills(c, 1100)


def flock(c, t, n=12, x0=560, y0=1150, missing=False):
    pos = [(x0 + (i % 4) * 110 - 40 * (i // 4), y0 + (i // 4) * 55) for i in range(n)]
    for i, (x, y) in enumerate(pos):
        if missing and i == 7: continue
        sheep(c, x, y, 0.45, t + i, walk=False)


def s1(c, t, d, m):
    field(c, t)
    sun(c, 860, 430, 60, t)
    flock(c, t)
    person(c, 300, 1200, 1.2, ROBE, beard=False, t=t, hair=hexc("6B4A33"))
    staff(c, 360, 1200, 0.9)
    a = ease((t - 0.2) / 0.5)
    text_c(c, "いなくなった", W / 2, 480 + (1 - a) * 30, 70, INK, alpha=a)
    text_c(c, "1匹の羊", W / 2, 610 + (1 - a) * 30, 120, GREEN, 'black', alpha=a)


def s2(c, t, d, m):
    field(c, t)
    miss = t > m[0] + 0.2
    flock(c, t, missing=miss)
    n = 100 if not miss else 99
    c.save(); rrect(c, W / 2 - 170, 560, 340, 150, 30); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); c.restore()
    text_c(c, f"{n}匹", W / 2, 665, 86, hexc("C8574E") if miss else GREEN, 'black')
    if miss:
        a = ease((t - m[0] - 0.2) / 0.4)
        text_c(c, "？", 870 + math.sin(t * 4) * 6, 1150, 90, hexc("C8574E"), 'black', alpha=a)


def s3(c, t, d, m):
    sky(c, hexc("F7D9B5"), hexc("F6F1E7")); sun(c, 820, 700, 90, t); hills(c, 1100, hexc("C9D9A0"), hexc("B5C98E"))
    flock(c, t, n=10, x0=150, y0=1170)
    x = lerp(520, 900, ease((t - m[0] + 0.5) / (d - m[0])))
    person(c, x, 1230, 1.15, ROBE, t=t, walk=t > m[0] - 0.5, hair=hexc("6B4A33")); staff(c, x + 55, 1230, 0.85)


def s4(c, t, d, m):
    bg = hexc("2E3B5C")
    sky(c, bg, hexc("5A6A8C")); stars(c, t); moon(c, 820, 360, 60, bg)
    c.new_path(); c.move_to(-50, 1200); c.line_to(260, 820); c.line_to(560, 1200); c.close_path(); stroke_fill(c, hexc("4F6A5A"), 6)
    c.new_path(); c.move_to(420, 1200); c.line_to(760, 760); c.line_to(1150, 1200); c.close_path(); stroke_fill(c, hexc("5E7A66"), 6)
    c.set_source_rgb(*hexc("3E5548")); c.rectangle(0, 1190, W, 800); c.fill()
    x = lerp(150, 760, t / d); y = 1230
    person(c, x, y, 1.0, ROBE, t=t, walk=True, hair=hexc("6B4A33")); staff(c, x + 48, y, 0.75)
    # ランプの光
    g = cairo.RadialGradient(x + 50, y - 120, 10, x + 50, y - 120, 220); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.45); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    c.set_source(g); c.paint()


def s5(c, t, d, m):
    field(c, t, hexc("FBE6C8"), hexc("F6F1E7"))
    beams(c, t, 0.25)
    bush(c, 760, 1130, 1.3)
    found = t > m[0] + 0.1
    if not found:
        sheep(c, 760, 1180, 0.6, t, walk=False)
        x = lerp(200, 560, ease(t / m[0])); person(c, x, 1240, 1.15, ROBE, t=t, walk=True, hair=hexc("6B4A33"))
    else:
        k = ease((t - m[0]) / 0.8)
        person(c, 560, 1240, 1.15, ROBE, t=t, hair=hexc("6B4A33"), arm=1.6)
        sheep(c, lerp(760, 630, k), lerp(1180, 1090, k), lerp(0.6, 0.5, k), t, walk=False)
        for i in range(5):
            heart(c, 560 + math.cos(t * 2 + i * 1.3) * 200, 860 - ((t * 80 + i * 70) % 260), 0.5, PINK, 0.8 * k)


def s6(c, t, d, m):
    field(c, t)
    house(c, 280, 1160, 1.1, light=True)
    person(c, 560, 1250, 1.05, ROBE, t=t, hair=hexc("6B4A33"), arm=0.9 + math.sin(t * 5) * 0.3)
    sheep(c, 620, 1115, 0.47, t, walk=False)
    for i, (px, col, hair) in enumerate([(760, hexc("C98E8A"), hexc("3E2E22")), (880, hexc("E3A04B"), hexc("6B4A33")), (990, hexc("7FA0B8"), hexc("3E2E22"))]):
        person(c, px, 1270, 0.85, col, t=t + i, hair=hair, arm=(1.6 + math.sin(t * 6 + i) * 0.3) if t > m[0] else 0)
    if t > m[0] - 0.1:
        a = ease((t - m[0] + 0.1) / 0.3)
        speech(c, 560, 760, "いっしょに\n喜んで！", 54, a)
        for i in range(10):
            sparkle(c, 200 + (i * 97) % 700, 560 + (i * 53) % 300, 18, t, i)


def s7(c, t, d, m):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7")); beams(c, t, 0.3); hills(c, 1150)
    person(c, W / 2, 1250, 1.4, ROBE, t=t, hair=hexc("6B4A33"), arm=1.6)
    sheep(c, W / 2 + 80, 1060, 0.62, t, walk=False)
    for i in range(6): heart(c, W / 2 + math.cos(t + i) * 300, 720 + math.sin(t * 1.3 + i) * 120, 0.6, PINK, 0.7)


SCENES = [
    dict(k="s1", voice=["いなくなった、いっぴきの羊。", "イエスさまが話した、たとえ話です。"], cap=["いなくなった\n1匹の羊。", "イエスさまが話した\nたとえ話です。"], en="The Lost Sheep — a parable Jesus told.", fn=s1),
    dict(k="s2", voice=["ある羊かいは、ひゃっぴきの羊を、かっていました。", "ところが、ある日、いっぴきが、いなくなってしまいました。"], cap=["ある羊かいは\n100匹の羊をかっていました。", "ところがある日、\n1匹がいなくなりました。"], en="A shepherd had 100 sheep. One day, one went missing.", fn=s2),
    dict(k="s3", voice=["羊かいは、きゅうじゅうきゅうひきを、野原にのこして、", "いなくなったいっぴきを、さがしに出かけました。"], cap=["羊かいは99匹を\n野原にのこして、", "いなくなった1匹を\nさがしに出かけました。"], en="He left the 99 to look for the one.", fn=s3),
    dict(k="s4", voice=["山をこえて、", "見つかるまで、さがしつづけました。"], cap=["山をこえて、", "見つかるまで、\nさがしつづけました。"], en="Over the hills, he searched until he found it.", fn=s4),
    dict(k="s5", voice=["そして、ついに、見つけました。", "羊かいは、よろこんで、羊を肩にのせました。"], cap=["そして、ついに\n見つけました。", "よろこんで、\n羊を肩にのせました。"], en="When he found it, he joyfully put it on his shoulders.", fn=s5),
    dict(k="s6", voice=["家に帰ると、友だちを呼んで、言いました。", "いっしょに喜んでください。いなくなった羊が、見つかりました。"], cap=["家に帰ると、\n友だちを呼んで言いました。", "「いっしょに喜んでください。\n羊が見つかりました。」"], en="“Rejoice with me — I have found my lost sheep.”", fn=s6),
    dict(k="s7", voice=["神さまも、そうです。", "あなたがどこにいても、さがしに来てくれる。"], cap=["神さまも、そうです。", "あなたがどこにいても、\nさがしに来てくれる。"], en="God is like that. Wherever you are, he comes looking for you.", fn=s7),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, None, 4)
