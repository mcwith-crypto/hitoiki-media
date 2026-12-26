from story import *

NO = 7
TITLE = "バベルの塔｜創世記11章"
SLUG = "babel"
HOOK = "世界のことばが\nバラバラになった理由"
END = ("ひとりで、\nてっぺんを目指さなくていい。", "創世記 11章1〜9節")
COLS = [hexc("7FA0B8"), hexc("C98E8A"), hexc("B8A57E"), hexc("E3A04B"), hexc("8DB255")]


def plain(c, t):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7")); sun(c, 880, 380, 60, t)
    c.set_source_rgb(*hexc("E6D3A6")); c.rectangle(0, 1150, W, 800); c.fill()


def crowd(c, t, xs, y=1290, walk=False, arm=0.0, sad=False):
    for i, x in enumerate(xs):
        person(c, x, y + (i % 2) * 18, 0.7, COLS[i % 5], t=t + i, walk=walk, hair=hexc(["3E2E22", "6B4A33", "5A3E2A"][i % 3]), arm=arm, sad=sad)


def s1(c, t, d, m):
    plain(c, t)
    c.save(); c.translate(W / 2, 1180); c.scale(0.62, 0.62); tower(c, 0, 0, 7, 1.0); c.restore()
    cloud(c, 170, 1000, 0.8, (1, 1, 1), 0.9); cloud(c, 900, 960, 0.7, (1, 1, 1), 0.9)
    crowd(c, t, [160, 300, 780, 920])
    title_pop(c, t, "天までとどく？", "バベルの塔", 700, 830)


def s2(c, t, d, m):
    plain(c, t)
    n = int(ease(t / d) * 12)
    for i in range(n):
        rrect(c, 380 + (i % 4) * 82, 1230 - (i // 4) * 42, 78, 38, 5); stroke_fill(c, hexc("D9A35F"), 4)
    crowd(c, t, [140, 260, 820, 950], arm=0.8)
    if t < m[0] + 0.3:
        for i, x in enumerate([200, 880]):
            speech(c, x, 980, "やあ！", 40)


def s3(c, t, d, m):
    plain(c, t)
    tower(c, W / 2, 1180, 6, ease(t / d) * 0.6 + 0.2)
    crowd(c, t, [130, 250, 830, 950], arm=1.8 if t > m[0] else 0.6)
    if t > m[0] - 0.1:
        sc, k = pop(t, m[0] - 0.1)
        c.save(); c.translate(W / 2, 600); c.scale(sc, sc); c.translate(-W / 2, -600)
        speech(c, W / 2, 640, "天まで\nとどかせよう！", 56); c.restore()


def s4(c, t, d, m):
    k = ease(t / d)
    sky(c, hexc("BFE0EE"), hexc("F6F1E7"))
    c.save(); c.translate(0, k * 260)
    c.set_source_rgb(*hexc("E6D3A6")); c.rectangle(0, 1150, W, 800); c.fill()
    tower(c, W / 2, 1180, 12, 0.7 + 0.3 * k)
    c.restore()
    cloud(c, 260, 520 + k * 120, 1.1, (1, 1, 1), 0.95); cloud(c, 840, 640 + k * 120, 1.0, (1, 1, 1), 0.95)
    if t > m[0]:
        beams(c, t, 0.3 * ease((t - m[0]) / 0.6))


def s5(c, t, d, m):
    plain(c, t)
    tower(c, W / 2, 1180, 8, 1.0)
    crowd(c, t, [120, 260, 400, 680, 820, 960], sad=t > m[0])
    words = ["Hello", "こんにちは", "Hola", "你好", "안녕", "Bonjour"]
    for i, x in enumerate([150, 300, 450, 640, 790, 940]):
        if t > 0.3 + i * 0.25:
            sc, k = pop(t, 0.3 + i * 0.25)
            c.save(); c.translate(x, 940 - (i % 2) * 90); c.scale(sc * 0.8, sc * 0.8); c.translate(-x, -(940 - (i % 2) * 90))
            speech(c, x, 940 - (i % 2) * 90, words[i] if t < m[0] else words[i] + "？", 40); c.restore()


def s6(c, t, d, m):
    plain(c, t)
    tower(c, W / 2, 1180, 8, 1.0)
    k = ease(t / d)
    for i, (dx, col) in enumerate(zip([-1, 1, -1, 1, -1, 1], COLS + [COLS[0]])):
        x = W / 2 + dx * (150 + i * 30 + k * 500)
        person(c, x, 1290 + (i % 3) * 20, 0.65, col, t=t + i, walk=True, hair=hexc("3E2E22"))


def s7(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, W / 2, 1260, 1.3, COLS[0], t=t, hair=hexc("5A3E2A"), arm=1.6)
    glow(c, W / 2, 900, 380, (1, 0.92, 0.6), 0.35)


SCENES = [
    dict(k="s1", voice=["天まで、とどく塔を、作ろうとした人たち。", "バベルの塔の、お話です。"], cap=["天までとどく塔を\n作ろうとした人たち。", "バベルの塔の\nお話です。"], en="The people who tried to build a tower to heaven.", fn=s1),
    dict(k="s2", voice=["むかし、世界中の人は、ひとつのことばを、話していました。", "人々は、れんがを焼いて、町を作りはじめました。"], cap=["むかし、世界中の人は\nひとつのことばを話していました。", "人々はれんがを焼いて\n町を作りはじめました。"], en="Long ago, the whole world had one language.", fn=s2),
    dict(k="s3", voice=["そして、言いました。", "天まで、とどく塔を建てて、自分たちの名を、あげよう。"], cap=["そして、\n言いました。", "「天までとどく塔を建てて\n自分たちの名をあげよう。」"], en="“Let us build a tower to the heavens and make a name for ourselves.”", fn=s3),
    dict(k="s4", voice=["塔は、どんどん、高くなりました。", "神さまは、天から、くだって、それを見ました。"], cap=["塔は、どんどん\n高くなりました。", "神さまは天からくだって\nそれを見ました。"], en="The tower grew higher. The Lord came down to see it.", fn=s4),
    dict(k="s5", voice=["神さまは、人々のことばを、ばらばらにしました。", "すると、話が、通じなくなりました。"], cap=["神さまは、人々のことばを\nばらばらにしました。", "すると、話が\n通じなくなりました。"], en="God confused their language, and they could not understand each other.", fn=s5),
    dict(k="s6", voice=["塔づくりは、止まり、", "人々は、世界中に、ちらばっていきました。"], cap=["塔づくりは\n止まり、", "人々は世界中に\nちらばっていきました。"], en="They stopped building and were scattered over the earth.", fn=s6),
    dict(k="s7", voice=["高いところを、ひとりで、目指さなくていい。", "神さまのほうから、あなたのところへ、来てくれる。"], cap=["高いところを、\nひとりで目指さなくていい。", "神さまのほうから\nあなたのところへ来てくれる。"], en="You don't have to climb to heaven alone. God comes down to you.", fn=s7),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
