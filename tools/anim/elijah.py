from story import *

NO = 10
TITLE = "エリヤとカラス｜列王記上17章"
SLUG = "elijah"
HOOK = "カラスが\nごはんを運んできた！？"
END = ("明日の心配も、\n神さまは知っている。", "列王記上 17章1〜16節")
ELI = hexc("9C7A55")


def dry(c, t, k=1.0):
    sky(c, mix(hexc("D7ECF3"), hexc("F7D9B5"), k), hexc("F6F1E7")); sun(c, 860, 420, 70, t)
    c.set_source_rgb(*mix(hexc("BFD9A8"), hexc("D9C08A"), k)); c.rectangle(0, 1130, W, 900); c.fill()
    if k > 0.5:
        c.set_source_rgba(*hexc("A88A5A"), k); c.set_line_width(4)
        for x0, y0 in [(200, 1200), (620, 1180), (860, 1240)]:
            c.new_path(); c.move_to(x0, y0); c.line_to(x0 + 40, y0 + 20); c.line_to(x0 + 30, y0 + 50); c.move_to(x0 + 40, y0 + 20); c.line_to(x0 + 80, y0 + 10); c.stroke()


def brook(c, t, level=1.0):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1080, hexc("BFD9A8"), hexc("A9CC8F"))
    c.new_path(); c.move_to(-50, 1180); c.curve_to(300, 1140, 700, 1240, W + 50, 1190); c.line_to(W + 50, 1190 + 70 * level); c.curve_to(700, 1240 + 70 * level, 300, 1140 + 70 * level, -50, 1180 + 70 * level); c.close_path()
    c.set_source_rgb(*mix(hexc("D9C08A"), hexc("8FC3D6"), level)); c.fill()
    if level > 0.3:
        c.set_source_rgba(1, 1, 1, 0.7 * level); c.set_line_width(4)
        for i in range(5):
            x = (t * 120 + i * 230) % (W + 100) - 50; c.new_path(); c.move_to(x, 1200 + (i % 2) * 20); c.line_to(x + 50, 1200 + (i % 2) * 20); c.stroke()
    bush(c, 140, 1120, 1.0); bush(c, 950, 1110, 0.9)


def s1(c, t, d, m):
    brook(c, t)
    person(c, 380, 1270, 1.1, ELI, beard=True, t=t, arm=1.6)
    dove(c, 720 + math.sin(t * 2) * 30, 1000, 1.1, t, col=hexc("3A3A44"), item="bread", face_left=True)
    title_pop(c, t, "カラスのごはん便", "エリヤ")


def s2(c, t, d, m):
    dry(c, t, ease(t / 2.0))
    person(c, 360, 1270, 1.1, ELI, beard=True, t=t)
    if t > m[0]:
        beams(c, t, 0.3 * ease((t - m[0]) / 0.5))
        speech(c, 620, 900, "ケリテ川に\nかくれなさい。", 50, ease((t - m[0]) / 0.3))


def s3(c, t, d, m):
    brook(c, t)
    person(c, 380, 1270, 1.1, ELI, beard=True, t=t, arm=0.4 if t < m[0] else 1.6)
    if t > m[0] - 0.3:
        p = ease((t - m[0] + 0.3) / 1.4)
        for i in range(2):
            x = lerp(1200 + i * 120, 520 + i * 120, p); y = 760 + i * 60 + math.sin(p * math.pi) * -60
            dove(c, x, y, 0.9, t + i, col=hexc("3A3A44"), item="bread", face_left=True)
        if p > 0.95:
            ellipse(c, 470, 1050, 26, 15, hexc("D9A35F"), 4)


def s4(c, t, d, m):
    k = ease(t / (m[0] + 0.3))
    if t < m[0] + 0.3:
        brook(c, t, 1 - k)
        person(c, 380, 1270, 1.1, ELI, beard=True, t=t, sad=True)
    else:
        dry(c, t, 1.0)
        kk = ease((t - m[0] - 0.3) / (d - m[0] - 0.8))
        house(c, 860, 1160, 0.9)
        person(c, lerp(200, 640, kk), 1270, 1.0, ELI, beard=True, t=t, walk=True)


def s5(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7"))
    c.set_source_rgb(*hexc("E8D4AE")); c.rectangle(0, 1130, W, 900); c.fill()
    rrect(c, 360, 1060, 360, 30, 10); stroke_fill(c, HULL, 5)
    jar_y = 1060
    rrect(c, 420, jar_y - 110, 90, 110, 30); stroke_fill(c, hexc("D9A35F"), 5)
    rrect(c, 570, jar_y - 90, 70, 90, 24); stroke_fill(c, hexc("C98B5A"), 5)
    text_c(c, "粉", 465, jar_y - 40, 40, INK); text_c(c, "油", 605, jar_y - 30, 36, INK)
    person(c, 200, 1280, 1.0, ELI, beard=True, t=t, arm=1.0)
    person(c, 860, 1280, 1.0, hexc("A99BD1"), t=t, hair=hexc("4A3426"), sad=t < m[0])
    person(c, 960, 1300, 0.6, hexc("7FB5C8"), t=t, hair=hexc("3E2E22"), sad=t < m[0])
    if t > m[0]:
        for i in range(8): sparkle(c, 530 + math.cos(t * 2 + i) * 160, 900 + math.sin(t * 2 + i) * 90, 16, t, i)
        n = int((t - m[0]) * 2) + 1
        text_c(c, "なくならない！", 530, 800, 56, hexc("E3A04B"), 'black')


def s6(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, W / 2, 1260, 1.3, hexc("7FA0B8"), t=t, hair=hexc("5A3E2A"), arm=1.6)
    dove(c, 300, 820 + math.sin(t * 2) * 14, 0.8, t, col=hexc("3A3A44"), item="bread")
    for i in range(6): sparkle(c, 160 + (i * 133) % 760, 700 + (i * 67) % 300, 18, t, i)


SCENES = [
    dict(k="s1", voice=["カラスが、ごはんを、運んできた、ふしぎなお話。", "預言者エリヤの、お話です。"], cap=["カラスがごはんを\n運んできた、ふしぎなお話。", "預言者エリヤの\nお話です。"], en="The amazing story of ravens bringing food — the prophet Elijah.", fn=s1),
    dict(k="s2", voice=["雨が、ふらなくなり、国じゅうが、かわいていきました。", "神さまは、エリヤに言いました。ケリテ川に、かくれなさい。"], cap=["雨がふらなくなり、\n国じゅうがかわいていきました。", "神さまはエリヤに言いました。\n「ケリテ川にかくれなさい。」"], en="No rain fell. God told Elijah to hide by the brook Cherith.", fn=s2),
    dict(k="s3", voice=["エリヤは、川の水を、飲みました。", "そして、朝と夕方、カラスが、パンと肉を、運んできました。"], cap=["エリヤは\n川の水を飲みました。", "朝と夕方、カラスが\nパンと肉を運んできました。"], en="He drank from the brook, and ravens brought him bread and meat morning and evening.", fn=s3),
    dict(k="s4", voice=["やがて、川も、かれてしまいました。", "神さまは、エリヤを、ある、まずしい、やもめの家に、送りました。"], cap=["やがて、川も\nかれてしまいました。", "神さまはエリヤを、\nまずしいやもめの家に送りました。"], en="The brook dried up. God sent Elijah to a poor widow's home.", fn=s4),
    dict(k="s5", voice=["その家には、少しの粉と、油しか、ありませんでした。", "でも、神さまの言葉どおり、粉も油も、なくなりませんでした。"], cap=["その家には、少しの粉と\n油しかありませんでした。", "でも神さまの言葉どおり、\n粉も油もなくなりませんでした。"], en="She had only a little flour and oil — but by God's word, they never ran out.", fn=s5),
    dict(k="s6", voice=["明日の、ごはんの心配も、", "神さまは、ちゃんと、知っている。"], cap=["明日のごはんの\n心配も、", "神さまは\nちゃんと知っている。"], en="God knows even your worries about tomorrow.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
