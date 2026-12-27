from modern import *

NO = 8
TITLE = "忙しすぎる毎日と、マルタとマリヤ"
SLUG = "now08_busy"
HOOK = "毎日、\n忙しすぎない？"
END = ("いちばん大事なものを、\n手ばなさないで。", "ルカによる福音書 10章38〜42節")
MAR = hexc("D98A6A")
MRY = hexc("8FA8D9")


def house(c, t, win=True):
    room(c, hexc("F3E3C8"), hexc("D9C2A0"))
    if win: rrect(c, 120, 360, 260, 300, 10); stroke_fill(c, hexc("D7ECF3"), 5)


def s1(c, t, d, m):
    office(c, t)
    worker(c, W / 2, 1310, 1.1, SHIRT, t=t, arm=1.4)
    phone(c, 760, 1060, 0.7, 0.2)
    k = min(6, int(t * 3) + 1)
    for i in range(k):
        badge(c, 180 + (i % 3) * 360, 520 + (i // 3) * 150, ["会議", "締切", "通知 99+", "家事", "返信", "残業"][i], hexc("E85D5D"), 40)


def s2(c, t, d, m):
    room(c, hexc("343B55"), hexc("2A2F45"))
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, sad=True)
    bubble(c, W / 2, 720, 720, "なんのために、\nこんなに走ってるんだろう", 44, alpha=ease(t / 0.3))


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t); return
    house(c, t)
    presence(c, 760, 960, t, 120, 0.6)
    person(c, 560, 1300, 1.0, MRY, t=t, hair=hexc("6A4A30"))
    person(c, 260, 1300, 1.05, MAR, t=t, hair=HAIR, arm=1.4)


def s4(c, t, d, m):
    house(c, t)
    desk(c, 300, 1080, 360)
    for i in range(4): rrect(c, 180 + i * 70, 1030, 50, 50, 8); stroke_fill(c, (1, 1, 1), 4)
    person(c, 300, 1310, 1.1, MAR, t=t, hair=HAIR, sad=t > m[0], arm=1.2)
    presence(c, 800, 960, t, 110, 0.55)
    person(c, 640, 1310, 0.95, MRY, t=t, hair=hexc("6A4A30"))
    if t > m[0]:
        bubble(c, 400, 720, 640, "わたしばっかり\n忙しいんですけど！", 44, alpha=ease((t - m[0]) / 0.3))


def s5(c, t, d, m):
    house(c, t, win=False)
    presence(c, W / 2, 900, t, 150, 0.75)
    person(c, 330, 1310, 1.05, MAR, t=t, hair=HAIR)
    person(c, 750, 1310, 1.0, MRY, t=t, hair=hexc("6A4A30"))
    if t > m[0]:
        text_c(c, "必要なことは、ひとつだけ", W / 2, 620, 56, GREEN, 'black', alpha=ease((t - m[0]) / 0.3))


def s6(c, t, d, m):
    room(c, hexc("FBEFD2"), hexc("E6D3B0")); beams(c, t, 0.3)
    person(c, W / 2, 1290, 1.2, SHIRT, t=t, hair=HAIR, arm=2.2)
    phone(c, 860, 1160, 0.55, 0.4, screen=hexc("2A3040"), lines=0)
    heart(c, W / 2, 860, 0.6, PINK, 0.8)


SCENES = [
    dict(k="s1", voice=["会議、しめきり、通知、家のこと。", "毎日、やることに、追いかけられている。"], cap=["会議、締切、通知、\n家のこと。", "毎日、やることに\n追いかけられている。"], en="Meetings, deadlines, notifications, chores — always chased by tasks.", fn=s1),
    dict(k="s2", voice=["なんのために、こんなに、走ってるんだろう。"], cap=["なんのために、\nこんなに走ってるんだろう。"], en="What am I even running for?", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人が、います。", "イエスさまが、マルタとマリヤという、姉妹の家に、来たときのことです。"], cap=["聖書にも、\n同じような人がいます。", "イエスさまが、マルタとマリヤ\nという姉妹の家に\n来たときのことです。"], en="Jesus came to the home of two sisters, Martha and Mary.", fn=s3),
    dict(k="s4", voice=["マルタは、おもてなしの準備で、大忙し。妹のマリヤは、イエスさまの足もとで、話を聞いていました。", "マルタは言いました。わたしばかり、働いているのに、何とも思われないのですか。"], cap=["マルタは準備で大忙し。\nマリヤはイエスさまの\n足もとで話を聞いていました。", "マルタは言いました。\n「わたしばかり働いているのに\n何とも思われないのですか」"], en="Martha was busy serving; Mary sat listening. 'Don't you care that I'm doing it all alone?'", fn=s4),
    dict(k="s5", voice=["イエスさまは、やさしく答えました。マルタ、マルタ、あなたは、いろいろなことに、心を配って、思いわずらっています。", "でも、必要なことは、ひとつだけです。"], cap=["イエスさまはやさしく答えました。\n「マルタ、マルタ、\nあなたは思いわずらっている。", "でも、必要なことは\nひとつだけです」"], en="'Martha, Martha, you are worried about many things. But one thing is needed.'", fn=s5),
    dict(k="s6", voice=["忙しい日こそ、少しだけ止まって、", "神さまのことばに、耳をかたむけてみよう。"], cap=["忙しい日こそ、\n少しだけ止まって、", "神さまのことばに\n耳をかたむけてみよう。"], en="On the busiest days, pause a moment and listen to God.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
