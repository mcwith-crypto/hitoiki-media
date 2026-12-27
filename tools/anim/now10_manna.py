from modern import *

NO = 10
TITLE = "お金と将来の不安と、天からのパン"
SLUG = "now10_manna"
HOOK = "将来のお金のこと、\n不安じゃない？"
END = ("明日の心配より、\n今日の分を、神さまと。", "出エジプト記 16章")
ISR = [hexc("C9A0B8"), hexc("8FB3D9"), hexc("A7C99A"), hexc("D9B98A")]


def wild(c, t):
    sky(c, hexc("F7E3C4"), hexc("F6F1E7"))
    c.set_source_rgb(*hexc("E6D3B0")); c.rectangle(0, 1100, W, 900); c.fill()
    for x, h in [(140, 160), (900, 200)]:
        c.new_path(); c.move_to(x - 140, 1100); c.line_to(x, 1100 - h); c.line_to(x + 140, 1100); c.close_path(); stroke_fill(c, hexc("D9B98A"), 5)


def s1(c, t, d, m):
    room(c, hexc("343B55"), hexc("2A2F45"))
    desk(c, W / 2, 1080)
    person(c, W / 2, 1310, 1.05, SHIRT, t=t, hair=HAIR, sad=t > m[0])
    glow(c, W / 2, 980, 220, (0.75, 0.88, 1), 0.3)
    phone(c, W / 2, 980, 0.8)
    for i, txt in enumerate(["物価 ↑", "家賃", "老後…"]):
        if t > i * 0.4: badge(c, 220 + i * 320, 700 + (i % 2) * 80, txt, hexc("E85D5D"), 42)


def s2(c, t, d, m):
    room(c, hexc("343B55"), hexc("2A2F45"))
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, sad=True)
    bubble(c, W / 2, 720, 700, "この先、ちゃんと\n生きていけるのかな", 44, alpha=ease(t / 0.3))


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t, big="同じような不安がある"); return
    wild(c, t)
    crowd(c, 1280, t, 8, 0.75, seed=7, sad=True)
    text_c(c, "あれ野で、食べものがない", W / 2, 700, 54, hexc("5C554C"), 'black')


def s4(c, t, d, m):
    wild(c, t)
    presence(c, W / 2, 380, t, 140, 0.55)
    import random
    rnd = random.Random(3)
    for i in range(40):
        x = rnd.uniform(60, W - 60); y0 = rnd.uniform(-400, 1100)
        y = min(1120 + rnd.uniform(0, 120), y0 + t * 260)
        circle(c, x, y, 10, (1, 0.98, 0.9), 3)
    crowd(c, 1320, t, 6, 0.75, seed=7)
    if t > m[0]:
        text_c(c, "毎朝、天からパンが", W / 2, 760, 58, GREEN, 'black', alpha=ease((t - m[0]) / 0.3))


def s5(c, t, d, m):
    wild(c, t)
    for i in range(4):
        x = 200 + i * 230
        person(c, x, 1300, 0.85, ISR[i], t=t, hair=HAIR if i % 2 else hexc("6A4A30"), arm=1.6)
        rrect(c, x - 50, 1120, 100, 50, 12); stroke_fill(c, hexc("D9A35F"), 4)
    if t < m[0]:
        badge(c, W / 2, 760, "その日の分だけ", GREEN, 52)
    else:
        text_c(c, "明日の分は、明日また", W / 2, 760, 56, GREEN, 'black', alpha=ease((t - m[0]) / 0.3))


def s6(c, t, d, m):
    room(c, hexc("FBEFD2"), hexc("E6D3B0")); beams(c, t, 0.3)
    desk(c, W / 2, 1080, 420)
    ellipse(c, W / 2, 1050, 70, 26, hexc("E8C07A"), 4)
    person(c, W / 2, 1310, 1.1, SHIRT, t=t, hair=HAIR, arm=2.2)
    heart(c, W / 2, 820, 0.55, PINK, 0.8)


SCENES = [
    dict(k="s1", voice=["物価は上がるし、家賃も、老後のことも。", "スマホを見るたび、不安になる。"], cap=["物価は上がるし、\n家賃も、老後のことも。", "スマホを見るたび、\n不安になる。"], en="Rising prices, rent, the future — every headline makes it worse.", fn=s1),
    dict(k="s2", voice=["この先、ちゃんと、生きていけるのかな。"], cap=["この先、ちゃんと\n生きていけるのかな。"], en="Will I really be okay?", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような不安が、あります。", "エジプトを出たイスラエルの人たちは、あれ野で、食べるものが、なくなってしまいました。"], cap=["聖書にも、\n同じような不安があります。", "エジプトを出た人たちは、\nあれ野で食べるものが\nなくなってしまいました。"], en="In the wilderness, the people of Israel ran out of food.", fn=s3),
    dict(k="s4", voice=["すると神さまは、毎朝、天から、パンを、ふらせてくださいました。", "人々は、それを、マナと呼びました。"], cap=["すると神さまは毎朝、\n天からパンを\nふらせてくださいました。", "人々はそれを\n「マナ」と呼びました。"], en="Every morning God sent bread from heaven. They called it manna.", fn=s4),
    dict(k="s5", voice=["神さまの約束は、その日の分だけ、集めなさい、ということでした。", "明日の分は、明日、また、神さまが、用意してくださるからです。"], cap=["神さまの約束は、\n「その日の分だけ集めなさい」。", "明日の分は、明日また\n神さまが用意して\nくださるからです。"], en="'Gather just enough for today' — tomorrow, God would provide again.", fn=s5),
    dict(k="s6", voice=["明日の心配を、ぜんぶ、ひとりで、かかえなくていい。", "今日の分を、神さまといっしょに。"], cap=["明日の心配を、ぜんぶ\nひとりでかかえなくていい。", "今日の分を、\n神さまといっしょに。"], en="You don't have to carry all of tomorrow alone. Today, with God.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
