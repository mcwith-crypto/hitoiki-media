from modern import *

NO = 7
TITLE = "結果が出ない日々と、アブラハムの星"
SLUG = "now07_waiting"
HOOK = "がんばっても、\n結果が出ないとき。"
END = ("待つ時間も、\n神さまはむだにしない。", "創世記 15章1〜6節・21章1〜2節")
ABR = hexc("B98A6A")
SAR = hexc("C9A0B8")


def desert_night(c, t):
    bg = hexc("232A48"); c.set_source_rgb(*bg); c.paint(); stars(c, t, 60); moon(c, 860, 330, 54, bg)
    c.set_source_rgb(*hexc("3A3550")); c.rectangle(0, 1180, W, 800); c.fill()
    c.new_path(); c.move_to(80, 1180); c.line_to(260, 960); c.line_to(440, 1180); c.close_path(); stroke_fill(c, hexc("D9C6A6"), 5)


def s1(c, t, d, m):
    office(c, t, late=True)
    desk(c, W / 2, 1080)
    laptop(c, W / 2, 1080, 1.0)
    worker(c, W / 2, 1330, 1.05, SHIRT, t=t, sad=t > m[0])
    if t > m[0]:
        for i, txt in enumerate(["不採用", "不合格", "見送り"]):
            badge(c, 220 + i * 320, 760 + (i % 2) * 70, txt, hexc("9AA3A8"), 42)


def s2(c, t, d, m):
    room(c, hexc("CFD6DF"), hexc("B7BFC9"))
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, sad=True)
    bubble(c, W / 2, 720, 700, "いつまで待てば\nいいんだろう…", 48, alpha=ease(t / 0.3))


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t); return
    sky(c, hexc("F7E3C4"), hexc("F6F1E7")); hills(c, 1100)
    c.set_source_rgb(*hexc("E6D3B0")); c.rectangle(0, 1150, W, 800); c.fill()
    person(c, 440, 1290, 1.15, ABR, beard=True, t=t, sad=True)
    person(c, 660, 1290, 1.0, SAR, t=t, hair=hexc("B8B0A8"), sad=True)
    text_c(c, "約束から、何年も…", W / 2, 700, 54, hexc("5C554C"))


def s4(c, t, d, m):
    desert_night(c, t)
    presence(c, 820, 700, t, 110, 0.55)
    person(c, 420, 1290, 1.2, ABR, beard=True, t=t, arm=2.2)
    if t > m[0]:
        for i in range(14): sparkle(c, 120 + (i * 137) % 860, 260 + (i * 89) % 520, 22, t, i)
        text_c(c, "星を数えてごらん", W / 2, 900, 60, hexc("F3D36B"), 'black', alpha=ease((t - m[0]) / 0.3))


def s5(c, t, d, m):
    sky(c, hexc("FBEFD2"), hexc("F6F1E7")); beams(c, t, 0.35); hills(c, 1150)
    person(c, 380, 1290, 1.15, ABR, beard=True, t=t, arm=1.6)
    person(c, 640, 1290, 1.05, SAR, t=t, hair=hexc("B8B0A8"), arm=1.2)
    if t > m[0]:
        circle(c, 640, 1110, 44, hexc("F5D3B3"), 5); heart(c, 520, 880, 0.7, PINK, 0.85)
        text_c(c, "約束は、かなった", W / 2, 700, 60, GREEN, 'black', alpha=ease((t - m[0]) / 0.3))


def s6(c, t, d, m):
    bg = hexc("2A3150"); c.set_source_rgb(*bg); c.paint(); stars(c, t, 40)
    room(c, hexc("343B55"), hexc("2A2F45")) if False else None
    c.set_source_rgb(*hexc("2A2F45")); c.rectangle(0, 1160, W, 800); c.fill()
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, arm=2.2)
    for i in range(8): sparkle(c, 160 + (i * 113) % 760, 300 + (i * 71) % 400, 20, t, i)


SCENES = [
    dict(k="s1", voice=["がんばっても、がんばっても、", "結果が、出ない。"], cap=["がんばっても、\nがんばっても、", "結果が出ない。"], en="No matter how hard I try, nothing comes of it.", fn=s1),
    dict(k="s2", voice=["いつまで、待てば、いいんだろう。"], cap=["いつまで\n待てばいいんだろう。"], en="How long do I have to wait?", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人が、います。", "アブラハムは、神さまから、約束をもらったのに、何年たっても、かなわないままでした。"], cap=["聖書にも、\n同じような人がいます。", "アブラハムは神さまから\n約束をもらったのに、\n何年たってもかなわないまま。"], en="Abraham received God's promise, yet for years nothing happened.", fn=s3),
    dict(k="s4", voice=["ある夜、神さまは、アブラハムを外に連れ出して、言いました。", "天を見上げて、星を、数えてごらん。あなたの子孫は、このようになる。"], cap=["ある夜、神さまは\nアブラハムを外に連れ出して、", "「天を見上げて、\n星を数えてごらん。\nあなたの子孫はこうなる」"], en="'Look toward heaven and count the stars — so shall your descendants be.'", fn=s4),
    dict(k="s5", voice=["アブラハムは、その約束を、信じました。", "そして、神さまの時に、約束は、ちゃんと、かないました。"], cap=["アブラハムは、\nその約束を信じました。", "そして神さまの時に、\n約束はちゃんと\nかないました。"], en="He believed — and in God's time, the promise came true.", fn=s5),
    dict(k="s6", voice=["結果が出ない時間も、", "神さまは、ちゃんと、見ていてくれる。"], cap=["結果が出ない時間も、", "神さまは\nちゃんと見ていてくれる。"], en="Even in the waiting, God sees you.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
