from story import *

NO = 8
TITLE = "ヨセフ物語｜創世記37〜50章"
SLUG = "joseph"
HOOK = "兄に売られた少年が\n国のリーダーに！？"
END = ("つらい道も、\n神さまはむだにしない。", "創世記 37〜50章")
COAT = lambda: stripes(["E98C82", "F2B35E", "F3D36B", "9CC48A", "7FB5C8", "A99BD1"])
JH = hexc("3E2E22")
BRO = [hexc("8C7A5A"), hexc("7A8A6A"), hexc("6A7A8C"), hexc("8C6A6A")]


def field(c, t):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); cloud(c, 820, 470, 0.8, (1, 1, 1)); hills(c, 1110)


def desert(c, t):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7")); sun(c, 860, 420, 60, t)
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1130, W, 900); c.fill()


def s1(c, t, d, m):
    desert(c, t); pyramid(c, 760, 1150, 1.2); palm(c, 220, 1160, 0.8, t)
    person(c, 520, 1270, 1.1, COAT(), t=t, hair=JH, arm=0.5)
    title_pop(c, t, "夢の少年", "ヨセフ物語")


def s2(c, t, d, m):
    field(c, t)
    person(c, 300, 1260, 1.15, hexc("8C6A4F"), beard=True, t=t, arm=1.0)
    k = ease((t - m[0] + 0.4) / 0.6)
    person(c, 520, 1260, 1.0, COAT() if k > 0.5 else hexc("B8A57E"), t=t, hair=JH, arm=1.6 * k)
    if k > 0.5:
        for i in range(6): sparkle(c, 520 + math.cos(i + t) * 120, 1080 + math.sin(i + t) * 80, 14, t, i)
    for i, x in enumerate([760, 880, 990]):
        person(c, x, 1270, 0.85, BRO[i], t=t, hair=hexc("3E2E22"), sad=t > m[0])


def s3(c, t, d, m):
    desert(c, t)
    k = ease((t - m[0]) / (d - m[0]))
    for i, x in enumerate([120, 230]):
        person(c, x, 1270, 0.85, BRO[i], t=t, hair=hexc("3E2E22"))
    if t > m[0] - 0.2:
        for i in range(4): coin(c, 190 + i * 28, 1060 - abs(math.sin(t * 3 + i)) * 20, 13)
    x = lerp(520, 1000, k)
    donkey(c, x + 120, 1270, 0.8, t, walk=k > 0)
    person(c, x - 60, 1270, 0.9, hexc("C9843E"), beard=True, t=t, walk=k > 0, hair=None)
    person(c, x + 40, 1270, 0.85, COAT(), t=t, walk=k > 0, hair=JH, sad=True)


def s4(c, t, d, m):
    c.set_source_rgb(*hexc("5A5048")); c.paint()
    rrect(c, 200, 600, 680, 700, 20); stroke_fill(c, hexc("7A6E62"), 6)
    if t > m[0]:
        glow(c, W / 2, 900, 520, (1, 0.9, 0.6), 0.55 * ease((t - m[0]) / 0.6))
    person(c, W / 2, 1220, 1.15, hexc("B8A57E"), t=t, hair=JH, sad=t < m[0], arm=1.6 if t > m[0] else 0)
    c.set_source_rgb(*hexc("3A3530"));
    for x in range(230, 870, 70):
        rrect(c, x, 600, 16, 700, 8); stroke_fill(c, hexc("4A4440"), 4)


def s5(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7"))
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1130, W, 900); c.fill()
    for x in (140, 940):
        rrect(c, x - 30, 560, 60, 600, 10); stroke_fill(c, hexc("E3C78F"), 5)
    person(c, 760, 1260, 1.15, hexc("F3E3B8"), t=t, hair=hexc("2A2622"))
    crown(c, 760, 1080, 1.1)
    if t < m[0]:
        ellipse(c, 400, 760, 230, 140, (1, 1, 1), 5)
        for i in range(7): wheat(c, 260 + i * 46, 840, 110, t, i)
        text_c(c, "7年", 400, 700, 40, GREEN)
    k = ease((t - m[0]) / 0.6)
    person(c, 430, 1260, 1.05, COAT() if t < m[0] else hexc("F3E3B8"), t=t, hair=JH, arm=1.4 if t < m[0] else 0.3)
    if t > m[0]:
        circle(c, 466, 1100, 10, hexc("F3D36B"), 3); sparkle(c, 466, 1100, 18, t)
        text_c(c, "大臣に！", 430, 980, 60, hexc("E3A04B"), 'black', alpha=k)


def s6(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7"))
    c.set_source_rgb(*hexc("E8CF9A")); c.rectangle(0, 1130, W, 900); c.fill()
    hug = t > m[0] + 0.2
    if not hug:
        person(c, 330, 1260, 1.1, hexc("F3E3B8"), t=t, hair=JH)
        for i, x in enumerate([620, 740, 860, 970]):
            person(c, x, 1270, 0.85, BRO[i], t=t, hair=hexc("3E2E22"), sad=True)
    else:
        person(c, 470, 1260, 1.1, hexc("F3E3B8"), t=t, hair=JH, arm=2.2)
        for i, x in enumerate([600, 720, 840, 950]):
            person(c, x, 1270, 0.85, BRO[i], t=t, hair=hexc("3E2E22"), arm=1.2 if i == 0 else 0)
        k = ease((t - m[0] - 0.2) / 0.6)
        for i in range(6): heart(c, 600 + math.cos(t * 2 + i * 1.1) * 260, 860 - ((t * 70 + i * 60) % 240), 0.55, PINK, 0.85 * k)


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.3); hills(c, 1150)
    person(c, W / 2, 1260, 1.3, COAT(), t=t, hair=JH, arm=1.6)
    for i in range(8): sparkle(c, 160 + (i * 113) % 760, 640 + (i * 67) % 300, 20, t, i)


SCENES = [
    dict(k="s1", voice=["兄たちに、売られた少年が、", "国の、リーダーになった、お話。"], cap=["兄たちに\n売られた少年が、", "国のリーダーになった\nお話。"], en="The boy sold by his brothers who became a leader.", fn=s1),
    dict(k="s2", voice=["ヨセフは、おとうさんに、特別に、かわいがられ、", "きれいな上着を、もらいました。"], cap=["ヨセフは、お父さんに\n特別にかわいがられ、", "きれいな上着を\nもらいました。"], en="Joseph was his father's favorite and received a special coat.", fn=s2),
    dict(k="s3", voice=["それを、ねたんだ、兄たちは、", "ヨセフを、エジプトへ行く、商人に、売ってしまいました。"], cap=["それをねたんだ\n兄たちは、", "ヨセフを、エジプトへ行く\n商人に売ってしまいました。"], en="His jealous brothers sold him to traders going to Egypt.", fn=s3),
    dict(k="s4", voice=["エジプトで、ヨセフは、むじつの罪で、ろうやに、入れられました。", "それでも、神さまは、ヨセフと、いっしょでした。"], cap=["エジプトでヨセフは\nむじつの罪で\nろうやに入れられました。", "それでも神さまは\nヨセフといっしょでした。"], en="In Egypt he was unjustly put in prison, but God was with him.", fn=s4),
    dict(k="s5", voice=["王さまの、ふしぎな夢の意味を、ヨセフは、神さまの助けで、とき明かし、", "エジプトの、大臣になりました。"], cap=["王さまのふしぎな夢を、\n神さまの助けでとき明かし、", "エジプトの\n大臣になりました。"], en="With God's help he explained Pharaoh's dreams and became a ruler of Egypt.", fn=s5),
    dict(k="s6", voice=["ききんのとき、食べ物を、買いに来たのは、あの兄たちでした。", "ヨセフは、兄たちを、ゆるして、だきしめました。"], cap=["ききんのとき、食べ物を\n買いに来たのは、あの兄たち。", "ヨセフは兄たちを\nゆるして、だきしめました。"], en="In the famine, his brothers came for food. Joseph forgave and embraced them.", fn=s6),
    dict(k="s7", voice=["ヨセフは、言いました。あなたたちは、悪を、たくらんだけど、", "神さまは、それを、良いことに、変えてくださった。"], cap=["「あなたたちは\n悪をたくらんだけど、", "神さまはそれを\n良いことに変えてくださった。」"], en="“You meant evil against me, but God meant it for good.”", fn=s7),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
