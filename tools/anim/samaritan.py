from story import *

NO = 15
TITLE = "よきサマリア人｜ルカ10章"
SLUG = "good_samaritan"
HOOK = "たおれている人を\n見つけたら、どうする？"
END = ("気づいて、止まって、\n手をのばす。", "ルカによる福音書 10章25〜37節")
MAN = hexc("B8A57E")
PRIEST = hexc("F3E3B8")
LEVI = hexc("A99BD1")
SAM = hexc("7FAF6A")


def road(c, t):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7")); sun(c, 880, 400, 60, t)
    c.set_source_rgb(*hexc("D9C08A")); c.rectangle(0, 1100, W, 900); c.fill()
    c.new_path(); c.move_to(-50, 1180); c.curve_to(300, 1150, 700, 1220, W + 50, 1170); c.line_to(W + 50, 1330); c.curve_to(700, 1380, 300, 1310, -50, 1340); c.close_path()
    c.set_source_rgb(*hexc("E6D3B0")); c.fill()
    for x, y, r in [(120, 1110, 60), (960, 1100, 70)]:
        circle(c, x, y, r, hexc("C9B48E"), 5)


def s1(c, t, d, m):
    road(c, t)
    lying(c, 420, 1240, 0.9, MAN, t=t, hair=hexc("3E2E22"))
    person(c, 760, 1280, 1.05, SAM, t=t, hair=hexc("2A2622"), arm=1.2)
    title_pop(c, t, "あなたなら、どうする？", "よきサマリア人")


def s2(c, t, d, m):
    road(c, t)
    if t < m[0]:
        x = lerp(200, 520, ease(t / m[0]))
        person(c, x, 1270, 0.95, MAN, t=t, walk=True, hair=hexc("3E2E22"))
        if t > m[0] - 1.0:
            text_c(c, "！", x + 60, 1000, 100, hexc("C8574E"), 'black')
    else:
        lying(c, 520, 1250, 0.9, MAN, t=t, hair=hexc("3E2E22"))


def s3(c, t, d, m):
    road(c, t)
    lying(c, 520, 1250, 0.9, MAN, t=t, hair=hexc("3E2E22"))
    if t < m[0]:
        k = ease(t / m[0]); person(c, lerp(1150, -100, k), 1180, 0.8, PRIEST, beard=True, t=t, walk=True)
    else:
        k = ease((t - m[0]) / (d - m[0])); person(c, lerp(1150, -100, k), 1180, 0.8, LEVI, t=t, walk=True, hair=hexc("4A3426"))
    text_c(c, "…", 520, 1000, 80, hexc("5C554C"))


def s4(c, t, d, m):
    road(c, t)
    if t < m[0]:
        k = ease(t / (m[0] - 0.3))
        donkey(c, lerp(1100, 780, k) + 110, 1270, 0.8, t, walk=k < 1)
        person(c, lerp(1100, 700, k), 1270, 1.0, SAM, t=t, walk=k < 1, hair=hexc("2A2622"), arm=1.2 if k >= 1 else 0)
        lying(c, 420, 1250, 0.9, MAN, t=t, hair=hexc("3E2E22"))
        if k >= 1:
            heart(c, 600, 1000, 0.6, PINK)
    else:
        k = ease((t - m[0]) / 1.0)
        donkey(c, 820, 1270, 0.8, t)
        if k < 1:
            lying(c, 420, 1250, 0.9, MAN, t=t, hair=hexc("3E2E22"), bandage=True)
            person(c, 560, 1270, 1.0, SAM, t=t, hair=hexc("2A2622"), arm=1.6)
        else:
            person(c, 820 + 10, 1140, 0.75, MAN, t=t, hair=hexc("3E2E22"))
            person(c, 640, 1270, 1.0, SAM, t=t, hair=hexc("2A2622"), arm=1.2)
            c.save(); c.translate(830, 1140); c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(8); c.new_path(); c.arc(0, -160 * 0.75, 46 * 0.75, 1.1 * math.pi, 1.9 * math.pi); c.stroke(); c.restore()


def s5(c, t, d, m):
    sky(c, hexc("2A3150"), hexc("4A5070")); stars(c, t, 30)
    c.set_source_rgb(*hexc("5A5048")); c.rectangle(0, 1150, W, 900); c.fill()
    house(c, 300, 1160, 1.2, light=True)
    lying(c, 640, 1150, 0.7, MAN, t=t, hair=hexc("3E2E22"), bandage=True)
    if t < m[0]:
        person(c, 820, 1270, 1.0, SAM, t=t, hair=hexc("2A2622"), arm=0.8)
        lamp(c, 760, 1100, 0.9, t)
    else:
        person(c, 600, 1290, 1.0, SAM, t=t, hair=hexc("2A2622"), arm=1.4)
        person(c, 820, 1290, 1.0, hexc("C98E8A"), beard=True, t=t)
        for i in range(2): coin(c, 700 + i * 30, 1080, 14)
        text_c(c, "よろしく\nたのみます", 600, 940, 40, (1, 1, 1))


def s6(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); hills(c, 1150)
    k = ease(t / d)
    person(c, lerp(300, 700, k), 1270, 1.1, SAM, t=t, walk=True, hair=hexc("2A2622"))
    donkey(c, lerp(410, 810, k), 1270, 0.8, t, walk=True)
    if t > m[0] - 0.2:
        a = ease((t - m[0] + 0.2) / 0.4)
        speech(c, W / 2, 820, "あなたも、行って\n同じようにしなさい。", 50, a)


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, 420, 1260, 1.15, hexc("7FA0B8"), t=t, hair=hexc("5A3E2A"), arm=1.4)
    person(c, 640, 1260, 1.1, hexc("E98C82"), t=t, hair=hexc("3E2E22"), arm=1.0)
    for i in range(5): heart(c, 530 + math.cos(t * 2 + i * 1.3) * 220, 900 - ((t * 60 + i * 50) % 220), 0.5, PINK, 0.8)


SCENES = [
    dict(k="s1", voice=["たおれている人を、見つけたら、どうする？", "よきサマリアびとの、たとえ話です。"], cap=["たおれている人を\n見つけたら、どうする？", "よきサマリア人の\nたとえ話です。"], en="What would you do if you found someone lying hurt? — The Good Samaritan.", fn=s1),
    dict(k="s2", voice=["ある人が、旅のとちゅうで、強盗に、おそわれ、", "道に、たおれていました。"], cap=["ある人が、旅のとちゅうで\n強盗におそわれ、", "道に\nたおれていました。"], en="A traveler was attacked by robbers and left lying on the road.", fn=s2),
    dict(k="s3", voice=["祭司が、通りかかりましたが、反対がわを、とおっていきました。", "レビびとも、同じように、通りすぎていきました。"], cap=["祭司が通りかかりましたが、\n反対がわを通っていきました。", "レビ人も同じように\n通りすぎていきました。"], en="A priest passed by on the other side. So did a Levite.", fn=s3),
    dict(k="s4", voice=["でも、サマリアびとは、その人を見て、かわいそうに思い、", "傷の手当てをして、自分の家畜に、乗せました。"], cap=["でもサマリア人は、その人を見て\nかわいそうに思い、", "傷の手当てをして\n自分の家畜に乗せました。"], en="But a Samaritan felt compassion, bandaged his wounds, and set him on his own animal.", fn=s4),
    dict(k="s5", voice=["宿屋に、つれていって、かいほうし、", "宿屋の主人に、お金をわたして、たのみました。"], cap=["宿屋につれていって\nかいほうし、", "宿屋の主人にお金をわたして\nたのみました。"], en="He took him to an inn, cared for him, and paid the innkeeper to look after him.", fn=s5),
    dict(k="s6", voice=["このお話をした、イエスさまは、言いました。", "あなたも、行って、同じようにしなさい。"], cap=["このお話をした\nイエスさまは言いました。", "「あなたも行って\n同じようにしなさい。」"], en="Jesus said, “Go and do likewise.”", fn=s6),
    dict(k="s7", voice=["となりびとに、なるって、", "気づいて、止まって、手をのばすこと。"], cap=["となり人に\nなるって、", "気づいて、止まって、\n手をのばすこと。"], en="Being a neighbor means noticing, stopping, and reaching out.", fn=s7),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
