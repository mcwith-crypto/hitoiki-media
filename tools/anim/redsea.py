from story import *

NO = 9
TITLE = "モーセと紅海｜出エジプト記14章"
SLUG = "red_sea"
HOOK = "海が、まっぷたつに\nわかれた日"
END = ("行き止まりに見えても、\n道はひらける。", "出エジプト記 14章")
MOSES = hexc("8C6A4F")
PEOPLE = [hexc("7FA0B8"), hexc("C98E8A"), hexc("B8A57E"), hexc("E3A04B"), hexc("8DB255"), hexc("A99BD1")]


def staff2(c, x, y, s=1.0, up=0.0):
    c.save(); c.translate(x, y); c.rotate(-up); staff(c, 0, 0, s); c.restore()


def crowd(c, t, x0, y0, n=8, walk=False, sad=False, sp=70):
    for i in range(n):
        person(c, x0 + (i % 4) * sp - (i // 4) * 30, y0 + (i // 4) * 40, 0.6, PEOPLE[i % 6], t=t + i, walk=walk, hair=hexc("3E2E22"), sad=sad)


def seaside(c, t, calm=True):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7"))
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1180, W, 800); c.fill()
    c.save(); c.rectangle(0, 0, W, 1180); c.clip()
    waves(c, 900, t, hexc("6FA3BA"), amp=16 if calm else 26, speed=1.0, outline=hexc("5C8FA8"))
    c.restore()
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1100, W, 900); c.fill()


def water_walls(c, gap, t):
    for side in (-1, 1):
        x0 = W / 2 + side * gap
        c.new_path()
        if side < 0:
            c.move_to(-50, 640); c.line_to(x0, 640)
            for y in range(640, 1181, 30): c.line_to(x0 + math.sin(y / 40 + t * 4) * 12, y)
            c.line_to(-50, 1180)
        else:
            c.move_to(W + 50, 640); c.line_to(x0, 640)
            for y in range(640, 1181, 30): c.line_to(x0 + math.sin(y / 40 + t * 4 + 1) * 12, y)
            c.line_to(W + 50, 1180)
        c.close_path()
        g = cairo.LinearGradient(0, 640, 0, 1180); g.add_color_stop_rgb(0, *hexc("8FC3D6")); g.add_color_stop_rgb(1, *hexc("4F7F98"))
        c.set_source(g); c.fill_preserve(); c.set_source_rgb(*hexc("3E6E86")); c.set_line_width(6); c.stroke()
        for i in range(4):
            small_fish(c, x0 + side * (80 + i * 70), 760 + i * 100, 0.7, hexc(["F2B35E", "E98C82"][i % 2]), t, flip=side > 0)


def s1(c, t, d, m):
    c.set_source_rgb(*hexc("CFE7F1")); c.paint()
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1100, W, 900); c.fill()
    water_walls(c, 160, t)
    person(c, W / 2, 1270, 1.05, MOSES, beard=True, t=t, arm=2.0); staff2(c, W / 2 + 60, 1270, 0.9, 0.2)
    title_pop(c, t, "まっぷたつ！", "モーセと紅海")


def s2(c, t, d, m):
    desert_bg(c, t)
    pyramid(c, 200, 1150, 1.0); pyramid(c, 420, 1150, 0.7)
    k = ease((t - m[0] + 0.3) / (d - m[0]))
    person(c, lerp(560, 820, k), 1270, 1.0, MOSES, beard=True, t=t, walk=k > 0); staff2(c, lerp(615, 875, k), 1270, 0.8)
    crowd(c, t, lerp(320, 560, k), 1250, walk=k > 0)


def desert_bg(c, t):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7")); sun(c, 880, 420, 60, t)
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1130, W, 900); c.fill()


def army(c, t, x, k=1.0):
    c.save(); c.push_group()
    cloud(c, x, 1040, 1.6, hexc("C9B48E"), 0.9); cloud(c, x + 160, 1080, 1.2, hexc("BFA982"), 0.9)
    for i in range(7):
        sx = x - 120 + i * 50
        c.set_source_rgb(*hexc("6F7A82")); c.set_line_width(5); c.new_path(); c.move_to(sx, 1060); c.line_to(sx + 10, 880 + (i % 2) * 20); c.stroke()
        c.new_path(); c.move_to(sx + 4, 882 + (i % 2) * 20); c.line_to(sx + 12, 856 + (i % 2) * 20); c.line_to(sx + 18, 886 + (i % 2) * 20); c.close_path(); c.set_source_rgb(*hexc("A3ADB4")); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(k); c.restore()


def s3(c, t, d, m):
    seaside(c, t, calm=False)
    army(c, t, lerp(1200, 820, ease(t / d)), ease(t / 0.8))
    crowd(c, t, 330, 1250, n=8, sad=t > m[0])
    person(c, 220, 1270, 1.0, MOSES, beard=True, t=t); staff2(c, 275, 1270, 0.8)
    if t > m[0]:
        text_c(c, "！！", 420, 1010, 90, hexc("C8574E"), 'black')


def s4(c, t, d, m):
    seaside(c, t, calm=False)
    beams(c, t, 0.25)
    person(c, W / 2, 1280, 1.3, MOSES, beard=True, t=t, arm=1.4); staff2(c, W / 2 + 70, 1280, 1.0)
    if t > 0.3:
        speech(c, W / 2, 780, "おそれるな。" if t < m[0] else "神さまのたすけを\n見なさい。", 56)


def s5(c, t, d, m):
    c.set_source_rgb(*hexc("BFE0EE")); c.paint()
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1100, W, 900); c.fill()
    gap = lerp(-60, 170, ease((t - m[0] + 0.3) / 1.6))
    if gap < 0:
        c.save(); c.rectangle(0, 0, W, 1180); c.clip(); waves(c, 760, t, hexc("6FA3BA"), amp=24, speed=1.6); c.restore()
    else:
        water_walls(c, gap, t)
    for i in range(6):
        x = (t * 700 + i * 200) % (W + 200) - 100
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_path(); c.move_to(x, 560 + i * 30); c.line_to(x + 120, 556 + i * 30); c.stroke()
    person(c, 220, 1290, 1.0, MOSES, beard=True, t=t, arm=2.2); staff2(c, 275, 1290, 0.85, 0.6)


def s6(c, t, d, m):
    c.set_source_rgb(*hexc("BFE0EE")); c.paint()
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1100, W, 900); c.fill()
    water_walls(c, 170, t)
    k = ease(t / d)
    for i in range(10):
        y = lerp(1320, 900, (k * 1.4 - i * 0.1) % 1.0)
        s = lerp(0.65, 0.3, (y - 900) / -420 * -1 if False else (1320 - y) / 420)
        person(c, W / 2 + ((i % 3) - 1) * 70 * s, y, s, PEOPLE[i % 6], t=t + i, walk=True, hair=hexc("3E2E22"))


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35)
    waves(c, 1150, t, hexc("A9D3E0"), amp=8, speed=0.5, outline=hexc("7FB5C8"))
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1200, W, 800); c.fill()
    person(c, W / 2, 1290, 1.25, PEOPLE[0], t=t, hair=hexc("3E2E22"), arm=1.6)
    for i in range(8): sparkle(c, 160 + (i * 113) % 760, 700 + (i * 67) % 300, 20, t, i)


SCENES = [
    dict(k="s1", voice=["海が、まっぷたつに、わかれた日。", "モーセと、こうかいの、お話です。"], cap=["海が、まっぷたつに\nわかれた日。", "モーセと紅海の\nお話です。"], en="The day the sea split in two — Moses and the Red Sea.", fn=s1),
    dict(k="s2", voice=["エジプトで、つらい生活をしていた、イスラエルの人たちは、", "モーセに、みちびかれて、エジプトを、出発しました。"], cap=["エジプトでつらい生活をしていた\nイスラエルの人たちは、", "モーセにみちびかれて\nエジプトを出発しました。"], en="God's people, slaves in Egypt, set out with Moses.", fn=s2),
    dict(k="s3", voice=["ところが、前は海。うしろからは、エジプトの軍隊。", "人々は、こわくて、さけびました。"], cap=["前は海。うしろからは\nエジプトの軍隊。", "人々は、こわくて\nさけびました。"], en="The sea ahead, the army behind. The people cried out in fear.", fn=s3),
    dict(k="s4", voice=["モーセは、言いました。おそれるな。", "神さまが、たすけてくださるのを、見なさい。"], cap=["モーセは言いました。\n「おそれるな。」", "「神さまがたすけて\nくださるのを見なさい。」"], en="“Do not be afraid. Stand firm and see the Lord save you.”", fn=s4),
    dict(k="s5", voice=["モーセが、海に、手をのばすと、", "強い風が、ふいて、海が、ふたつに、わかれました。"], cap=["モーセが海に\n手をのばすと、", "強い風がふいて、\n海がふたつにわかれました。"], en="Moses stretched out his hand, a strong wind blew, and the sea divided.", fn=s5),
    dict(k="s6", voice=["人々は、かわいた地面を、歩いて、", "海の、向こうがわへ、わたりました。"], cap=["人々は\nかわいた地面を歩いて、", "海の向こうがわへ\nわたりました。"], en="The people walked through on dry ground.", fn=s6),
    dict(k="s7", voice=["行き止まりに、見えても、", "神さまは、道を、ひらいてくれる。"], cap=["行き止まりに\n見えても、", "神さまは\n道をひらいてくれる。"], en="Even when it looks like a dead end, God opens a way.", fn=s7),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
