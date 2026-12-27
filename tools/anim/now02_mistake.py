from modern import *

NO = 2
TITLE = "仕事の大失敗と、ペテロ"
SLUG = "now02_mistake"
HOOK = "大失敗して、\n合わせる顔がない…"
END = ("失敗で、\n物語は終わらない。", "ルカによる福音書 22章54〜62節／ヨハネによる福音書 21章")
PET = hexc("6B8FA8")
MAID = hexc("C98A6A")


def s1(c, t, d, m):
    office(c, t)
    desk(c, W / 2, 1100, 600)
    laptop(c, W / 2 + 80, 1100, 1.0)
    papers(c, W / 2 - 170, 1100, 6)
    worker(c, W / 2, 1300, 1.15, SHIRT, t=t, sad=True)
    if t < m[0]:
        badge(c, W / 2 + 80, 900, "エラー", hexc("E85D5D"), 44)
    else:
        for i, x in enumerate([150, 930]):
            worker(c, x, 1290, 0.85, [SHIRT2, SHIRT3][i], t=t, tiecol=None)
        text_c(c, "えっ…", 150, 960, 44, hexc("5C554C")); text_c(c, "どうするの…", 930, 960, 44, hexc("5C554C"))


def s2(c, t, d, m):
    room(c, hexc("343B55"), hexc("2A2F45"))
    bed(c, 540, 1240, 1.0, sleeper=SHIRT)
    if t > m[0] - 0.2:
        bubble(c, W / 2, 760, 660, "あの日に、\nもどれたらいいのに。", 46, alpha=ease((t - m[0] + 0.2) / 0.3))


def fire_night(c, t):
    bg = hexc("2A2F45"); c.set_source_rgb(*bg); c.paint(); stars(c, t, 26); moon(c, 860, 360, 56, bg)
    c.set_source_rgb(*hexc("3E3A36")); c.rectangle(0, 1150, W, 800); c.fill()
    wall(c, 0, 1150, W, 360, hexc("6E6253"))


def flame(c, x, y, t, s=1.0):
    glow(c, x, y - 40 * s, 220 * s, (1, 0.7, 0.3), 0.5)
    for i, (col, r) in enumerate([(hexc("E3703B"), 60), (hexc("F3B24B"), 40), (hexc("F7E08A"), 22)]):
        k = math.sin(t * 9 + i) * 6
        c.new_path(); c.move_to(x - r * s, y); c.curve_to(x - r * s, y - (r + 30) * s, x + k, y - (r * 2.2 + 30) * s, x, y - (r * 2.4 + 20) * s)
        c.curve_to(x + k, y - (r * 2.2 + 30) * s, x + r * s, y - (r + 30) * s, x + r * s, y); c.close_path(); stroke_fill(c, col, 4)


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t); return
    fire_night(c, t)
    flame(c, 560, 1250, t)
    person(c, 330, 1290, 1.05, PET, beard=False, t=t, hair=HAIR, sad=True)
    person(c, 800, 1290, 0.95, MAID, t=t, hair=hexc("5A3A28"), arm=1.4)
    tt = t - m[0]
    for i in range(3):
        if tt > 1.0 + i * 1.3:
            text_c(c, "知らない！", 330, 900 - i * 90, 52, (1, 1, 1), 'black', alpha=ease((tt - 1.0 - i * 1.3) / 0.3))


def rooster(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    ellipse(c, 0, -60, 70, 52, hexc("F6F1E7"), 5)
    circle(c, 52, -120, 30, hexc("F6F1E7"), 5)
    for i in range(3): circle(c, 40 + i * 14, -156 + (i % 2) * 6, 12, hexc("D9574E"), 3)
    c.new_path(); c.move_to(80, -122); c.line_to(104, -114); c.line_to(80, -106); c.close_path(); stroke_fill(c, hexc("F3B24B"), 3)
    eye(c, 60, -126, 4)
    for i, col in enumerate([hexc("2F4A3A"), hexc("A33E4A"), hexc("E3A04B")]):
        ellipse(c, -70, -90 + i * 22, 40, 14, col, 4, rot=-0.6)
    c.restore()


def s4(c, t, d, m):
    fire_night(c, t)
    rooster(c, 830, 1160, 1.0, t)
    if t < m[0]:
        text_c(c, "コケコッコー", 760, 860, 52, hexc("F3D36B"), 'black')
    person(c, 380, 1300, 1.2, PET, t=t, hair=HAIR, sad=True)
    for i in range(3):
        y = 1100 + ((t * 120 + i * 40) % 120)
        ellipse(c, 360 + i * 30, y, 7, 11, hexc("BFE0EE"), 2)


def lake_morning(c, t):
    sky(c, hexc("FBD9B0"), hexc("F6EBDD")); sun(c, 540, 700, 90, t)
    waves(c, 900, t, hexc("8FC1D9"), 10, 0.6, hexc("6FA3BE"))
    c.set_source_rgb(*hexc("E6D3B0")); c.rectangle(0, 1120, W, 900); c.fill()


def s5(c, t, d, m):
    lake_morning(c, t)
    boat(c, 860, 960, 0.6)
    flame(c, 500, 1220, t, 0.7)
    for i in range(3): small_fish(c, 440 + i * 60, 1250, 0.8, hexc("9FB8C8"), t)
    presence(c, 700, 1060, t, 150, 0.75)
    person(c, 260, 1290, 1.1, PET, t=t, hair=HAIR, arm=1.0 if t > m[0] else 0.2)
    if t > m[0]:
        bubble(c, 640, 640, 620, "わたしを\n愛するか。", 52, col=hexc("FFF6D8"), alpha=ease((t - m[0]) / 0.3))


def s6(c, t, d, m):
    office(c, t)
    beams(c, t, 0.25)
    desk(c, W / 2, 1100, 600); laptop(c, W / 2 + 80, 1100, 1.0)
    worker(c, W / 2, 1300, 1.2, SHIRT, t=t, arm=1.5)
    if t > m[0]:
        for i in range(6): sparkle(c, 260 + i * 110, 760 + (i % 2) * 60, 18, t, i)


SCENES = [
    dict(k="s1", voice=["仕事で、大きなミスを、してしまった。", "みんなに、めいわくをかけて、合わせる顔がない。"], cap=["仕事で、\n大きなミスをしてしまった。", "みんなに迷惑をかけて、\n合わせる顔がない。"], en="I made a huge mistake at work. I can't face anyone.", fn=s1),
    dict(k="s2", voice=["もう、だれにも、会いたくない。", "あの日に、もどれたらいいのに。"], cap=["もう、だれにも\n会いたくない。", "あの日に、\nもどれたらいいのに。"], en="I don't want to see anyone. I wish I could go back.", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人がいます。", "イエスさまの弟子ペテロは、こわくなって、イエスさまなんか知らない、と、さんかいも言ってしまいました。"], cap=["聖書にも、\n同じような人がいます。", "弟子のペテロは、こわくなって\n「イエスなんか知らない」と\n3回も言ってしまいました。"], en="Peter, Jesus' disciple, denied knowing him three times.", fn=s3),
    dict(k="s4", voice=["にわとりが鳴いたとき、ペテロは、外に出て、はげしく泣きました。", "合わせる顔なんて、ありませんでした。"], cap=["にわとりが鳴いたとき、\nペテロは外に出て\nはげしく泣きました。", "合わせる顔なんて、\nありませんでした。"], en="When the rooster crowed, Peter went out and wept bitterly.", fn=s4),
    dict(k="s5", voice=["でも、よみがえったイエスさまは、ペテロに会いに来て、朝ごはんを用意してくれました。", "そして、わたしを愛するか、と、さんかい聞いて、もう一度、大切な仕事を、まかせたのです。"], cap=["でも、よみがえったイエスさまは\nペテロに会いに来て、\n朝ごはんを用意してくれました。", "「わたしを愛するか」と3回聞いて、\nもう一度、大切な仕事を\nまかせたのです。"], en="The risen Jesus made him breakfast and gave him a new start.", fn=s5),
    dict(k="s6", voice=["失敗で、あなたの物語は、終わらない。", "神さまは、もう一度、立たせてくれる。"], cap=["失敗で、\nあなたの物語は終わらない。", "神さまは、\nもう一度立たせてくれる。"], en="Your story doesn't end with failure. God lifts you up again.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
