from story import *

NO = 13
TITLE = "エリコの城壁｜ヨシュア記6章"
SLUG = "jericho"
HOOK = "歩いて、ラッパをふいたら\n城壁がくずれた！？"
END = ("信じて歩けば、\nかべはくずれる。", "ヨシュア記 6章")
JOS = hexc("8C6A4F")
PEOPLE = [hexc("7FA0B8"), hexc("C98E8A"), hexc("B8A57E"), hexc("E3A04B"), hexc("8DB255"), hexc("A99BD1")]


def scene(c, t, fall=0.0):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7")); sun(c, 880, 380, 60, t)
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1130, W, 900); c.fill()
    wall(c, 180, 1140, 720, 420, fall=fall, seed=4)
    if fall < 0.3:
        for x in (200, 860):
            rrect(c, x - 50, 640, 100, 520, 8); stroke_fill(c, hexc("CDB088"), 5)


def march(c, t, n=8, phase=0.0, horns=False):
    for i in range(n):
        ang = (phase + i / n) * 2 * math.pi
        x = W / 2 + math.cos(ang) * 470; y = 1260 + math.sin(ang) * 50
        if math.sin(ang) < -0.2: continue
        s = 0.62 + 0.08 * math.sin(ang)
        person(c, x, y, s, PEOPLE[i % 6], t=t + i, walk=True, hair=hexc("3E2E22"), arm=1.2 if horns and i % 2 == 0 else 0)
        if horns and i % 2 == 0:
            horn(c, x + 20 * s, y - 150 * s, 0.6 * s, -0.4)


def s1(c, t, d, m):
    scene(c, t)
    person(c, 160, 1290, 1.0, JOS, beard=True, t=t, arm=1.2); horn(c, 190, 1150, 0.8, -0.5)
    title_pop(c, t, "ラッパで、ドーン", "エリコの城壁")


def s2(c, t, d, m):
    scene(c, t)
    person(c, 240, 1290, 1.05, JOS, beard=True, t=t, sad=t < m[0])
    if t < m[0]:
        text_c(c, "どうやって…？", 600, 520, 56, hexc("5C554C"))
    else:
        beams(c, t, 0.3 * ease((t - m[0]) / 0.4))
        speech(c, 600, 560, "わたしの言うとおりに\nしなさい。", 46, ease((t - m[0]) / 0.3))


def s3(c, t, d, m):
    scene(c, t)
    march(c, t, 8, t * 0.08, horns=t > m[0])
    if t < m[0]:
        badge = "1日1回 × 6日"
    else:
        badge = "7日目は7回！"
    sc, k = pop(t, 0.2 if t < m[0] else m[0])
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    rrect(c, -230, -60, 460, 110, 30); c.set_source_rgba(1, 1, 1, 0.92); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.restore()
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc); c.translate(-W / 2, -560); text_c(c, badge, W / 2, 580, 52, GREEN, 'black'); c.restore()


def s4(c, t, d, m):
    scene(c, t)
    march(c, t, 10, t * 0.15, horns=True)
    if t < m[0]:
        text_c(c, "（しーん…）", W / 2, 560, 52, hexc("5C554C"))
    else:
        a = ease((t - m[0]) / 0.3)
        for i in range(10):
            ang = i / 10 * 2 * math.pi + t
            c.set_source_rgba(*hexc("E3A04B"), a * 0.8); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.new_path(); c.arc(W / 2, 900, 200 + ((t - m[0]) * 300 + i * 30) % 300, ang, ang + 0.3); c.stroke()
        text_c(c, "ワーッ！！", W / 2, 560, 96, hexc("C8574E"), 'black', alpha=a)


def s5(c, t, d, m):
    fall = ease((t - 0.2) / 1.6)
    c.save()
    if 0.1 < fall < 0.9: c.translate(math.sin(t * 60) * 8, math.cos(t * 50) * 6)
    scene(c, t, fall)
    if fall > 0.3:
        cloud(c, W / 2 - 200, 1100, 1.4, hexc("E3C78F"), 0.8 * (1 - fall * 0.5)); cloud(c, W / 2 + 200, 1120, 1.2, hexc("E3C78F"), 0.8 * (1 - fall * 0.5))
    c.restore()
    if t > m[0]:
        for i in range(8): sparkle(c, 160 + (i * 113) % 760, 600 + (i * 67) % 250, 20, t, i)


def s6(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    wall(c, 640, 1170, 360, 140, fall=0.0, seed=8)
    person(c, 420, 1260, 1.3, PEOPLE[0], t=t, hair=hexc("3E2E22"), arm=1.6)
    for i in range(6): sparkle(c, 160 + (i * 133) % 760, 700 + (i * 67) % 260, 18, t, i)


SCENES = [
    dict(k="s1", voice=["ラッパの音で、大きな城壁が、くずれた。", "エリコの、お話です。"], cap=["ラッパの音で\n大きな城壁がくずれた。", "エリコの\nお話です。"], en="The great walls fell at the sound of trumpets — Jericho.", fn=s1),
    dict(k="s2", voice=["エリコの町は、高くて、がんじょうな城壁に、かこまれていました。", "神さまは、ヨシュアに、ふしぎな作戦を、伝えました。"], cap=["エリコの町は、\n高くてがんじょうな城壁に\nかこまれていました。", "神さまはヨシュアに\nふしぎな作戦を伝えました。"], en="Jericho was shut up behind strong walls. God gave Joshua a strange plan.", fn=s2),
    dict(k="s3", voice=["町のまわりを、いちにち、いっかい、むいかかん、まわりなさい。", "なのかめは、ななかい、まわって、ラッパを、ふきなさい。"], cap=["町のまわりを、1日1回、\n6日間まわりなさい。", "7日目は7回まわって、\nラッパをふきなさい。"], en="March around the city once a day for six days; on the seventh day, seven times, with trumpets.", fn=s3),
    dict(k="s4", voice=["人々は、言われたとおりに、毎日、だまって、歩きました。", "なのかめ、ラッパがひびくと、みんなで、大きな声で、さけびました。"], cap=["人々は言われたとおりに\n毎日だまって歩きました。", "7日目、ラッパがひびくと\nみんなで大声でさけびました。"], en="They marched in silence. On the seventh day, the trumpets sounded and everyone shouted.", fn=s4),
    dict(k="s5", voice=["すると、大きな城壁が、くずれおちました。", "神さまの、言葉どおりでした。"], cap=["すると、大きな城壁が\nくずれおちました。", "神さまの\n言葉どおりでした。"], en="And the walls came tumbling down — just as God had said.", fn=s5),
    dict(k="s6", voice=["ふしぎなやり方に、思えても、", "神さまを信じて歩くと、かべは、くずれる。"], cap=["ふしぎなやり方に\n思えても、", "神さまを信じて歩くと、\nかべはくずれる。"], en="Even when God's way seems strange, walls fall when we walk in trust.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
