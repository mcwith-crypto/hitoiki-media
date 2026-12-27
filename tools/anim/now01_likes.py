from modern import *

NO = 1
TITLE = "「いいね」の数と、ダビデ"
SLUG = "now01_likes"
HOOK = "「いいね」の数で、\n自分の価値が決まる？"
END = ("神さまは、\nあなたの心を見ている。", "サムエル記上 16章1〜13節")
SAM = hexc("C9B79A")
BRO = [hexc("A33E4A"), hexc("6B7FA8"), hexc("8A6A9A"), hexc("7A8A5A")]
DAV = hexc("D9B36B")


def night_room(c, t):
    room(c, hexc("343B55"), hexc("2A2F45"))
    rrect(c, 700, 330, 260, 320, 10); stroke_fill(c, hexc("1E2233"), 5); stars(c, t, 0)
    for i in range(5): circle(c, 740 + (i * 53) % 200, 380 + (i * 71) % 220, 4, (1, 1, 0.85), 0, False)


def s1(c, t, d, m):
    night_room(c, t)
    bed(c, 520, 1240, 1.0)
    person(c, 420, 1230, 1.0, SHIRT, t=t, hair=HAIR)
    glow(c, 560, 1000, 200, (0.75, 0.88, 1), 0.35)
    phone(c, 560, 1000, 0.9, -0.15)
    if t > m[0]:
        a = ease((t - m[0]) / 0.3)
        badge(c, 300, 760, "友だち ♡100", hexc("E85D5D"), 40) if a > 0.1 else None
        badge(c, 780, 820, "わたし ♡3", hexc("9AA3A8"), 40) if a > 0.1 else None


def s2(c, t, d, m):
    night_room(c, t)
    person(c, W / 2, 1270, 1.2, SHIRT, t=t, hair=HAIR, sad=True)
    phone(c, 700, 1080, 0.6, 0.3, screen=hexc("9AA3A8"), lines=2)
    if t > m[0] - 0.3:
        bubble(c, W / 2, 700, 640, "わたしって、\n価値ないのかな…", 46, alpha=ease((t - m[0] + 0.3) / 0.3))


def field(c):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1100)


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t); return
    field(c)
    tt = t - m[0]
    person(c, 220, 1270, 1.1, SAM, beard=True, t=t, arm=1.0)
    horn(c, 290, 1150, 0.6, 0.4)
    for i, col in enumerate(BRO):
        person(c, 480 + i * 150, 1280, 1.0 + (0.08 if i == 0 else 0), col, t=t, hair=HAIR)


def s4(c, t, d, m):
    field(c)
    person(c, 220, 1270, 1.1, SAM, beard=True, t=t, arm=0.6)
    person(c, 520, 1290, 1.35, BRO[0], t=t, hair=HAIR)
    for i, col in enumerate(BRO[1:]):
        person(c, 700 + i * 130, 1280, 0.95, col, t=t, hair=HAIR)
    if t < m[0]:
        bubble(c, 300, 690, 420, "この人だ！", 44, alpha=ease(t / 0.3))
    else:
        glow(c, W / 2, 520, 300, (1, 0.93, 0.62), 0.5)
        bubble(c, W / 2, 620, 760, "人はうわべを見る。\nわたしは心を見る。", 48, col=hexc("FFF6D8"), alpha=ease((t - m[0]) / 0.3))


def s5(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); hills(c, 1120)
    for i, (x, y) in enumerate([(160, 1230), (300, 1290), (860, 1250), (960, 1300)]):
        sheep(c, x, y, 0.9, t, walk=False)
    person(c, W / 2, 1290, 1.0, DAV, t=t, hair=hexc("8A5A30"), arm=1.2 if t > m[0] else 0.2)
    staff(c, W / 2 + 70, 1290, 0.9)
    if t > m[0]:
        glow(c, W / 2, 1100, 260, (1, 0.93, 0.62), 0.4 * ease((t - m[0]) / 0.4))
        text_c(c, "末っ子のダビデ", W / 2, 700, 72, GREEN, 'black', alpha=ease((t - m[0]) / 0.3))


def s6(c, t, d, m):
    room(c, hexc("FBEFD2"), hexc("E6D3B0")); beams(c, t, 0.3)
    person(c, W / 2, 1270, 1.25, SHIRT, t=t, hair=HAIR, arm=1.4)
    phone(c, 230, 1220, 0.55, 1.4, screen=hexc("9AA3A8"), lines=0)
    heart(c, W / 2, 860, 0.9, PINK, 0.85)
    for i in range(6): sparkle(c, 300 + i * 100, 760 + (i % 2) * 60, 18, t, i)


SCENES = [
    dict(k="s1", voice=["寝る前に、つい、SNSを見てしまう。", "友だちの投稿には、いいねが、ひゃく。わたしのは、さん。"], cap=["寝る前に、\nついSNSを見てしまう。", "友だちは「いいね」100。\nわたしは、3。"], en="Scrolling before bed: my friend got 100 likes. I got 3.", fn=s1),
    dict(k="s2", voice=["なんだか、", "自分には、価値がないような気がしてくる。"], cap=["なんだか、", "自分には価値がないような\n気がしてくる。"], en="Somehow, I start to feel worthless.", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人がいます。", "神さまは、サムエルに、エッサイの息子の中から、王を選ぶように言いました。"], cap=["聖書にも、\n同じような人がいます。", "神さまはサムエルに、\nエッサイの息子から\n王を選ぶよう言いました。"], en="In the Bible, God sent Samuel to choose a king from Jesse's sons.", fn=s3),
    dict(k="s4", voice=["背が高くて、見た目のりっぱな兄。サムエルは、この人だ、と思いました。", "でも神さまは言いました。人は、うわべを見るけれど、わたしは、心を見る。"], cap=["見た目のりっぱな兄。\nサムエルは「この人だ」\nと思いました。", "でも神さまは言いました。\n「人はうわべを見る。\nわたしは心を見る。」"], en="People look at the outside; God looks at the heart.", fn=s4),
    dict(k="s5", voice=["選ばれたのは、その場に、呼ばれてもいなかった、", "羊かいの、末っ子、ダビデでした。"], cap=["選ばれたのは、\nその場に呼ばれてもいなかった、", "羊かいの末っ子、\nダビデでした。"], en="God chose David, the youngest shepherd no one had even called.", fn=s5),
    dict(k="s6", voice=["いいねの数は、あなたの、ねうちじゃない。", "神さまは、あなたの、心を見ている。"], cap=["「いいね」の数は、\nあなたの値うちじゃない。", "神さまは、\nあなたの心を見ている。"], en="Likes don't measure your worth. God sees your heart.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
