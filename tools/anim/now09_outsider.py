from modern import *

NO = 9
TITLE = "職場で浮いている気がする日と、ザアカイ"
SLUG = "now09_outsider"
HOOK = "職場で、\nひとりだけ浮いてる気がする…"
END = ("あなたの名前を、\n呼んでくれる方がいる。", "ルカによる福音書 19章1〜10節")
ZAC = hexc("A88A5A")


def street(c, t):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1050)
    c.set_source_rgb(*hexc("E3D3B5")); c.rectangle(0, 1150, W, 800); c.fill()


def s1(c, t, d, m):
    office(c, t)
    for i, x in enumerate([200, 380, 560]):
        worker(c, x, 1290, 0.85, [SHIRT2, SHIRT3, hexc("D9B98A")][i], t=t, tiecol=None, arm=1.0)
    if t > 0.2: text_c(c, "ワイワイ", 380, 900, 48, hexc("5C554C"))
    worker(c, 880, 1310, 1.0, SHIRT, t=t, sad=t > m[0])


def s2(c, t, d, m):
    room(c, hexc("CFD6DF"), hexc("B7BFC9"))
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, sad=True)
    bubble(c, W / 2, 720, 700, "わたしの居場所って、\nどこにあるんだろう", 44, alpha=ease(t / 0.3))


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t); return
    street(c, t)
    crowd(c, 1300, t, 7, 0.8, seed=2)
    person(c, 860, 1300, 0.7, ZAC, beard=True, t=t, sad=True)
    badge(c, 820, 900, "きらわれ者", hexc("9AA3A8"), 38)


def s4(c, t, d, m):
    street(c, t)
    tree(c, 760, 1180, 1.25)
    crowd(c, 1320, t, 6, 0.75, seed=5)
    zy = 820 if t > m[0] * 0.5 else lerp(1250, 820, ease(t / max(0.1, m[0] * 0.5)))
    person(c, 900, zy, 0.65, ZAC, beard=True, t=t, arm=1.8)


def s5(c, t, d, m):
    street(c, t)
    tree(c, 760, 1180, 1.25)
    person(c, 900, 820, 0.65, ZAC, beard=True, t=t, arm=1.8 if t < m[0] else 2.4)
    presence(c, 380, 1050, t, 130, 0.75)
    a = ease(t / 0.3)
    bubble(c, 420, 640, 620, "ザアカイ、\n急いで降りてきなさい", 44, alpha=a)
    if t > m[0]:
        text_c(c, "今日、あなたの家に泊まる", W / 2, 1460, 50, GREEN, 'black', alpha=ease((t - m[0]) / 0.3))


def s6(c, t, d, m):
    room(c, hexc("FBEFD2"), hexc("E6D3B0")); beams(c, t, 0.3)
    person(c, 420, 1290, 1.15, SHIRT, t=t, hair=HAIR, arm=1.6)
    person(c, 700, 1290, 1.0, SHIRT2, t=t, hair=hexc("6A4A30"), arm=1.2)
    bubble(c, 700, 760, 420, "おはよう！", 46)
    heart(c, 560, 940, 0.55, PINK, 0.8)


SCENES = [
    dict(k="s1", voice=["みんなは、楽しそうに、話している。", "でも、わたしだけ、輪に入れない。"], cap=["みんなは\n楽しそうに話している。", "でも、わたしだけ\n輪に入れない。"], en="Everyone's chatting. I'm the only one left out.", fn=s1),
    dict(k="s2", voice=["わたしの居場所って、どこにあるんだろう。"], cap=["わたしの居場所って、\nどこにあるんだろう。"], en="Where do I belong?", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人が、います。", "ザアカイは、町じゅうの人から、きらわれていた、ちょうぜいにんでした。"], cap=["聖書にも、\n同じような人がいます。", "ザアカイは、町じゅうの人から\nきらわれていた\n取税人でした。"], en="Zacchaeus was a tax collector the whole town disliked.", fn=s3),
    dict(k="s4", voice=["イエスさまが町に来たとき、ザアカイは、ひと目見たくて、", "背がひくかったので、木に、のぼりました。"], cap=["イエスさまが町に来たとき、\nザアカイはひと目見たくて、", "背がひくかったので、\n木にのぼりました。"], en="Wanting to see Jesus, the short man climbed a tree.", fn=s4),
    dict(k="s5", voice=["すると、イエスさまは、木の下で立ち止まり、名前を呼びました。ザアカイ、急いで、降りてきなさい。", "今日は、あなたの家に、泊まることにしているから。"], cap=["イエスさまは木の下で\n立ち止まり、名前を呼びました。\n「ザアカイ、急いで降りてきなさい。", "今日は、あなたの家に\n泊まることにしているから」"], en="Jesus stopped and called him by name: 'Zacchaeus, come down. Today I must stay at your house.'", fn=s5),
    dict(k="s6", voice=["だれにも、気づかれていないと思う日も、", "神さまは、あなたの名前を、知っている。"], cap=["だれにも気づかれていない\nと思う日も、", "神さまは\nあなたの名前を知っている。"], en="Even when you feel unseen, God knows your name.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
