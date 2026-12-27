from modern import *

NO = 3
TITLE = "燃え尽きた日と、エリヤ"
SLUG = "now03_burnout"
HOOK = "もう、ぜんぶ\nどうでもよくなった日に。"
END = ("つかれたら、\n休んでいい。", "列王記上 19章1〜8節")
ELI = hexc("8A6A4A")


def s1(c, t, d, m):
    office(c, t, late=True)
    desk(c, W / 2, 1100, 640)
    laptop(c, W / 2 + 120, 1100, 1.0)
    papers(c, W / 2 - 180, 1100, 6 + int(min(t, 3) * 3))
    clock_y = 260
    worker(c, W / 2, 1300, 1.15, SHIRT, t=t, sad=t > m[0])
    text_c(c, "23:48", 230, 720, 64, hexc("F3D36B"), 'black')


def s2(c, t, d, m):
    room(c, hexc("CFD6DF"), hexc("B7BFC9"))
    rrect(c, 650, 330, 300, 340, 10); stroke_fill(c, hexc("E9F1F6"), 5)
    bed(c, 520, 1250, 1.0, sleeper=SHIRT)
    phone(c, 880, 1180, 0.5, 1.2, lines=2)
    if t > m[0] - 0.2:
        bubble(c, W / 2, 780, 520, "もう、\nつかれた…", 52, alpha=ease((t - m[0] + 0.2) / 0.3))


def desert(c, t):
    sky(c, hexc("F7D9A8"), hexc("F6EBDD")); sun(c, 860, 420, 80, t)
    c.set_source_rgb(*hexc("E6C995")); c.rectangle(0, 1120, W, 900); c.fill()
    for x, y in [(150, 1180), (900, 1220)]: ellipse(c, x, y, 120, 26, hexc("D9B97E"), 0, False)


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t); return
    desert(c, t)
    bush(c, 700, 1180, 1.5, hexc("9AB25A"))
    person(c, 560, 1300, 1.15, ELI, beard=True, t=t, sad=True)
    if t > m[0] + 3.0:
        bubble(c, 500, 760, 640, "神さま、\nもう十分です。", 50, alpha=ease((t - m[0] - 3.0) / 0.3))


def s4(c, t, d, m):
    desert(c, t)
    bush(c, 700, 1180, 1.5, hexc("9AB25A"))
    lying(c, 520, 1260, 1.0, ELI, t=t, hair=None)
    presence(c, 820, 900, t, 120, 0.6)
    if t > m[0]:
        a = ease((t - m[0]) / 0.4)
        ellipse(c, 380, 1300, 50, 30, hexc("E8C07A"), 4)
        rrect(c, 260, 1230, 60, 80, 14); stroke_fill(c, hexc("BFE0EE"), 4)
        glow(c, 340, 1280, 120, (1, 0.9, 0.6), 0.4 * a)
    else:
        bubble(c, 760, 680, 520, "起きて、\n食べなさい。", 48, col=hexc("FFF6D8"), alpha=ease(t / 0.3))


def s5(c, t, d, m):
    desert(c, t)
    bush(c, 700, 1180, 1.5, hexc("9AB25A"))
    if t < m[0]:
        person(c, 520, 1300, 1.1, ELI, beard=True, t=t, arm=1.2)
        ellipse(c, 610, 1150, 36, 22, hexc("E8C07A"), 4)
    else:
        lying(c, 520, 1260, 1.0, ELI, t=t)
        for i in range(3): text_c(c, "z", 640 + i * 40, 1080 - i * 50, 44 + i * 10, hexc("5C554C"), 'black')
        heart(c, 820, 900, 0.6, PINK, 0.7 * ease((t - m[0]) / 0.4))


def s6(c, t, d, m):
    room(c, hexc("FBEFD2"), hexc("E6D3B0")); beams(c, t, 0.3)
    rrect(c, 650, 330, 300, 340, 10); stroke_fill(c, hexc("FFF6D8"), 5)
    person(c, W / 2, 1270, 1.2, SHIRT, t=t, hair=HAIR, arm=1.0)
    rrect(c, W / 2 + 60, 1110, 60, 60, 10); stroke_fill(c, (1, 1, 1), 4)
    for i in range(3):
        c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(4); c.new_path(); c.move_to(W / 2 + 76 + i * 14, 1100); c.curve_to(W / 2 + 66 + i * 14, 1080, W / 2 + 86 + i * 14, 1060, W / 2 + 76 + i * 14, 1040); c.stroke()


SCENES = [
    dict(k="s1", voice=["毎日、おそくまで、がんばってきた。", "でも、ある日、急に、なにもする気が、なくなった。"], cap=["毎日、遅くまで\nがんばってきた。", "でもある日、急に\nなにもする気がなくなった。"], en="I worked late every day. Then one day, I just couldn't anymore.", fn=s1),
    dict(k="s2", voice=["休みの日も、ベッドから、起き上がれない。", "もう、つかれた。"], cap=["休みの日も、\nベッドから起き上がれない。", "もう、つかれた。"], en="Even on days off, I can't get out of bed.", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人がいます。", "大きな働きをした預言者エリヤは、荒野で、木の下に、すわりこみ、神さま、もう十分です、と言いました。"], cap=["聖書にも、\n同じような人がいます。", "預言者エリヤは、荒野で\n木の下にすわりこみ\n「もう十分です」と言いました。"], en="After great work, the prophet Elijah sat under a tree and said, 'Enough, Lord.'", fn=s3),
    dict(k="s4", voice=["すると、天使が、エリヤにふれて、起きて、食べなさい、と言いました。", "そこには、焼きたてのパンと、水がありました。"], cap=["すると天使がエリヤにふれて\n「起きて食べなさい」\nと言いました。", "そこには、焼きたてのパンと\n水がありました。"], en="An angel touched him: 'Get up and eat.' There was bread and water.", fn=s4),
    dict(k="s5", voice=["エリヤは、食べて、また、ねむりました。", "神さまは、しかるより先に、まず、休ませて、食べさせてくれたのです。"], cap=["エリヤは食べて、\nまた、ねむりました。", "神さまは、しかるより先に、\nまず休ませて、\n食べさせてくれたのです。"], en="Before anything else, God let him rest and eat.", fn=s5),
    dict(k="s6", voice=["つかれたら、休んでいい。", "神さまは、あなたが、また歩けるまで、待っていてくれる。"], cap=["つかれたら、\n休んでいい。", "神さまは、あなたが\nまた歩けるまで\n待っていてくれる。"], en="It's okay to rest. God waits until you can walk again.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
