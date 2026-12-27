from modern import *

NO = 5
TITLE = "だれにも言えない悩みと、ハンナ"
SLUG = "now05_hannah"
HOOK = "だれにもわかってもらえない\n悩み、ある？"
END = ("ことばにならなくても、\n神さまは聞いている。", "サムエル記上 1章")
HAN = hexc("B98AB0")
PEN = hexc("D9A35F")
ELIP = hexc("C9B79A")


def cafe(c):
    room(c, hexc("F6E2C6"), hexc("D9B98A"))
    for x in (200, 880):
        rrect(c, x - 70, 360, 140, 200, 10); stroke_fill(c, hexc("FFF6D8"), 5)
    rrect(c, 180, 1110, 720, 30, 10); stroke_fill(c, hexc("B98B5E"), 5)


def s1(c, t, d, m):
    cafe(c)
    person(c, 260, 1300, 0.95, SHIRT2, t=t, hair=HAIR)
    person(c, 820, 1300, 0.95, SHIRT3, t=t, hair=hexc("6A4A30"))
    person(c, 540, 1300, 1.05, SHIRT, t=t, hair=HAIR)
    text_c(c, "あはは！", 260, 960, 44, hexc("5C554C")); text_c(c, "わかる〜", 820, 960, 44, hexc("5C554C"))
    if t > m[0]:
        bubble(c, 540, 700, 600, "（ほんとは、\nつらい）", 46, col=hexc("E9EEF2"), alpha=ease((t - m[0]) / 0.3))


def s2(c, t, d, m):
    room(c, hexc("343B55"), hexc("2A2F45"))
    person(c, W / 2, 1290, 1.15, SHIRT, t=t, hair=HAIR, sad=True)
    phone(c, W / 2 + 120, 1100, 0.7, 0.2, lines=1)
    if t < m[0]:
        text_c(c, "あのね、じつは…", W / 2 + 120, 860, 40, (1, 1, 1), alpha=0.5 + 0.5 * math.sin(t * 5) ** 2)
    else:
        text_c(c, "（消す）", W / 2 + 120, 860, 44, hexc("CFD6E8"))


def temple(c, t):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7"))
    c.set_source_rgb(*hexc("E6D3B0")); c.rectangle(0, 1140, W, 900); c.fill()
    for x in (140, 940):
        rrect(c, x - 34, 520, 68, 620, 10); stroke_fill(c, hexc("E8D4AE"), 5)
    c.new_path(); c.move_to(60, 520); c.line_to(W - 60, 520); c.line_to(W / 2, 400); c.close_path(); stroke_fill(c, hexc("D9A35F"), 5)


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t); return
    temple(c, t)
    person(c, 380, 1300, 1.1, HAN, t=t, hair=hexc("4A3428"), sad=True)
    person(c, 760, 1300, 1.0, PEN, t=t, hair=hexc("2A2622"), arm=1.2)
    if t > m[0] + 3.0:
        text_c(c, "クスクス…", 760, 960, 46, hexc("5C554C"), alpha=ease((t - m[0] - 3.0) / 0.3))


def s4(c, t, d, m):
    temple(c, t)
    glow(c, W / 2, 900, 320, (1, 0.93, 0.62), 0.35)
    person(c, W / 2, 1310, 1.2, HAN, t=t, hair=hexc("4A3428"), sad=True, arm=2.4)
    person(c, 900, 1290, 0.9, ELIP, beard=True, t=t)
    for i in range(3):
        y = 1050 + ((t * 100 + i * 40) % 100)
        ellipse(c, W / 2 - 20 + i * 20, y, 6, 10, hexc("BFE0EE"), 2)
    if t > m[0]:
        text_c(c, "（声は出さずに）", W / 2, 740, 48, hexc("5C554C"))


def s5(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, W / 2, 1300, 1.25, HAN, t=t, hair=hexc("4A3428"), arm=1.4 if t > m[0] else 0.3)
    if t > m[0]:
        a = ease((t - m[0]) / 0.5)
        circle(c, W / 2 + 90, 1100, 46 * a + 0.1, hexc("F5D3B3"), 5)
        heart(c, W / 2, 860, 0.8, PINK, 0.8 * a)
    else:
        text_c(c, "顔が、明るく", W / 2, 760, 64, GREEN, 'black', alpha=ease(t / 0.3))


def s6(c, t, d, m):
    room(c, hexc("3A4262"), hexc("2E3346"))
    glow(c, W / 2, 1000, 380, (1, 0.93, 0.62), 0.45)
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, arm=2.4)
    for i in range(6): sparkle(c, 300 + i * 100, 780 + (i % 2) * 60, 16, t, i)


SCENES = [
    dict(k="s1", voice=["みんなの前では、笑ってる。", "でも、ほんとうは、だれにも言えない、悩みがある。"], cap=["みんなの前では、\n笑ってる。", "でも本当は、\nだれにも言えない悩みがある。"], en="I smile in front of everyone. But there's something I can't tell anyone.", fn=s1),
    dict(k="s2", voice=["話そうとしても、うまく言えない。", "わかってもらえない気がして。"], cap=["話そうとしても、\nうまく言えない。", "わかってもらえない\n気がして。"], en="I try to say it, but I can't find the words.", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人がいます。", "ハンナは、子どもが、ほしくてたまらないのに、さずかりませんでした。それを、からかう人も、いました。"], cap=["聖書にも、\n同じような人がいます。", "ハンナは子どもがほしいのに\nさずかりませんでした。\nからかう人もいました。"], en="Hannah longed for a child, and others mocked her.", fn=s3),
    dict(k="s4", voice=["ハンナは、神さまの家で、心の中の、すべてを、神さまに、打ち明けました。", "声は出さずに、くちびるだけが、動いていました。"], cap=["ハンナは神さまの家で\n心の中のすべてを\n神さまに打ち明けました。", "声は出さずに、\nくちびるだけが\n動いていました。"], en="In God's house she poured out her heart, silently.", fn=s4),
    dict(k="s5", voice=["祈ったあと、ハンナの顔は、もう、悲しそうでは、ありませんでした。", "そして神さまは、ハンナに、男の子、サムエルを、与えてくださいました。"], cap=["祈ったあと、ハンナの顔は\nもう悲しそうでは\nありませんでした。", "そして神さまは、\n男の子サムエルを\n与えてくださいました。"], en="After praying, her face was no longer sad. God later gave her a son, Samuel.", fn=s5),
    dict(k="s6", voice=["ことばにならない思いも、神さまには、そのまま言っていい。", "神さまは、ちゃんと、聞いている。"], cap=["ことばにならない思いも、\nそのまま神さまに言っていい。", "神さまは、\nちゃんと聞いている。"], en="Even feelings without words — God is listening.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
