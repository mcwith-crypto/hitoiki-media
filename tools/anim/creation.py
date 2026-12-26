from story import *

NO = 6
TITLE = "天地創造｜創世記1章"
SLUG = "creation"
HOOK = "世界のはじまり、\n7日間で何があった？"
END = ("あなたも、\n「とても良い」作品。", "創世記 1章1節〜2章3節")


def daybadge(c, n, t):
    sc, k = pop(t, 0.1, 0.3)
    c.save(); c.translate(W / 2, 620); c.scale(sc, sc)
    c.new_path(); c.arc(0, 0, 92, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.92); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()
    c.save(); c.translate(W / 2, 620); c.scale(sc, sc); c.translate(-W / 2, -620)
    text_c(c, f"{n}日目", W / 2, 645, 64, GREEN, 'black'); c.restore()


def s1(c, t, d, m):
    c.set_source_rgb(*hexc("1E2233")); c.paint(); stars(c, t, 60)
    k = ease((t - m[0] + 0.3) / 0.8)
    if k > 0:
        glow(c, W / 2, 1000, 700 * k, (1, 0.95, 0.75), 0.8 * k)
    title_pop(c, t, "はじまりの", "天地創造", col=hexc("F3D36B"), scol=(1, 1, 1))


def s2(c, t, d, m):
    k = ease(t / 1.5)
    sky(c, mix(hexc("1E2233"), hexc("FBEFD2"), k), mix(hexc("1E2233"), hexc("F6F1E7"), k))
    glow(c, W / 2, 1000, 500 + 200 * k, (1, 0.95, 0.75), 0.6)
    daybadge(c, 1, t)
    if t > m[0]:
        cloud(c, 260, 1000, 1.0, (1, 1, 1), ease((t - m[0]) / 0.5)); cloud(c, 820, 1100, 0.8, (1, 1, 1), ease((t - m[0]) / 0.5))
        c.set_source_rgba(*hexc("7FB5C8"), ease((t - m[0]) / 0.5)); c.rectangle(0, 1200, W, 800); c.fill()
        daybadge(c, 2, t - m[0])


def s3(c, t, d, m):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7"))
    waves(c, 1180, t, hexc("A9D3E0"), outline=hexc("7FB5C8"))
    rise = ease(t / 1.4)
    c.new_path(); c.move_to(-50, 1300); c.curve_to(200, lerp(1300, 1000, rise), 600, lerp(1300, 980, rise), 1130, 1300); c.close_path(); stroke_fill(c, hexc("BFD9A8"), 6)
    daybadge(c, 3, t)
    if t > m[0]:
        g = ease((t - m[0]) / 1.0)
        for i, x in enumerate([180, 330, 480, 650, 800, 930]):
            hh = (60 + (i % 3) * 40) * g
            c.set_source_rgb(*hexc("6E9A4F")); c.set_line_width(8); c.new_path(); c.move_to(x, 1140); c.line_to(x, 1140 - hh); c.stroke()
            if g > 0.3: circle(c, x, 1140 - hh, 22 * g, hexc(["8DB255", "E98C82", "F3D36B"][i % 3]), 4)
        palm(c, 560, 1120, 0.6 * g, t)


def s4(c, t, d, m):
    k = (math.sin(t * 0.9) + 1) / 2
    sky(c, mix(hexc("2E3B5C"), hexc("BFE0EE"), k), mix(hexc("5A6A8C"), hexc("F6F1E7"), k))
    daybadge(c, 4, t)
    sx = 200 + t * 60
    sun(c, sx, 900, 80, t)
    if t > m[0] - 0.5:
        moon(c, 860, 880, 60, mix(hexc("2E3B5C"), hexc("BFE0EE"), k)); stars(c, t, 30, seed=9)
    hills(c, 1150)


def s5(c, t, d, m):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7"))
    daybadge(c, 5, t)
    waves(c, 1080, t, hexc("A9D3E0"), outline=hexc("7FB5C8"))
    for i in range(6):
        small_fish(c, (100 + i * 170 + t * 80) % (W + 100) - 50, 1200 + (i % 3) * 60, 1.0, hexc(["F2B35E", "E98C82", "9CC48A"][i % 3]), t, flip=False)
    if t > m[0] - 0.4:
        for i in range(3):
            x = lerp(-100, W + 100, ((t - m[0] + 0.4) * 0.25 + i * 0.3) % 1.0)
            dove(c, x, 820 + i * 70 + math.sin(t * 3 + i) * 20, 0.7, t + i)


def s6(c, t, d, m):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1120)
    daybadge(c, 6, t)
    k = ease(t / 1.2)
    elephant(c, lerp(-200, 170, k), 1240, 0.55, t); giraffe(c, lerp(-300, 330, k), 1260, 0.5, t); lion(c, lerp(1300, 880, k), 1250, 0.55, t)
    rabbit(c, lerp(1300, 760, k), 1270, 0.6, t)
    if t > m[0]:
        a = ease((t - m[0]) / 0.6)
        c.save(); c.push_group()
        person(c, 470, 1250, 1.0, hexc("8DB255"), t=t, hair=hexc("5A3E2A"), arm=0.4)
        person(c, 600, 1250, 0.95, hexc("E98C82"), t=t, hair=hexc("3E2E22"), arm=0.4)
        heart(c, 535, 940, 0.6, PINK)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        glow(c, 535, 1080, 300, (1, 0.92, 0.6), 0.25 * a)


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.3); hills(c, 1150)
    daybadge(c, 7, t)
    for i in range(8): sparkle(c, 160 + (i * 113) % 760, 820 + (i * 67) % 220, 20, t, i)
    if t > m[0]:
        text_c(c, "とても良い。", W / 2, 1060, 84, GREEN, 'black', alpha=ease((t - m[0]) / 0.4))


def s8(c, t, d, m):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7")); rainbow(c, W / 2, 1150, 470, 1.0, 0.7); hills(c, 1150)
    person(c, W / 2, 1260, 1.3, hexc("7FA0B8"), t=t, hair=hexc("5A3E2A"), arm=1.6)
    for i in range(6): heart(c, W / 2 + math.cos(t + i) * 300, 760 + math.sin(t * 1.3 + i) * 120, 0.55, PINK, 0.7)


SCENES = [
    dict(k="s1", voice=["はじめに、世界は、まっくらでした。", "神さまが言いました。光あれ。"], cap=["はじめに、世界は\nまっくらでした。", "神さまが言いました。\n「光あれ。」"], en="In the beginning, it was dark. God said, “Let there be light.”", fn=s1),
    dict(k="s2", voice=["いちにちめ、光と、やみが、分けられました。", "ふつかめ、空が、つくられました。"], cap=["1日目、\n光とやみが分けられました。", "2日目、\n空がつくられました。"], en="Day 1: light and darkness. Day 2: the sky.", fn=s2),
    dict(k="s3", voice=["みっかめ、海と、陸が、分かれて、", "草や木が、生えてきました。"], cap=["3日目、\n海と陸が分かれて、", "草や木が\n生えてきました。"], en="Day 3: sea, land, and plants.", fn=s3),
    dict(k="s4", voice=["よっかめ、太陽と、", "月と、星が、つくられました。"], cap=["4日目、\n太陽と、", "月と星が\nつくられました。"], en="Day 4: the sun, the moon, and the stars.", fn=s4),
    dict(k="s5", voice=["いつかめ、海には、魚たちが、", "空には、鳥たちが、生まれました。"], cap=["5日目、\n海には魚たちが、", "空には鳥たちが\n生まれました。"], en="Day 5: fish in the sea and birds in the sky.", fn=s5),
    dict(k="s6", voice=["むいかめ、動物たちが、つくられて、", "さいごに、神さまは、人を、つくりました。"], cap=["6日目、\n動物たちがつくられて、", "さいごに神さまは\n人をつくりました。"], en="Day 6: animals, and then people.", fn=s6),
    dict(k="s7", voice=["神さまは、つくったものを、ぜんぶ見て、", "とても良い、と言いました。なのかめは、お休みの日です。"], cap=["神さまは、つくったものを\nぜんぶ見て、", "「とても良い」と言いました。\n7日目はお休みの日。"], en="God saw everything he had made: it was very good. On day 7, he rested.", fn=s7),
    dict(k="s8", voice=["あなたも、神さまが、つくった作品。", "とても良い、と言われています。"], cap=["あなたも、\n神さまがつくった作品。", "「とても良い」と\n言われています。"], en="You are God's work too — and he calls it very good.", fn=s8),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
