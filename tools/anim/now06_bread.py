from modern import *

NO = 6
TITLE = "「なにもない」と、5つのパン"
SLUG = "now06_bread"
HOOK = "「自分なんて、\nなにもできない」と思う人へ。"
END = ("小さくても、\n神さまは使ってくれる。", "ヨハネによる福音書 6章1〜13節")
BOY = hexc("D9B36B")
AND = hexc("6B8FA8")


def s1(c, t, d, m):
    office(c, t)
    for i, (x, lab) in enumerate([(200, "資格"), (880, "表彰")]):
        worker(c, x, 1290, 0.9, [SHIRT2, SHIRT3][i], t=t, tiecol=None, arm=1.6)
        badge(c, x, 930, lab, hexc("E3A04B"), 40)
    worker(c, W / 2, 1310, 1.1, SHIRT, t=t, sad=t > m[0])
    if t > m[0]:
        text_c(c, "わたしには…", W / 2, 900, 50, hexc("5C554C"), alpha=ease((t - m[0]) / 0.3))


def s2(c, t, d, m):
    room(c, hexc("CFD6DF"), hexc("B7BFC9"))
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, sad=True)
    bubble(c, W / 2, 720, 660, "わたしなんかが、\n役に立つのかな。", 46, alpha=ease(t / 0.3))


def hill(c, t):
    sky(c, hexc("D7ECF3"), hexc("F6F1E7")); hills(c, 1000)
    c.set_source_rgb(*hexc("BFD9A8")); c.rectangle(0, 1150, W, 800); c.fill()


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t, big="同じような場面がある"); return
    hill(c, t)
    crowd(c, 1060, t, 9, 0.55, seed=4)
    crowd(c, 1240, t, 7, 0.75, seed=9, sad=True)


def s4(c, t, d, m):
    hill(c, t)
    crowd(c, 1060, t, 9, 0.55, seed=4)
    person(c, 380, 1300, 0.95, BOY, t=t, hair=hexc("8A5A30"), arm=1.6)
    basket(c, 470, 1140, 0.75, 5, 2, t)
    person(c, 760, 1300, 1.1, AND, beard=True, t=t)
    if t > m[0]:
        bubble(c, 720, 760, 620, "これだけでは、\n何の役にも…", 46, alpha=ease((t - m[0]) / 0.3))
    else:
        text_c(c, "パン5つ・魚2ひき", 420, 860, 50, GREEN, 'black')


def s5(c, t, d, m):
    hill(c, t)
    presence(c, W / 2, 900, t, 120, 0.7)
    crowd(c, 1080, t, 8, 0.6, seed=4)
    k = 1 if t < m[0] else min(12, 1 + int((t - m[0]) * 3))
    for i in range(k):
        x = 120 + (i % 6) * 168; y = 1180 + (i // 6) * 100
        basket(c, x, y, 0.45, 4, 1, t)
    if t > m[0] + 1.5:
        text_c(c, "12のかごに、いっぱい！", W / 2, 640, 60, GREEN, 'black', alpha=ease((t - m[0] - 1.5) / 0.3))


def s6(c, t, d, m):
    room(c, hexc("FBEFD2"), hexc("E6D3B0")); beams(c, t, 0.3)
    person(c, 400, 1290, 1.15, SHIRT, t=t, hair=HAIR, arm=1.6)
    person(c, 720, 1290, 1.0, SHIRT2, t=t, hair=hexc("6A4A30"))
    rrect(c, 520, 1060, 90, 70, 10); stroke_fill(c, hexc("F3D36B"), 4)
    heart(c, 560, 880, 0.6, PINK, 0.8)
    text_c(c, "ありがとう", 720, 940, 44, hexc("5C554C"))


SCENES = [
    dict(k="s1", voice=["まわりは、すごい人ばかり。", "資格も、とくいなことも、わたしには、なにもない。"], cap=["まわりは、\nすごい人ばかり。", "資格も、得意なことも、\nわたしには何もない。"], en="Everyone around me is so capable. I have nothing to offer.", fn=s1),
    dict(k="s2", voice=["わたしなんかが、", "だれかの、役に立つことって、あるのかな。"], cap=["わたしなんかが、", "だれかの役に立つことって、\nあるのかな。"], en="Could someone like me ever be useful?", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような場面が、あります。", "イエスさまの話を聞きに、ごせんにん以上の人が、集まっていました。でも、食べるものが、ありません。"], cap=["聖書にも、\n同じような場面があります。", "イエスさまの話を聞きに\n5000人以上が集まりました。\nでも、食べものがありません。"], en="Over five thousand people gathered to hear Jesus, with nothing to eat.", fn=s3),
    dict(k="s4", voice=["そこにいた少年が、持っていたのは、パンいつつと、魚にひきだけ。", "弟子は言いました。こんなに大勢では、何の役にも、立たないでしょう。"], cap=["少年が持っていたのは、\nパン5つと魚2ひきだけ。", "弟子は言いました。\n「こんなに大勢では\n何の役にも立たないでしょう」"], en="A boy had only five loaves and two fish. 'What are they among so many?'", fn=s4),
    dict(k="s5", voice=["でも、イエスさまは、それを受け取って、感謝の祈りをささげ、", "みんなに分けると、全員がおなかいっぱい食べて、のこりが、じゅうにのかごに、いっぱいになりました。"], cap=["でもイエスさまは受け取って、\n感謝の祈りをささげ、", "みんなに分けると全員が満腹に。\nのこりは、12のかごに\nいっぱいになりました。"], en="Jesus gave thanks and shared it. All ate, and twelve baskets were left.", fn=s5),
    dict(k="s6", voice=["小さくても、神さまに、さし出せば、", "たくさんの人を、助けるものになる。"], cap=["小さくても、\n神さまにさし出せば、", "たくさんの人を\n助けるものになる。"], en="Small as it is, offered to God, it can help many.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
