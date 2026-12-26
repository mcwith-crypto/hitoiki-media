from story import *

NO = 14
TITLE = "ダニエルとライオン｜ダニエル書6章"
SLUG = "daniel"
HOOK = "ライオンの穴に\n入れられた男、どうなった？"
END = ("こわい場所にも、\n神さまはいる。", "ダニエル書 6章")
DAN = hexc("7FA0B8")
KING = hexc("A33E4A")
BAD = [hexc("6B6A7A"), hexc("7A6A5A"), hexc("5A6A6A")]


def palace(c, t):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7"))
    c.set_source_rgb(*hexc("E6D3B0")); c.rectangle(0, 1150, W, 900); c.fill()
    for x in (120, 960):
        rrect(c, x - 36, 560, 72, 600, 10); stroke_fill(c, hexc("E8D4AE"), 5)
    c.new_path(); c.move_to(60, 560); c.line_to(W - 60, 560); c.line_to(W / 2, 440); c.close_path(); stroke_fill(c, hexc("D9A35F"), 5)


def den(c, t, light=0.0):
    c.set_source_rgb(*mix(hexc("3A3328"), hexc("6A5A44"), light)); c.paint()
    c.new_path(); c.arc(W / 2, 420, 140, 0, 2 * math.pi); c.set_source_rgb(*mix(hexc("1E2233"), hexc("BFE0EE"), light)); c.fill()
    c.set_source_rgb(*mix(hexc("4A4234"), hexc("8A7A5A"), light)); c.rectangle(0, 1180, W, 800); c.fill()
    for x, y, r in [(120, 900, 120), (980, 960, 140), (200, 1180, 80), (900, 1200, 90)]:
        circle(c, x, y, r, mix(hexc("554A3A"), hexc("9A8A6A"), light), 5)


def lion_face(c, x, y, s, t, sleepy=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(12):
        ang = i / 12 * 2 * math.pi
        circle(c, math.cos(ang) * 70, math.sin(ang) * 70, 34, hexc("E3A04B"), 4)
    circle(c, 0, 0, 72, hexc("E3A04B"), 0, False)
    circle(c, 0, 6, 56, hexc("F6CF7A"), 5)
    circle(c, -40, -46, 14, hexc("F6CF7A"), 4); circle(c, 40, -46, 14, hexc("F6CF7A"), 4)
    if sleepy:
        c.set_source_rgb(*INK); c.set_line_width(4)
        for ex in (-20, 20): c.new_path(); c.arc(ex, -2, 9, 0.1 * math.pi, 0.9 * math.pi); c.stroke()
    else:
        eye(c, -20, -4, 5); eye(c, 20, -4, 5)
    ellipse(c, 0, 16, 12, 8, hexc("8A5A3A"), 0, False)
    c.set_source_rgb(*INK); c.set_line_width(4); c.new_path(); c.move_to(0, 22); c.line_to(0, 32); c.move_to(-14, 36); c.curve_to(-6, 42, 6, 42, 14, 36); c.stroke()
    c.restore()


def s1(c, t, d, m):
    den(c, t, 0.2)
    glow(c, W / 2, 1050, 360, (1, 0.92, 0.6), 0.4)
    lion_face(c, 240, 1160, 0.9, t); lion_face(c, 840, 1170, 0.95, t)
    person(c, W / 2, 1280, 1.1, DAN, beard=True, t=t, arm=2.2)
    title_pop(c, t, "ライオンの穴", "ダニエル", col=hexc("F3D36B"), scol=(1, 1, 1))


def s2(c, t, d, m):
    palace(c, t)
    person(c, 760, 1270, 1.15, KING, beard=True, t=t, arm=0.8); crown(c, 760, 1080, 1.1)
    person(c, 520, 1270, 1.05, DAN, beard=True, t=t)
    if t > m[0]:
        for i, x in enumerate([120, 230, 330]):
            person(c, x, 1290, 0.8, BAD[i], t=t, hair=hexc("2A2622"), sad=True)
        text_c(c, "ムッ…", 230, 960, 48, hexc("5C554C"), alpha=ease((t - m[0]) / 0.3))


def s3(c, t, d, m):
    if t < m[0]:
        palace(c, t)
        rrect(c, 300, 700, 480, 360, 16); stroke_fill(c, hexc("F6F1E7"), 5)
        text_c(c, "きまり", W / 2, 780, 52, hexc("C8574E"), 'black')
        text_c(c, "30日間、王さま以外に\nいのってはいけない", W / 2, 870, 40, INK)
        for i, x in enumerate([150, 260, 900]):
            person(c, x, 1290, 0.8, BAD[i], t=t, hair=hexc("2A2622"), arm=1.0)
    else:
        sky(c, hexc("D7ECF3"), hexc("F6F1E7"))
        rrect(c, 260, 560, 560, 700, 20); stroke_fill(c, hexc("E8D4AE"), 6)
        rrect(c, 380, 640, 320, 260, 12); stroke_fill(c, hexc("BFE0EE"), 6)
        c.set_source_rgb(*INK); c.set_line_width(5); c.new_path(); c.move_to(540, 640); c.line_to(540, 900); c.move_to(380, 770); c.line_to(700, 770); c.stroke()
        glow(c, 540, 770, 300, (1, 0.92, 0.6), 0.35)
        person(c, W / 2, 1270, 1.1, DAN, beard=True, t=t, arm=2.4)
        text_c(c, "1日3回", 900, 520, 56, GREEN, 'black')


def s4(c, t, d, m):
    if t < m[0]:
        den(c, t, 0.0)
        y = lerp(800, 1260, ease(t / 1.0))
        person(c, W / 2, y, 1.0, DAN, beard=True, t=t, arm=2.2)
        lion_face(c, 200, 1160, 0.9, t); lion_face(c, 880, 1170, 0.95, t)
    else:
        bg = hexc("2A3150"); c.set_source_rgb(*bg); c.paint(); stars(c, t, 30); moon(c, 860, 360, 60, bg)
        palace(c, t) if False else None
        c.set_source_rgb(*hexc("3A3F5A")); c.rectangle(0, 1150, W, 900); c.fill()
        person(c, W / 2, 1270, 1.2, KING, beard=True, t=t, sad=True); crown(c, W / 2, 1050, 1.15)
        text_c(c, "ねむれない…", W / 2, 860, 52, (1, 1, 1))


def s5(c, t, d, m):
    light = ease(t / 1.2)
    den(c, t, light)
    glow(c, W / 2, 1000, 520, (1, 0.95, 0.7), 0.55 * light)
    lion_face(c, 230, 1160, 0.9, t, sleepy=t > m[0]); lion_face(c, 850, 1170, 0.95, t, sleepy=t > m[0])
    person(c, W / 2, 1280, 1.1, DAN, beard=True, t=t, arm=1.6 if t > m[0] else 0.4)
    if t < m[0]:
        text_c(c, "ダニエル、ぶじか！？", W / 2, 640, 58, hexc("F3D36B"), 'black')
    else:
        for i in range(8): sparkle(c, 200 + (i * 103) % 700, 700 + (i * 61) % 260, 20, t, i)
        text_c(c, "ぶじ！", W / 2, 680, 96, hexc("F3D36B"), 'black')


def s6(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, 440, 1260, 1.25, DAN, beard=True, t=t, arm=1.6)
    lion(c, 720, 1270, 0.8, t, walk=False)
    heart(c, 600, 980, 0.6, PINK, 0.8)


SCENES = [
    dict(k="s1", voice=["ライオンの穴に、入れられた男。", "ダニエルの、お話です。"], cap=["ライオンの穴に\n入れられた男。", "ダニエルの\nお話です。"], en="The man thrown into the lions' den — Daniel.", fn=s1),
    dict(k="s2", voice=["ダニエルは、王さまに、たよりにされる、まじめな人でした。", "でも、それを、ねたむ人たちが、わなを、しかけました。"], cap=["ダニエルは、王さまに\nたよりにされる人でした。", "でも、それをねたむ人たちが\nわなをしかけました。"], en="Daniel was trusted by the king, but jealous men set a trap.", fn=s2),
    dict(k="s3", voice=["さんじゅうにちかん、王さま以外に、いのってはいけない、という、きまりです。", "それでも、ダニエルは、いつものように、いちにちさんかい、神さまに、いのりました。"], cap=["「30日間、王さま以外に\nいのってはいけない」\nというきまり。", "それでもダニエルは\nいつものように1日3回、\n神さまにいのりました。"], en="A law forbade prayer to anyone but the king. Daniel still prayed three times a day.", fn=s3),
    dict(k="s4", voice=["ダニエルは、ライオンの穴に、投げこまれました。", "王さまは、心配で、夜も、ねむれませんでした。"], cap=["ダニエルは\nライオンの穴に投げこまれました。", "王さまは心配で\n夜もねむれませんでした。"], en="Daniel was thrown into the lions' den. The king could not sleep.", fn=s4),
    dict(k="s5", voice=["朝、王さまが、かけつけると、", "ダニエルは、ぶじでした。神さまが、ライオンの口を、とじてくださったのです。"], cap=["朝、王さまが\nかけつけると、", "ダニエルはぶじでした。\n神さまがライオンの口を\nとじてくださったのです。"], en="At dawn Daniel was safe: God had shut the lions' mouths.", fn=s5),
    dict(k="s6", voice=["こわい場所に、いても、", "神さまは、そこに、いてくれる。"], cap=["こわい場所に\nいても、", "神さまは\nそこにいてくれる。"], en="Even in a frightening place, God is there with you.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
