from story import *

NO = 11
TITLE = "少年サムエル｜サムエル記上3章"
SLUG = "samuel"
HOOK = "夜中に、だれかが\n名前を呼んだ…"
END = ("神さまは、\nあなたの名前を知っている。", "サムエル記上 3章1〜10節")
SAM = hexc("7FA0B8")
ELIC = hexc("A99BD1")


def temple_night(c, t):
    bg = hexc("2A3150")
    c.set_source_rgb(*bg); c.paint(); stars(c, t, 30, seed=3)
    c.set_source_rgb(*hexc("4A4060")); c.rectangle(0, 700, W, 1400); c.fill()
    for x in (90, 990):
        rrect(c, x - 34, 700, 68, 600, 10); stroke_fill(c, hexc("6A5E80"), 5)
    c.set_source_rgb(*hexc("5A5070")); c.rectangle(0, 1180, W, 800); c.fill()
    lamp(c, W / 2, 900, 1.2, t)


def bed(c, x, y, sleeping=True, t=0, sit=False):
    rrect(c, x - 150, y - 40, 300, 60, 18); stroke_fill(c, hexc("C98B5A"), 5)
    if sleeping:
        circle(c, x - 100, y - 70, 40, hexc("F5D3B3"), 5)
        c.new_path(); c.arc(x - 100, y - 78, 41, math.pi * 1.05, math.pi * 1.95); c.close_path(); stroke_fill(c, hexc("6B4A33"), 4)
        c.set_source_rgb(*INK); c.set_line_width(4)
        for ex in (-114, -86): c.new_path(); c.arc(x - 100 + ex + 100, y - 70, 7, 0.1 * math.pi, 0.9 * math.pi); c.stroke()
        rrect(c, x - 70, y - 90, 210, 60, 26); stroke_fill(c, SAM, 5)
        text_c(c, "z z", x + 60, y - 120 - (t * 20) % 30, 40, (1, 1, 1))


def s1(c, t, d, m):
    temple_night(c, t)
    bed(c, W / 2, 1230, True, t)
    title_pop(c, t, "名前を呼ばれた夜", "少年サムエル", col=hexc("F3D36B"), scol=(1, 1, 1))


def s2(c, t, d, m):
    temple_night(c, t)
    person(c, 820, 1250, 1.0, ELIC, beard=True, t=t)
    if t < m[0]:
        person(c, 380, 1250, 0.85, SAM, t=t, hair=hexc("6B4A33"))
    else:
        bed(c, 380, 1250, True, t)
        a = ease((t - m[0]) / 0.3)
        c.save(); c.translate(380, 900); c.rotate(math.sin(t * 6) * 0.05)
        text_c(c, "サムエル…", 0, 0, 64, hexc("F3D36B"), 'black', alpha=a); c.restore()
        glow(c, 380, 880, 260, (1, 0.92, 0.6), 0.25 * a)


def s3(c, t, d, m):
    temple_night(c, t)
    person(c, 820, 1250, 1.0, ELIC, beard=True, t=t, arm=0.0 if t < m[0] else 1.2)
    x = lerp(300, 640, ease(t / (m[0] + 0.2)))
    person(c, x, 1260, 0.85, SAM, t=t, walk=t < m[0], hair=hexc("6B4A33"), arm=1.4)
    if t < m[0]:
        speech(c, x, 960, "はい、\nここにいます！", 46)
    else:
        speech(c, 820, 900, "呼んでないよ。\nおやすみ。", 46)


def s4(c, t, d, m):
    temple_night(c, t)
    n = min(3, int(t / (m[0] / 3)) + 1) if t < m[0] else 3
    c.save(); rrect(c, W / 2 - 150, 560, 300, 120, 30); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); c.restore()
    text_c(c, f"{n}回目", W / 2, 645, 66, hexc("4F6E8C"), 'black')
    person(c, 640, 1260, 0.85, SAM, t=t, hair=hexc("6B4A33"))
    person(c, 820, 1250, 1.0, ELIC, beard=True, t=t, arm=1.4 if t > m[0] else 0)
    if t > m[0]:
        text_c(c, "！", 880, 960, 100, hexc("E3A04B"), 'black')


def s5(c, t, d, m):
    temple_night(c, t)
    if t < m[0]:
        person(c, 460, 1260, 0.85, SAM, t=t, hair=hexc("6B4A33"))
        person(c, 680, 1250, 1.0, ELIC, beard=True, t=t, arm=0.8)
    else:
        a = ease((t - m[0]) / 0.5)
        glow(c, W / 2, 900, 600, (1, 0.92, 0.6), 0.45 * a)
        person(c, W / 2, 1260, 1.0, SAM, t=t, hair=hexc("6B4A33"), arm=2.4)
        speech(c, W / 2, 880, "お話しください。\nしもべは聞いております。", 46, a)


def s6(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, W / 2, 1260, 1.3, SAM, t=t, hair=hexc("6B4A33"), arm=1.6)
    if t > m[0] - 0.4:
        text_c(c, "（あなたの名前）", W / 2, 900, 56, hexc("E3A04B"), 'black', alpha=ease((t - m[0] + 0.4) / 0.4))


SCENES = [
    dict(k="s1", voice=["夜中に、名前を、呼ばれた少年。", "サムエルの、お話です。"], cap=["夜中に\n名前を呼ばれた少年。", "サムエルの\nお話です。"], en="The boy who heard his name in the night — Samuel.", fn=s1),
    dict(k="s2", voice=["少年サムエルは、神さまの宮で、祭司エリと、くらしていました。", "ある夜、サムエルは、名前を呼ぶ声を、聞きました。"], cap=["少年サムエルは、神さまの宮で\n祭司エリとくらしていました。", "ある夜、サムエルは\n名前を呼ぶ声を聞きました。"], en="Young Samuel served in God's house with the priest Eli. One night, he heard his name.", fn=s2),
    dict(k="s3", voice=["はい、ここにいます。サムエルは、エリのところへ、走っていきました。", "でも、エリは、呼んでいないよ、と言いました。"], cap=["「はい、ここにいます。」\nサムエルはエリのところへ。", "でもエリは\n「呼んでいないよ」と言いました。"], en="“Here I am!” he ran to Eli. But Eli said, “I did not call you.”", fn=s3),
    dict(k="s4", voice=["同じことが、さんかい、つづきました。", "エリは、気づきました。神さまが、サムエルを、呼んでいるのだ。"], cap=["同じことが\n3回つづきました。", "エリは気づきました。\n神さまがサムエルを呼んでいる。"], en="It happened three times. Then Eli understood: God was calling Samuel.", fn=s4),
    dict(k="s5", voice=["もういちど、呼ばれたとき、サムエルは、答えました。", "お話しください。しもべは、聞いております。"], cap=["もう一度呼ばれたとき、\nサムエルは答えました。", "「お話しください。\nしもべは聞いております。」"], en="“Speak, for your servant is listening.”", fn=s5),
    dict(k="s6", voice=["神さまは、子どもでも、だれでも、", "名前を呼んで、話しかけてくれる。"], cap=["神さまは、子どもでも、\nだれでも、", "名前を呼んで\n話しかけてくれる。"], en="God calls each of us by name — even you.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
