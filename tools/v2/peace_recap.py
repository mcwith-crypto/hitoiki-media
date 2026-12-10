import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render2 as R, peace as P
W, H = R.W, R.H; T = P.T
D = json.load(open("peace.json"))
SHORT = {1:"平安をのこす。こわがらなくていい",2:"つかれたまま、来ていい",3:"明日のことは、明日でいい",4:"あなたは、鳥よりずっと大切",5:"しばらく、休みなさい",6:"弱さの中で、力が働く",7:"心配ごとは、神さまに話そう",8:"心配は、全部まかせていい",9:"手をとめて、静かにしよう",10:"いつも、いっしょにいる"}
def cover():
    im, dr = P.dark_bg(77); P.moon(dr, W - 210, 230, 110, T["dark"])
    R.pill(dr, 90, 110, "平安のことば　まとめ", R.F(R.BOLD, 36), None, R.CREAM, outline=R.CREAM)
    dr.text((84, 300), "10", font=R.F(R.BLACK, 300), fill=T["pop"])
    y = R.text_lines(dr, ["眠れない夜に読む", "聖書のことば"], R.F(R.BLACK, 92), 90, 680, R.CREAM, 122)
    R.text_lines(dr, ["保存して、つらい夜のおまもりに。"], R.F(R.MED, 44), 90, y + 30, T["soft"], 60)
    R.pill(dr, 90, H - 270, "スワイプして読む  →", R.F(R.BLACK, 42), T["pop"], T["dark"], padx=44, pady=20)
    R.footer(dr, T, dark=True, nxt=False); return im
def lst(part):
    im, dr = R.new(R.PAPER); P.prog(dr, part * 3 - 1)
    dr.text((90, 104), "平安のことば　まとめ", font=R.F(R.BOLD, 32), fill=T["acc"])
    R.text_lines(dr, [f"⟪{'1〜5' if part==1 else '6〜10'}⟫"], R.F(R.BLACK, 80), 90, 160, T["dark"], 100, mark=T["mark"])
    y = 300
    for x in D[(part - 1) * 5: part * 5]:
        dr.rounded_rectangle((90, y, W - 90, y + 176), radius=30, fill=(255, 255, 255), outline=T["light"], width=4)
        dr.ellipse((116, y + 45, 196, y + 125), fill=T["dark"]); n = str(x["n"])
        f = R.F(R.BLACK, 44); dr.text((156 - dr.textlength(n, font=f) / 2, y + 56), n, font=f, fill=T["pop"])
        q = x["q"].replace("\n", ""); dr.text((226, y + 26), q, font=R.fit(dr, [q], R.BOLD, 34, 730), fill=T["acc"])
        p = SHORT[x["n"]]
        dr.text((226, y + 72), p, font=R.fit(dr, [p], R.BOLD, 44, 730), fill=R.INK)
        s = x["src"]; dr.text((226, y + 134), s, font=R.F(R.MED, 26), fill=R.SUB)
        y += 188
    R.footer(dr, T); return im
def cta():
    im, dr = P.dark_bg(88); P.moon(dr, W - 170, 190, 70, T["dark"])
    y = R.text_lines(dr, ["今夜のあなたに", "いちばん近いのは？"], R.F(R.BLACK, 72), 90, 160, R.CREAM, 104)
    y = R.cta_rows(dr, T, ["保存して、眠れない夜に見返す", "必要な人に、そっと送る", "フォローで、毎日ひといき"], y + 50)
    by = y + 20; dr.rounded_rectangle((90, by, W - 90, by + 150), radius=30, outline=T["pop"], width=4)
    dr.text((126, by + 22), "コメントで教えてね", font=R.F(R.BOLD, 32), fill=T["pop"])
    t = "心に残った番号を、ひとつだけ"; dr.text((126, by + 70), t, font=R.fit(dr, [t], R.BLACK, 46, 820), fill=R.CREAM)
    dr.text((W - 90 - dr.textlength("@ch_rist_is_all", font=R.F(R.MED, 34)), H - 118), "@ch_rist_is_all", font=R.F(R.MED, 34), fill=T["soft"])
    R.footer(dr, T, dark=True, nxt=False); return im
for j, p in enumerate([cover(), lst(1), lst(2), cta()], 1): p.save(f"{R.OUT}/pr_{j}.jpg", quality=93)
print("ok")
