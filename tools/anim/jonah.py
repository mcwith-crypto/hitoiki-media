from story import *

TITLE = "ヨナと大きな魚｜ヨナ書"
SLUG = "jonah"
END = ("にげても、\n神さまはあきらめない。", "ヨナ書 1〜3章")
JON = hexc("7FA0B8")
JONH = hexc("5A3E2A")


def ship(c, x, y, s, t, rock=0.0):
    c.save(); c.translate(x, y); c.rotate(rock); c.scale(s, s)
    c.set_source_rgb(*INK); c.set_line_width(10); c.new_path(); c.move_to(0, -60); c.line_to(0, -330); c.stroke()
    c.new_path(); c.move_to(10, -320); c.curve_to(150, -260, 160, -140, 10, -90); c.close_path(); stroke_fill(c, (1, 1, 1), 6)
    c.new_path(); c.move_to(-230, -70); c.line_to(230, -70); c.curve_to(200, 10, 120, 30, 0, 30); c.curve_to(-120, 30, -200, 10, -230, -70); c.close_path(); stroke_fill(c, HULL, 8)
    c.set_source_rgb(*HULL2); c.set_line_width(5); c.new_path(); c.move_to(-190, -30); c.line_to(190, -30); c.stroke()
    c.restore()


def fish(c, x, y, s, t, mouth=0.2):
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = math.sin(t * 3) * 0.15
    c.save(); c.translate(-230, 0); c.rotate(sw)
    c.new_path(); c.move_to(0, 0); c.line_to(-120, -90); c.curve_to(-90, 0, -90, 0, -120, 90); c.close_path(); stroke_fill(c, hexc("5E8FB8"), 7)
    c.restore()
    c.new_path(); c.move_to(240, -20 - mouth * 60); c.curve_to(180, -170, -120, -180, -240, 0); c.curve_to(-120, 170, 180, 160, 240, 20 + mouth * 60)
    c.line_to(170, 0); c.close_path(); stroke_fill(c, hexc("7FAFD6"), 8)
    c.new_path(); c.move_to(-150, 60); c.curve_to(-40, 140, 120, 120, 200, 50); c.curve_to(120, 90, -40, 100, -150, 60); c.set_source_rgb(*hexc("CFE3F1")); c.fill()
    circle(c, 120, -60, 22, (1, 1, 1), 5); circle(c, 126, -60, 10, INK, 0, False)
    ellipse(c, 70, -10, 16, 8, PINK, 0, False)
    c.restore()


def sea(c, t, calm=1.0, level=1150):
    waves(c, level, t, hexc("6FA3BA") if calm < 0.5 else hexc("A9D3E0"), amp=lerp(30, 10, calm), speed=lerp(1.8, 0.7, calm), outline=hexc("7FB5C8"))


def city(c, x, y, s=1.0):
    for i, (dx, h, dome) in enumerate([(-200, 160, True), (-80, 220, False), (40, 180, True), (160, 140, False), (260, 200, True)]):
        rrect(c, x + dx * s - 50 * s, y - h * s, 100 * s, h * s, 6); stroke_fill(c, hexc("E8D4AE"), 5)
        if dome:
            c.new_path(); c.arc(x + dx * s, y - h * s, 50 * s, math.pi, 2 * math.pi); c.close_path(); stroke_fill(c, hexc("D9A35F"), 5)
        rrect(c, x + dx * s - 14 * s, y - 50 * s, 28 * s, 50 * s, 8); stroke_fill(c, HULL2, 4)


def s1(c, t, d, m):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7")); sun(c, 860, 430, 60, t)
    fish(c, W / 2, 1010 + math.sin(t * 1.5) * 15, 1.1, t)
    sea(c, t, 1.0, 1080)
    a = ease((t - 0.2) / 0.5)
    text_c(c, "ヨナと", W / 2 - 140, 440 + (1 - a) * 30, 74, INK, alpha=a)
    text_c(c, "大きな魚", W / 2, 570 + (1 - a) * 30, 118, GREEN, 'black', alpha=a)


def s2(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150, hexc("D9CDA0"), hexc("C9BB8E"))
    person(c, 300, 1260, 1.15, JON, t=t, hair=JONH, sad=t > m[0])
    if t > m[0] - 0.1:
        a = ease((t - m[0] + 0.1) / 0.4)
        c.save(); c.push_group()
        rrect(c, 520, 760, 460, 340, 30); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
        city(c, 740, 1040, 0.8)
        text_c(c, "ニネベの町", 750, 840, 44, GREEN)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def s3(c, t, d, m):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7"))
    k = ease((t - 0.3) / (d - 0.6))
    city(c, 180, 1110, 0.55)
    text_c(c, "ニネベ", 180, 900, 36, hexc("5C554C"))
    sea(c, t, 1.0, 1130)
    sx = lerp(560, 860, k)
    ship(c, sx, 1150, 0.75, t, math.sin(t * 2) * 0.04)
    person(c, sx - 40, 1105, 0.5, JON, t=t, hair=JONH)
    text_c(c, "→", sx + 190, 990, 60, hexc("C8574E"), 'black')
    waves(c, 1170, t + 1, hexc("8FC3D6"), amp=10, speed=0.8)


def s4(c, t, d, m):
    sky(c, hexc("5E6A7C"), hexc("8A96A6")); cloud(c, 260, 360, 1.4, hexc("4A5566")); cloud(c, 800, 420, 1.3, hexc("56627A"))
    R.rain(c, t, 100)
    rock = math.sin(t * 2.4) * 0.16
    ship(c, W / 2, 1090, 0.9, t, rock)
    c.save(); c.translate(W / 2, 1090); c.rotate(rock); c.translate(-W / 2, -1090)
    person(c, W / 2 - 110, 1030, 0.55, JON, t=t, hair=JONH, arm=1.5 if t > m[0] else 0, sad=t < m[0])
    person(c, W / 2 + 60, 1030, 0.5, hexc("B8A57E"), t=t, hair=hexc("3E2E22"), sad=True)
    c.restore()
    waves(c, 1080, t, hexc("4F7F98"), amp=34, speed=1.9)
    if int(t * 2) % 5 == 0 and t % 0.5 < 0.08:
        c.set_source_rgba(1, 1, 1, 0.35); c.paint()


def s5(c, t, d, m):
    calm = ease((t - 0.8) / 1.5)
    sky(c, mix(hexc("5E6A7C"), hexc("BFE0EE"), calm), mix(hexc("8A96A6"), hexc("F6F1E7"), calm))
    if t < m[0] + 0.3:
        y = lerp(1000, 1180, ease(t / 1.2))
        person(c, W / 2 - 150, y, 0.7, JON, t=t, hair=JONH, arm=2.0)
        waves(c, 1150, t, hexc("6FA3BA"), amp=lerp(30, 10, calm), speed=1.2)
    else:
        k = ease((t - m[0] - 0.3) / 1.6)
        waves(c, 1150, t, hexc("A9D3E0"), amp=10, speed=0.7)
        fish(c, lerp(-300, W / 2, k), 1200, 1.0, t, mouth=0.9 if k < 0.9 else 0.1)


def s6(c, t, d, m):
    bg = hexc("3E2F4A")
    c.set_source_rgb(*bg); c.paint()
    g = cairo.RadialGradient(W / 2, 1000, 20, W / 2, 1000, 600); g.add_color_stop_rgba(0, 0.95, 0.7, 0.7, 0.55); g.add_color_stop_rgba(1, 0.95, 0.7, 0.7, 0)
    c.set_source(g); c.paint()
    for i in range(8):
        c.set_source_rgba(0.85, 0.5, 0.55, 0.35); c.set_line_width(8); c.new_path()
        c.arc(W / 2, 1000, 500 + i * 40, math.pi * 1.1, math.pi * 1.9); c.stroke()
    person(c, W / 2, 1220, 1.3, JON, t=t, hair=JONH, arm=2.4)
    if t > m[0] - 0.2:
        for i in range(6): sparkle(c, W / 2 + math.cos(t + i) * 260, 820 + math.sin(t * 1.3 + i) * 120, 16, t, i)
    # 3日のカウンター
    n = min(3, int(t / (d / 3)) + 1)
    c.save(); rrect(c, W / 2 - 150, 520, 300, 120, 30); c.set_source_rgba(1, 1, 1, 0.85); c.fill(); c.restore()
    text_c(c, f"{n}日目", W / 2, 605, 64, hexc("4F6E8C"), 'black')


def s7(c, t, d, m):
    sky(c, hexc("CFE7F1"), hexc("F6F1E7")); sun(c, 860, 430, 60, t)
    c.new_path(); c.move_to(0, 1150); c.curve_to(300, 1120, 500, 1140, 620, 1180); c.line_to(620, H); c.line_to(0, H); c.close_path(); c.set_source_rgb(*hexc("EAD9B0")); c.fill()
    waves(c, 1190, t, hexc("A9D3E0"), amp=8, speed=0.6)
    if t < m[0]:
        fish(c, 850, 1210, 0.8, t, mouth=0.9 if t < 1.6 else 0.2)
        p = ease((t - 1.0) / 1.0)
        person(c, lerp(700, 330, p), lerp(1150, 1200, p) - math.sin(p * math.pi) * 200, 0.9, JON, t=t, hair=JONH, arm=2.0)
    else:
        k = ease((t - m[0]) / (d - m[0] - 0.5))
        city(c, 830, 1130, 0.6)
        person(c, lerp(300, 620, k), 1210, 0.9, JON, t=t, walk=True, hair=JONH)


def s8(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, W / 2, 1260, 1.4, JON, t=t, hair=JONH, arm=1.6)
    for i in range(6): heart(c, W / 2 + math.cos(t + i) * 300, 720 + math.sin(t * 1.3 + i) * 120, 0.6, PINK, 0.7)


SCENES = [
    dict(k="s1", voice=["ヨナと、大きな魚。", "にげた預言者の、お話です。"], cap=["ヨナと大きな魚。", "にげた預言者の\nお話です。"], en="Jonah and the big fish — the prophet who ran away.", fn=s1),
    dict(k="s2", voice=["神さまは、ヨナに言いました。", "ニネベの町へ、行きなさい。"], cap=["神さまは\nヨナに言いました。", "「ニネベの町へ\n行きなさい。」"], en="God told Jonah, “Go to the city of Nineveh.”", fn=s2),
    dict(k="s3", voice=["でもヨナは、反対の方向へ、", "船に乗って、にげてしまいました。"], cap=["でもヨナは、\n反対の方向へ、", "船に乗って\nにげてしまいました。"], en="But Jonah ran the other way on a ship.", fn=s3),
    dict(k="s4", voice=["すると、海に、大きな嵐が来ました。", "ヨナは、ぼくを海に投げこんでください、と言いました。"], cap=["すると、海に\n大きな嵐が来ました。", "ヨナは「ぼくを海に\n投げこんでください」\nと言いました。"], en="A great storm came. Jonah said, “Throw me into the sea.”", fn=s4),
    dict(k="s5", voice=["ヨナが海に入ると、嵐は、しずまり、", "大きな魚が、ヨナを、のみこみました。"], cap=["ヨナが海に入ると、\n嵐はしずまり、", "大きな魚が\nヨナをのみこみました。"], en="The sea grew calm, and a great fish swallowed Jonah.", fn=s5),
    dict(k="s6", voice=["ヨナは、魚のおなかの中で、みっかみばん、", "神さまに、いのりました。"], cap=["ヨナは魚のおなかの中で\n3日3晩、", "神さまに\nいのりました。"], en="For three days and nights inside the fish, Jonah prayed.", fn=s6),
    dict(k="s7", voice=["魚は、ヨナを、陸に、はきだしました。", "ヨナは、こんどこそ、ニネベへ向かいました。"], cap=["魚はヨナを\n陸にはきだしました。", "ヨナはこんどこそ、\nニネベへ向かいました。"], en="The fish put Jonah on dry land, and this time he went to Nineveh.", fn=s7),
    dict(k="s8", voice=["にげても、神さまは、あきらめない。", "もう一度、やり直せる。"], cap=["にげても、\n神さまはあきらめない。", "もう一度、\nやり直せる。"], en="Even if you run, God does not give up on you. You can start again.", fn=s8),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, None, 2)
