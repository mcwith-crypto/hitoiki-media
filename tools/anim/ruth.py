from story import *

NO = 12
TITLE = "ルツとナオミ｜ルツ記"
SLUG = "ruth"
HOOK = "「あなたの行くところに\nわたしも行きます」"
END = ("かなしみの中でも、\nひとりじゃない。", "ルツ記 1〜4章")
NAOMI = hexc("8C7AA8")
RUTH = hexc("E98C82")
ORPAH = hexc("7FB5C8")
BOAZ = hexc("8C6A4F")


def road(c, t, warm=False):
    sky(c, hexc("F7D9B5") if warm else hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1110)
    c.new_path(); c.move_to(300, 1400); c.curve_to(480, 1250, 560, 1180, W / 2 + 40, 1110); c.line_to(W / 2 + 70, 1110); c.curve_to(640, 1180, 700, 1250, 760, 1400); c.close_path()
    c.set_source_rgb(*hexc("E6D3B0")); c.fill()


def barley(c, t):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); sun(c, 860, 420, 60, t)
    c.set_source_rgb(*hexc("E9D08A")); c.rectangle(0, 1100, W, 900); c.fill()
    for i in range(16):
        wheat(c, 40 + i * 66, 1180 + (i % 2) * 30, 150, t, i)


def s1(c, t, d, m):
    road(c, t, True)
    person(c, 450, 1270, 1.05, NAOMI, t=t, hair=hexc("D8D2C6"))
    person(c, 610, 1270, 1.0, RUTH, t=t, hair=hexc("4A3426"), arm=1.0)
    heart(c, 530, 980, 0.6, PINK)
    title_pop(c, t, "ずっといっしょに", "ルツとナオミ")


def s2(c, t, d, m):
    sky(c, hexc("C9C6CF"), hexc("E9E3DA")); hills(c, 1110, hexc("C9CDB8"), hexc("B8BDA6"))
    person(c, W / 2, 1270, 1.1, NAOMI, t=t, hair=hexc("D8D2C6"), sad=True)
    if t > m[0]:
        a = ease((t - m[0]) / 0.4)
        c.save(); c.push_group()
        person(c, 300, 1280, 0.95, RUTH, t=t, hair=hexc("4A3426"), sad=True)
        person(c, 790, 1280, 0.95, ORPAH, t=t, hair=hexc("2A2622"), sad=True)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    for i in range(3):
        ty = 940 + ((t * 50 + i * 30) % 60)
        c.save(); c.translate(W / 2 + 30, ty); c.new_path(); c.move_to(0, -14); c.curve_to(10, 0, 10, 10, 0, 10); c.curve_to(-10, 10, -10, 0, 0, -14); c.set_source_rgba(*hexc("7FB5C8"), 0.8); c.fill(); c.restore()


def s3(c, t, d, m):
    road(c, t)
    person(c, 520, 1270, 1.05, NAOMI, t=t, hair=hexc("D8D2C6"), arm=0.8)
    if t < m[0]:
        person(c, 680, 1280, 0.95, RUTH, t=t, hair=hexc("4A3426"), sad=True)
        person(c, 820, 1280, 0.95, ORPAH, t=t, hair=hexc("2A2622"), sad=True)
        speech(c, 520, 920, "自分の家に\n帰りなさい。", 48)
    else:
        k = ease((t - m[0]) / (d - m[0]))
        person(c, lerp(820, 1150, k), 1280, lerp(0.95, 0.7, k), ORPAH, t=t, walk=True, hair=hexc("2A2622"))
        person(c, 650, 1280, 0.95, RUTH, t=t, hair=hexc("4A3426"), arm=2.0)


def s4(c, t, d, m):
    road(c, t, True)
    glow(c, W / 2, 1050, 420, (1, 0.9, 0.65), 0.35)
    person(c, 440, 1270, 1.1, NAOMI, t=t, hair=hexc("D8D2C6"))
    person(c, 620, 1270, 1.05, RUTH, t=t, hair=hexc("4A3426"), arm=2.1)
    for i in range(5): heart(c, 530 + math.cos(t * 2 + i * 1.3) * 200, 900 - ((t * 60 + i * 50) % 220), 0.5, PINK, 0.8)


def s5(c, t, d, m):
    barley(c, t)
    person(c, 330, 1300, 1.0, RUTH, t=t, hair=hexc("4A3426"), arm=0.4 + abs(math.sin(t * 2)) * 0.6)
    for i in range(3): wheat(c, 430 + i * 16, 1180, 60, t, i)
    if t > m[0] - 0.3:
        a = ease((t - m[0] + 0.3) / 0.5)
        c.save(); c.push_group(); person(c, 760, 1300, 1.15, BOAZ, beard=True, t=t, arm=1.0); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        heart(c, 560, 1000, 0.5, PINK, a)


def s6(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); hills(c, 1110)
    house(c, 200, 1150, 0.9, light=True)
    person(c, 520, 1280, 1.1, BOAZ, beard=True, t=t)
    person(c, 660, 1280, 1.0, RUTH, t=t, hair=hexc("4A3426"), arm=1.0)
    person(c, 820, 1280, 1.0, NAOMI, t=t, hair=hexc("D8D2C6"), arm=1.4)
    c.save(); c.translate(690, 1190); ellipse(c, 0, 0, 40, 26, hexc("F6F1E7"), 4); circle(c, 26, -8, 18, hexc("F5D3B3"), 4); c.restore()
    if t > m[0]:
        a = ease((t - m[0]) / 0.5)
        crown(c, 900, 900, 1.4)
        text_c(c, "→ ダビデ王", 900, 980, 44, hexc("E3A04B"), 'black', alpha=a)
    for i in range(6): sparkle(c, 200 + (i * 133) % 700, 700 + (i * 61) % 200, 18, t, i)


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, 450, 1260, 1.2, NAOMI, t=t, hair=hexc("D8D2C6"), arm=1.0)
    person(c, 640, 1260, 1.15, RUTH, t=t, hair=hexc("4A3426"), arm=1.6)
    glow(c, W / 2, 900, 400, (1, 0.92, 0.6), 0.3)


SCENES = [
    dict(k="s1", voice=["あなたが行くところに、わたしも行きます。", "ルツと、ナオミの、お話です。"], cap=["「あなたが行くところに\nわたしも行きます。」", "ルツとナオミの\nお話です。"], en="“Where you go, I will go.” — the story of Ruth and Naomi.", fn=s1),
    dict(k="s2", voice=["ナオミは、夫と、ふたりの息子を、なくしてしまいました。", "のこったのは、息子のおよめさん、ルツと、オルパという、ふたり。"], cap=["ナオミは、夫と\nふたりの息子をなくしました。", "のこったのは、息子のおよめさん\nルツとオルパ。"], en="Naomi lost her husband and two sons. Ruth and Orpah, her daughters-in-law, remained.", fn=s2),
    dict(k="s3", voice=["ナオミは、言いました。自分の家に、帰りなさい。", "オルパは、帰りましたが、ルツは、はなれませんでした。"], cap=["ナオミは言いました。\n「自分の家に帰りなさい。」", "オルパは帰りましたが、\nルツははなれませんでした。"], en="Naomi told them to go home. Orpah left, but Ruth clung to her.", fn=s3),
    dict(k="s4", voice=["あなたが行くところに、わたしも行きます。", "あなたの民は、わたしの民。あなたの神は、わたしの神です。"], cap=["「あなたが行くところに\nわたしも行きます。", "あなたの民はわたしの民、\nあなたの神はわたしの神。」"], en="“Your people will be my people, and your God my God.”", fn=s4),
    dict(k="s5", voice=["ベツレヘムで、ルツは、麦畑の、落ち穂をひろって、ナオミをささえました。", "畑の持ち主、ボアズは、ルツに、とても親切にしてくれました。"], cap=["ルツは麦畑の落ち穂をひろって\nナオミをささえました。", "畑の持ち主ボアズは\nルツにとても親切にしました。"], en="In Bethlehem, Ruth gathered grain to care for Naomi. Boaz showed her great kindness.", fn=s5),
    dict(k="s6", voice=["やがて、ルツは、ボアズと結婚し、男の子が、生まれました。", "その子は、あの、ダビデ王の、おじいさんに、なりました。"], cap=["ルツはボアズと結婚し、\n男の子が生まれました。", "その子は、あのダビデ王の\nおじいさんになりました。"], en="Ruth married Boaz and had a son — the grandfather of King David.", fn=s6),
    dict(k="s7", voice=["かなしみの中でも、そばにいてくれる人がいる。", "そして、神さまも。"], cap=["かなしみの中でも、\nそばにいてくれる人がいる。", "そして、\n神さまも。"], en="Even in sorrow, someone stays beside you — and so does God.", fn=s7),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
