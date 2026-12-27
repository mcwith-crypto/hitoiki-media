from modern import *

NO = 4
TITLE = "不安の嵐と、舟の上のイエスさま"
SLUG = "now04_storm"
HOOK = "不安で、\n心がざわざわする夜に。"
END = ("嵐の中でも、\nいっしょにいる。", "マルコによる福音書 4章35〜41節")
DIS = [hexc("6B8FA8"), hexc("A36A4A"), hexc("7A8A5A")]


def s1(c, t, d, m):
    room(c, hexc("343B55"), hexc("2A2F45"))
    person(c, W / 2, 1290, 1.15, SHIRT, t=t, hair=HAIR, sad=True)
    phone(c, W / 2 + 130, 1110, 0.7, 0.2, screen=hexc("E9EEF2"), lines=4)
    if t > m[0] - 0.3:
        a = ease((t - m[0] + 0.3) / 0.4)
        for i, (txt, x, y) in enumerate([("お金", 230, 640), ("仕事", 820, 600), ("これから", 540, 470)]):
            bubble(c, x, y, 260 if len(txt) < 3 else 330, txt, 44, alpha=a)


def s2(c, t, d, m):
    room(c, hexc("2A2F45"), hexc("22273A"))
    bed(c, 540, 1240, 1.0, sleeper=SHIRT)
    if t > m[0] - 0.2:
        a = ease((t - m[0] + 0.2) / 0.3)
        c.save(); c.push_group()
        for i in range(5):
            c.set_source_rgba(0.8, 0.85, 1, 0.6); c.set_line_width(8); c.new_path()
            c.arc(540, 820, 80 + i * 50, t * 2 + i, t * 2 + i + 4.2); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def storm(c, t, calm=0.0):
    sky(c, mix(hexc("3A4258"), hexc("CFE6F2"), calm), mix(hexc("5A6478"), hexc("F6F1E7"), calm))
    if calm < 0.5: rain(c, t, int(90 * (1 - calm)), 0.6 * (1 - calm))
    amp = 60 * (1 - calm) + 8
    rot = math.sin(t * 2.5) * 0.18 * (1 - calm)
    boat(c, W / 2, 1050 + math.sin(t * 2.5) * 30 * (1 - calm), 1.1, rot)
    return rot, amp


def s3(c, t, d, m):
    if t < m[0] + 0.1:
        bridge_card(c, t, big="同じような人たちがいる"); return
    rot, amp = storm(c, t)
    for i, col in enumerate(DIS):
        person(c, W / 2 - 180 + i * 150, 1040 + math.sin(t * 2.5) * 30, 0.75, col, beard=i == 1, t=t, hair=HAIR, sad=True)
    waves(c, 1080, t, hexc("4E6E8A"), amp, 1.6, hexc("33506A"))


def s4(c, t, d, m):
    rot, amp = storm(c, t)
    presence(c, W / 2 + 230, 960 + math.sin(t * 2.5) * 30, t, 90, 0.7)
    for i, col in enumerate(DIS):
        person(c, W / 2 - 240 + i * 130, 1040 + math.sin(t * 2.5) * 30, 0.75, col, beard=i == 1, t=t, hair=HAIR, sad=True, arm=2.0 if t > m[0] else 0.3)
    waves(c, 1080, t, hexc("4E6E8A"), amp, 1.6, hexc("33506A"))
    if t > m[0]:
        bubble(c, W / 2, 640, 720, "先生、おぼれても\nかまわないのですか！", 46, alpha=ease((t - m[0]) / 0.3))


def s5(c, t, d, m):
    calm = ease(t / 1.4) if t > 0.2 else 0
    calm = 0.0 if t < m[0] * 0.5 else ease((t - m[0] * 0.5) / 1.2)
    rot, amp = storm(c, t, calm)
    presence(c, W / 2 + 230, 960, t, 90 + 60 * calm, 0.7 + 0.2 * calm)
    for i, col in enumerate(DIS):
        person(c, W / 2 - 240 + i * 130, 1040, 0.75, col, beard=i == 1, t=t, hair=HAIR, sad=calm < 0.5)
    waves(c, 1080, t, mix(hexc("4E6E8A"), hexc("8FC1D9"), calm), amp, 1.6 - calm, mix(hexc("33506A"), hexc("6FA3BE"), calm))
    if t < m[0]:
        text_c(c, "静まれ。", W / 2, 640, 96, (1, 1, 1), 'black', alpha=ease(t / 0.3))


def s6(c, t, d, m):
    room(c, hexc("3A4262"), hexc("2E3346"))
    glow(c, 540, 1100, 420, (1, 0.93, 0.62), 0.35)
    bed(c, 540, 1240, 1.0, sleeper=SHIRT)
    rrect(c, 700, 330, 260, 320, 10); stroke_fill(c, hexc("1E2233"), 5)
    moon(c, 830, 470, 50, hexc("1E2233"))
    for i in range(3): text_c(c, "z", 380 + i * 40, 1040 - i * 50, 40 + i * 10, hexc("CFD6E8"), 'black')


SCENES = [
    dict(k="s1", voice=["ニュースを見ても、不安なことばかり。", "おかねのこと、仕事のこと、これからのこと。"], cap=["ニュースを見ても、\n不安なことばかり。", "お金のこと、仕事のこと、\nこれからのこと。"], en="The news only makes me anxious: money, work, the future.", fn=s1),
    dict(k="s2", voice=["考えはじめると、止まらない。", "心の中が、嵐みたい。"], cap=["考えはじめると、\n止まらない。", "心の中が、\n嵐みたい。"], en="Once I start thinking, I can't stop. It's a storm inside.", fn=s2),
    dict(k="s3", voice=["聖書にも、同じような人たちがいます。", "弟子たちの舟が、湖で、大嵐にあいました。舟は、しずみそうです。"], cap=["聖書にも、\n同じような人たちがいます。", "弟子たちの舟が、湖で大嵐に。\n舟は、しずみそうです。"], en="The disciples' boat was caught in a great storm.", fn=s3),
    dict(k="s4", voice=["でも、イエスさまは、舟の後ろで、ねむっていました。", "弟子たちは、さけびました。先生、わたしたちが、おぼれても、かまわないのですか。"], cap=["でもイエスさまは、\n舟の後ろでねむっていました。", "弟子たちはさけびました。\n「先生、おぼれても\nかまわないのですか！」"], en="Jesus was asleep. 'Teacher, don't you care if we drown?'", fn=s4),
    dict(k="s5", voice=["イエスさまが、風をしかり、海に、静まれ、と言うと、", "嵐は、すっかり、おさまりました。"], cap=["イエスさまが風をしかり、\n海に「静まれ」と言うと、", "嵐は、\nすっかりおさまりました。"], en="He rebuked the wind — 'Be still' — and there was a great calm.", fn=s5),
    dict(k="s6", voice=["嵐の中でも、イエスさまは、同じ舟に、いてくれる。", "不安は、そのまま、神さまに話していい。"], cap=["嵐の中でも、イエスさまは\n同じ舟にいてくれる。", "不安は、そのまま\n神さまに話していい。"], en="Even in the storm, Jesus is in the boat with you.", fn=s6),
]

if __name__ == "__main__":
    run(SLUG, TITLE, SCENES, END, HOOK, NO)
