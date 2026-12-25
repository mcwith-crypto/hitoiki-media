"""平安のことば シリーズ（8枚）: python3 peace.py [番号...]"""
import json, sys, os, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render2 as R
W, H = R.W, R.H
T = dict(dark=(24, 48, 64), acc=(52, 98, 116), light=(222, 234, 236), mark=(244, 224, 166), pop=(236, 204, 128), soft=(172, 200, 208))
BASE = os.path.dirname(os.path.abspath(__file__))

def night(dr, seed):
    rnd = random.Random(seed)
    for _ in range(26):
        x, y, r = rnd.randint(60, W - 60), rnd.randint(60, H - 260), rnd.choice([2, 2, 3, 4])
        dr.ellipse((x - r, y - r, x + r, y + r), fill=(200, 214, 220))
def moon(dr, cx, cy, r, bg):
    dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=T["pop"])
    dr.ellipse((cx - r + r * 0.45, cy - r - r * 0.15, cx + r + r * 0.45, cy + r - r * 0.15), fill=bg)
def dark_bg(seed):
    im, dr = R.new(T["dark"]); night(dr, seed); return im, dr
def prog(dr, i, dark=False):
    x0, x1, y, n = 90, W - 90, 64, 6
    gap = 12; w = (x1 - x0 - gap * (n - 1)) / n
    for k in range(n):
        on = k <= i
        c = (T["pop"] if on else (60, 86, 100)) if dark else (T["acc"] if on else T["light"])
        dr.rounded_rectangle((x0 + k * (w + gap), y, x0 + k * (w + gap) + w, y + 10), radius=5, fill=c)
def tag(dr, x, n, dark=False):
    dr.text((90, 104), f"平安のことば No.{x['n']:02d}", font=R.F(R.BOLD, 32), fill=T["soft"] if dark else T["acc"])

def cover(x):
    im, dr = dark_bg(x["n"]); moon(dr, W - 210, 230, 110, T["dark"])
    R.pill(dr, 90, 110, f"平安のことば　No.{x['n']:02d}", R.F(R.BOLD, 36), None, R.CREAM, outline=R.CREAM)
    kf = R.fit(dr, [x["key"]], R.BLACK, 280, 860); dr.text((84, 300), x["key"], font=kf, fill=T["pop"])
    ql = x["q"].split("\n"); qf = R.fit(dr, ql, R.BLACK, 92, 900)
    y = R.text_lines(dr, ql, qf, 90, 300 + kf.size * 1.25 + 10, R.CREAM, qf.size * 1.32)
    R.text_lines(dr, [x["sum"]], R.fit(dr, [x["sum"]], R.MED, 42, 900), 90, y + 30, T["soft"], 60)
    R.pill(dr, 90, H - 270, "スワイプして読む  →", R.F(R.BLACK, 42), T["pop"], T["dark"], padx=44, pady=20)
    R.footer(dr, T, dark=True, nxt=False)
    return im

def verse(x):
    im, dr = dark_bg(x["n"] + 100); prog(dr, 0, True); tag(dr, x, 0, True)
    vl = x["v"].split("\n"); vf = R.fit(dr, vl, R.SERIFB, 84, 900); lh = vf.size * 1.65
    bh = len(vl) * lh + 90; y = (H - bh) / 2 - 20
    for s in vl:
        w = dr.textlength(s, font=vf); dr.text(((W - w) / 2, y), s, font=vf, fill=R.CREAM); y += lh
    s = f"（{x['src']}・文語訳）"; f = R.F(R.MED, 34); dr.text(((W - dr.textlength(s, font=f)) / 2, y + 20), s, font=f, fill=T["pop"])
    R.footer(dr, T, dark=True)
    return im

def body(x, i, head, text, note=None):
    im, dr = R.new(R.PAPER); prog(dr, i); tag(dr, x, i)
    nf_ = R.F(R.BLACK, 170); ns = f"{i:02d}"; dr.text((W - 80 - dr.textlength(ns, font=nf_), 130), ns, font=nf_, fill=T["light"])
    hf = R.fit(dr, [head], R.BLACK, 72, 760); dr.text((90, 250), head, font=hf, fill=T["dark"])
    dr.rounded_rectangle((92, 250 + hf.size * 1.4, 212, 262 + hf.size * 1.4), radius=6, fill=T["acc"])
    lines = text.split("\n"); bf = R.fit(dr, lines, R.BOLD, 62, 900); lh = bf.size * 1.72
    top = 250 + hf.size * 1.4 + 70; bottom = H - 190; bh = len(lines) * lh
    R.text_lines(dr, lines, bf, 90, top + max(0, (bottom - top - bh) / 2.3), R.INK, lh, mark=T["mark"])
    R.footer(dr, T)
    return im

def pray(x):
    im, dr = R.new(T["light"]); prog(dr, 5); tag(dr, x, 5)
    R.pill(dr, 90, 170, "ちいさな祈り", R.F(R.BOLD, 36), T["acc"], R.CREAM, padx=30, pady=12)
    pl = x["pray"].split("\n"); pf = R.fit(dr, pl, R.SERIFB, 66, 880); lh = pf.size * 1.75
    bh = len(pl) * lh; y = 300 + max(0, (H - 360 - 300 - bh) / 2)
    for s in pl:
        w = dr.textlength(s, font=pf); dr.text(((W - w) / 2, y), s, font=pf, fill=T["dark"]); y += lh
    s = "声に出さなくても、心の中で大丈夫。"; f = R.F(R.MED, 36)
    dr.text(((W - dr.textlength(s, font=f)) / 2, H - 290), s, font=f, fill=R.SUB)
    R.footer(dr, T)
    return im

def cta(x, nxt):
    im, dr = dark_bg(x["n"] + 200); moon(dr, W - 170, 190, 70, T["dark"])
    y = R.text_lines(dr, ["保存して、", x["cta"]], R.fit(dr, ["保存して、", x["cta"]], R.BLACK, 66, 880), 90, 150, R.CREAM, 96)
    y = R.cta_rows(dr, T, ["保存して、いつでも見返す", "必要な人に、そっと送る", "フォローで、毎日ひといき"], y + 50)
    by = y + 20
    dr.rounded_rectangle((90, by, W - 90, by + 150), radius=30, outline=T["pop"], width=4)
    if x.get("next"):
        lab, t = x["next"]
        dr.text((126, by + 22), lab, font=R.F(R.BOLD, 32), fill=T["pop"])
        dr.text((126, by + 70), t, font=R.fit(dr, [t], R.BLACK, 46, 820), fill=R.CREAM)
    elif nxt:
        dr.text((126, by + 22), f"次回の平安のことば　No.{nxt['n']:02d}", font=R.F(R.BOLD, 32), fill=T["pop"])
        t = nxt["q"].replace("\n", ""); dr.text((126, by + 70), t, font=R.fit(dr, [t], R.BLACK, 48, 820), fill=R.CREAM)
    else:
        dr.text((126, by + 22), "コメントで教えてね", font=R.F(R.BOLD, 32), fill=T["pop"])
        t = "10のことばで、どれが心に残った？"; dr.text((126, by + 70), t, font=R.fit(dr, [t], R.BLACK, 46, 820), fill=R.CREAM)
    dr.text((W - 90 - dr.textlength("@ch_rist_is_all", font=R.F(R.MED, 34)), H - 118), "@ch_rist_is_all", font=R.F(R.MED, 34), fill=T["soft"])
    R.footer(dr, T, dark=True, nxt=False)
    return im

if __name__ == "__main__":
    D = json.load(open(os.path.join(BASE, "peace.json"))); by = {x["n"]: x for x in D}
    want = [int(a) for a in sys.argv[1:]]
    for x in D:
        if want and x["n"] not in want: continue
        pages = [cover(x), verse(x), body(x, 1, "やさしく言うと", x["para"]), body(x, 2, "だれが、だれに？", x["ctx"]),
                 body(x, 3, "このことばの意味", x["mean"]), body(x, 4, "今日のあなたへ", x["you"]), pray(x), cta(x, by.get(x["n"] + 1))]
        for j, p in enumerate(pages, 1): p.save(f"{R.OUT}/p{x['n']:02d}_{j}.jpg", quality=93)
    print("done")
