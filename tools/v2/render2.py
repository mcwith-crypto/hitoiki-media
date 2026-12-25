"""ひといき聖書 スワイプ投稿 v2 レンダラー
使い方: python3 render2.py study [番号...] / python3 render2.py cars [c2 c3 ...]
出力: out/s01_1.jpg ... (まなび7枚) / out/c2_1.jpg ... (ことば7枚)
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
D = "/usr/share/fonts/opentype/noto/"
_fc = {}
def F(name, size):
    k = (name, int(size))
    if k not in _fc:
        _fc[k] = ImageFont.truetype(D + name, int(size), index=0)
    return _fc[k]
BLACK, BOLD, MED, REG = "NotoSansCJK-Black.ttc", "NotoSansCJK-Bold.ttc", "NotoSansCJK-Medium.ttc", "NotoSansCJK-Regular.ttc"
SERIF, SERIFB = "NotoSerifCJK-SemiBold.ttc", "NotoSerifCJK-Bold.ttc"

PAPER = (251, 249, 243); INK = (52, 47, 42); SUB = (128, 118, 106); CREAM = (250, 246, 236)
THEMES = {
    "verse": dict(dark=(44, 76, 58), acc=(78, 122, 88), light=(226, 238, 226), mark=(206, 230, 200), pop=(236, 214, 150), soft=(190, 214, 194)),
    "study": dict(dark=(36, 56, 90), acc=(62, 98, 150), light=(226, 233, 245), mark=(255, 226, 140), pop=(255, 214, 120), soft=(190, 204, 228)),
    "xmas":  dict(dark=(116, 34, 40), acc=(164, 58, 56), light=(246, 230, 226), mark=(246, 214, 200), pop=(232, 196, 120), soft=(232, 190, 186)),
    "newyear": dict(dark=(30, 44, 74), acc=(150, 116, 52), light=(244, 236, 220), mark=(242, 222, 170), pop=(226, 190, 110), soft=(196, 204, 226)),
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)

# ---------- 共通部品 ----------
def tw(dr, s, f):
    return dr.textlength(s.replace("⟪", "").replace("⟫", ""), font=f)

def fit(dr, lines, name, size, maxw, minsize=24):
    while size > minsize:
        f = F(name, size)
        if max(tw(dr, s, f) for s in lines) <= maxw:
            return f
        size -= 2
    return F(name, size)

def text_lines(dr, lines, f, x, y, fill, lh, align="left", mark=None, cx=W // 2):
    """⟪⟫で囲んだ部分にマーカーを引いて描く。行をまたいでもよい。"""
    on = False
    for s in lines:
        w = tw(dr, s, f)
        xx = x if align == "left" else cx - w / 2
        segs, cur = [], ""
        for ch in s:
            if ch in "⟪⟫":
                segs.append((cur, on)); cur = ""; on = (ch == "⟪")
            else:
                cur += ch
        segs.append((cur, on))
        for t, m in segs:
            if not t:
                continue
            l = dr.textlength(t, font=f)
            if m and mark:
                dr.rectangle((xx - 2, y + f.size * 0.62, xx + l + 2, y + f.size * 1.12), fill=mark)
            dr.text((xx, y), t, font=f, fill=fill)
            xx += l
        y += lh
    return y

def sprout(dr, cx, cy, k, c1, c2):
    dr.line((cx, cy + 34 * k, cx, cy - 6 * k), fill=c1, width=max(3, int(7 * k)))
    dr.ellipse((cx - 44 * k, cy - 22 * k, cx - 2 * k, cy + 4 * k), fill=c1)
    dr.ellipse((cx + 2 * k, cy - 40 * k, cx + 52 * k, cy - 8 * k), fill=c2)

def bookmark(dr, x, y, s, c):
    dr.polygon([(x, y), (x + s, y), (x + s, y + s * 1.3), (x + s / 2, y + s * 0.9), (x, y + s * 1.3)], fill=c)

def plane(dr, x, y, s, c):
    dr.polygon([(x, y + s * 0.55), (x + s * 1.2, y), (x + s * 0.75, y + s * 1.2), (x + s * 0.55, y + s * 0.75)], fill=c)

def person(dr, x, y, s, c):
    dr.ellipse((x + s * 0.3, y, x + s * 0.9, y + s * 0.6), fill=c)
    dr.pieslice((x, y + s * 0.65, x + s * 1.2, y + s * 1.85), 180, 360, fill=c)

def progress(dr, i, n, T):
    x0, x1, y = 90, W - 90, 64
    gap = 12; w = (x1 - x0 - gap * (n - 1)) / n
    for k in range(n):
        dr.rounded_rectangle((x0 + k * (w + gap), y, x0 + k * (w + gap) + w, y + 10), radius=5,
                             fill=T["acc"] if k <= i else T["light"])

def footer(dr, T, dark=False, nxt=True):
    c1 = T["soft"] if dark else T["acc"]
    sprout(dr, 112, H - 92, 0.55, c1, T["pop"] if dark else T["soft"])
    dr.text((146, H - 118), "ひといき聖書", font=F(BOLD, 32), fill=CREAM if dark else T["acc"])
    if nxt:
        s = "次へ  →"; f = F(BOLD, 32)
        dr.text((W - 90 - dr.textlength(s, font=f), H - 118), s, font=f, fill=CREAM if dark else SUB)

def pill(dr, x, y, text, f, bg, fg, padx=34, pady=14, outline=None):
    w = dr.textlength(text, font=f)
    box = (x, y, x + w + padx * 2, y + f.size + pady * 2 + 6)
    if outline:
        dr.rounded_rectangle(box, radius=(box[3] - box[1]) / 2, outline=outline, width=4)
    else:
        dr.rounded_rectangle(box, radius=(box[3] - box[1]) / 2, fill=bg)
    dr.text((x + padx, y + pady - 2), text, font=f, fill=fg)
    return box

def new(bg):
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im)

def deco_circles(dr, T):
    c = tuple(min(255, v + 14) for v in T["dark"])
    dr.ellipse((W - 420, -260, W + 260, 420), fill=c)
    dr.ellipse((-300, H - 360, 260, H + 200), fill=c)

def cta_rows(dr, T, rows, y):
    icons = [bookmark, plane, person]
    for k, t in enumerate(rows):
        dr.rounded_rectangle((90, y, W - 90, y + 118), radius=30, fill=tuple(min(255, v + 22) for v in T["dark"]))
        icons[k](dr, 140, y + 30, 46, T["pop"])
        dr.text((230, y + 30), t, font=fit(dr, [t], BOLD, 46, W - 340), fill=CREAM)
        y += 140
    return y

# ---------- まなび ----------
def study_cover(x, T):
    im, dr = new(T["dark"]); deco_circles(dr, T)
    pill(dr, 90, 110, f"聖書のまなび　No.{x['n']:02d}", F(BOLD, 36), None, CREAM, outline=CREAM)
    kf = fit(dr, [x["key"]], BLACK, 300, 900)
    dr.text((84, 250), x["key"], font=kf, fill=T["pop"])
    ql = x["q"].split("\n"); qf = fit(dr, ql, BLACK, 96, 900)
    y = 250 + kf.size * 1.22 + 20
    y = text_lines(dr, ql, qf, 90, y, CREAM, qf.size * 1.32)
    sl = x["sum"].split("\n"); sf = fit(dr, sl, MED, 44, 900)
    text_lines(dr, sl, sf, 90, y + 34, T["soft"], 64)
    pill(dr, 90, H - 270, "スワイプして学ぼう  →", F(BLACK, 42), T["pop"], T["dark"], padx=44, pady=20)
    footer(dr, T, dark=True, nxt=False)
    return im

def study_slide(x, i, T):
    head, body, note = x["s"][i]
    im, dr = new(PAPER); progress(dr, i, 4, T)
    dr.text((90, 104), f"No.{x['n']:02d}　{x['key']}", font=F(BOLD, 32), fill=T["acc"])
    s = f"{i + 1} / 4"; f = F(BOLD, 32); dr.text((W - 90 - dr.textlength(s, font=f), 104), s, font=f, fill=SUB)
    nf_ = F(BLACK, 170); ns = f"{i + 1:02d}"
    dr.text((W - 80 - dr.textlength(ns, font=nf_), 130), ns, font=nf_, fill=T["light"])
    hf = fit(dr, [head], BLACK, 76, 900)
    dr.text((90, 250), head, font=hf, fill=T["dark"])
    dr.rounded_rectangle((92, 250 + hf.size * 1.4, 92 + 120, 250 + hf.size * 1.4 + 12), radius=6, fill=T["acc"])
    lines = body.split("\n")
    verse = "文語訳" in (note or "")
    top = 250 + hf.size * 1.4 + 70
    bottom = H - (330 if note else 190)
    if verse:
        bf = fit(dr, lines, SERIFB, 80, 860); lh = bf.size * 1.6
        bh = len(lines) * lh + 90
        y0 = top + max(0, (bottom - top - bh) / 2)
        dr.rounded_rectangle((90, y0 - 30, W - 90, y0 + bh - 20), radius=36, fill=T["light"])
        dr.text((110, y0 - 70), "“", font=F(SERIFB, 160), fill=T["soft"])
        text_lines(dr, lines, bf, 140, y0 + 20, INK, lh)
        if note:
            nf = F(MED, 34); dr.text((W - 120 - dr.textlength(note, font=nf), y0 + bh + 10), note, font=nf, fill=SUB)
    else:
        bf = fit(dr, lines, BOLD, 64, 900); lh = bf.size * 1.72
        bh = len(lines) * lh
        y0 = top + max(0, (bottom - top - bh) / 2.2)
        text_lines(dr, lines, bf, 90, y0, INK, lh, mark=T["mark"])
        if note:
            nf = fit(dr, [note], MED, 40, 700); by = H - 300
            dr.rounded_rectangle((90, by, W - 90, by + 120), radius=28, fill=T["light"])
            pill(dr, 116, by + 30, "ひとこと", F(BOLD, 30), T["acc"], CREAM, padx=22, pady=8)
            dr.text((300, by + 60 - nf.size * 0.66), note, font=nf, fill=INK)
    footer(dr, T)
    return im

def study_summary(x, T):
    im, dr = new(PAPER); progress(dr, 4, 4, T)
    dr.text((90, 104), f"No.{x['n']:02d}　{x['key']}", font=F(BOLD, 32), fill=T["acc"])
    text_lines(dr, ["⟪まとめ⟫"], F(BLACK, 96), 90, 170, T["dark"], 120, mark=T["mark"])
    ql = x["q"].replace("\n", ""); dr.text((90, 320), ql, font=fit(dr, [ql], BOLD, 42, 900), fill=SUB)
    y = 420
    for k, t in enumerate(x["sum3"]):
        dr.rounded_rectangle((90, y, W - 90, y + 170), radius=34, fill=(255, 255, 255), outline=T["light"], width=4)
        dr.ellipse((126, y + 45, 206, y + 125), fill=T["acc"])
        dr.text((150, y + 52), str(k + 1), font=F(BLACK, 52), fill=CREAM)
        tf = fit(dr, [t], BOLD, 50, 700)
        dr.text((240, y + 85 - tf.size * 0.68), t, font=tf, fill=INK)
        y += 200
    bookmark(dr, 96, y + 40, 40, T["acc"])
    dr.text((160, y + 44), "保存しておくと、いつでも見返せます", font=F(BOLD, 40), fill=T["acc"])
    footer(dr, T)
    return im

def study_cta(x, T, nxt):
    im, dr = new(T["dark"]); deco_circles(dr, T)
    sprout(dr, 150, 190, 1.5, T["soft"], T["pop"])
    y = text_lines(dr, ["知らなかった！と思ったら", "保存しておいてね"], F(BLACK, 72), 90, 300, CREAM, 104)
    y = cta_rows(dr, T, ["保存して、あとで見返す", "気になる人に、送ってあげる", "フォローで、毎日ひとつ学べる"], y + 50)
    by = y + 20
    dr.rounded_rectangle((90, by, W - 90, by + 150), radius=30, outline=T["pop"], width=4)
    if x.get("next"):
        lab, t = x["next"]
        dr.text((126, by + 22), lab, font=F(BOLD, 32), fill=T["pop"])
        dr.text((126, by + 70), t, font=fit(dr, [t], BLACK, 50, 820), fill=CREAM)
    elif nxt:
        dr.text((126, by + 22), f"次回のまなび　No.{nxt['n']:02d}", font=F(BOLD, 32), fill=T["pop"])
        t = nxt["q"].replace("\n", ""); dr.text((126, by + 70), t, font=fit(dr, [t], BLACK, 50, 820), fill=CREAM)
    else:
        dr.text((126, by + 22), "全20回、読んでくれてありがとう", font=F(BOLD, 32), fill=T["pop"])
        dr.text((126, by + 70), "最初の1回から、また読み返してね", font=fit(dr, ["最初の1回から、また読み返してね"], BLACK, 46, 820), fill=CREAM)
    dr.text((W - 90 - dr.textlength("@ch_rist_is_all", font=F(MED, 34)), H - 118), "@ch_rist_is_all", font=F(MED, 34), fill=T["soft"])
    footer(dr, T, dark=True, nxt=False)
    return im

def run_study(nums):
    D_ = json.load(open(os.path.join(os.path.dirname(__file__), "study2.json")))
    by = {x["n"]: x for x in D_}
    for x in D_:
        if nums and x["n"] not in nums:
            continue
        T = THEMES["study"]; k = f"s{x['n']:02d}"
        pages = [study_cover(x, T)] + [study_slide(x, i, T) for i in range(4)] + [study_summary(x, T), study_cta(x, T, by.get(x["n"] + 1))]
        for j, p in enumerate(pages, 1):
            p.save(f"{OUT}/{k}_{j}.jpg", quality=93)

# ---------- 聖書のことば ----------
PARA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "para.json")))

def car_theme(k):
    return THEMES["xmas"] if k == "c6" else THEMES["newyear"] if k in ("c8", "c16") else THEMES["verse"]

def car_cover(k, c, T):
    im, dr = new(T["dark"]); deco_circles(dr, T)
    sprout(dr, 140, 170, 1.4, T["soft"], T["pop"])
    lab = "クリスマスのおはなし" if k == "c6" else "聖書のことば　4つ"
    pill(dr, 90, 270, lab, F(BOLD, 36), None, CREAM, outline=CREAM)
    tl = c["title"].split("\n"); tf = fit(dr, tl, BLACK, 118, 900)
    y = text_lines(dr, tl, tf, 90, 400, CREAM, tf.size * 1.3)
    sl = c["sub"].split("\n"); text_lines(dr, sl, fit(dr, sl, MED, 46, 900), 90, y + 40, T["soft"], 66)
    pill(dr, 90, H - 270, "スワイプして読んでね  →", F(BLACK, 42), T["pop"], T["dark"], padx=44, pady=20)
    footer(dr, T, dark=True, nxt=False)
    return im

def car_slide(k, c, i, T):
    head, verse, src, msg = c["v"][i]
    im, dr = new(PAPER); progress(dr, i, 4, T)
    s = f"{i + 1} / 4"; f = F(BOLD, 32); dr.text((W - 90 - dr.textlength(s, font=f), 104), s, font=f, fill=SUB)
    hf = fit(dr, [head], BLACK, 50, 700)
    pill(dr, 90, 96, head, hf, T["acc"], CREAM, padx=34, pady=14)
    vl = verse.split("\n")
    ml = msg.split("\n"); mf = fit(dr, ml, BLACK, 58, 740)
    mh = len(ml) * mf.size * 1.42
    if src:
        vf = fit(dr, vl, SERIFB, 88 if len(vl) < 4 else 66, 880); lh = vf.size * 1.5
        pl = PARA[src].split("\n"); pf = fit(dr, pl, BOLD, 52, 880)
        blk = len(vl) * lh + 90 + 84 + len(pl) * pf.size * 1.55
        area_top, area_bot = 220, H - 200 - mh - 80
        y = area_top + max(0, (area_bot - area_top - blk) / 2) + 40
        dr.text((70, y - 90), "“", font=F(SERIFB, 220), fill=T["light"])
        y = text_lines(dr, vl, vf, 100, y, INK, lh)
        sf = F(MED, 32); src_t = f"（{src}・文語訳）"
        dr.text((100, y + 4), src_t, font=sf, fill=SUB)
        y += 90
        pill(dr, 90, y, "やさしく言うと", F(BOLD, 30), None, T["acc"], padx=24, pady=8, outline=T["acc"])
        y += 84
        y = text_lines(dr, pl, pf, 100, y, INK, pf.size * 1.55)
    else:
        vf = fit(dr, vl, BLACK, 96, 880)
        bh = len(vl) * vf.size * 1.45
        y = 220 + max(0, (H - 200 - mh - 80 - 220 - bh) / 2)
        y = text_lines(dr, vl, vf, 100, y, INK, vf.size * 1.45, mark=T["mark"])
    # メッセージ（下にそろえる）
    my = max(y + 70, H - 200 - mh)
    dr.rounded_rectangle((90, my - 36, W - 90, my + mh + 22), radius=34, fill=T["light"])
    sprout(dr, 150, my + mh / 2 - 4, 0.62, T["acc"], T["soft"])
    text_lines(dr, ml, mf, 210, my - 4, T["dark"], mf.size * 1.42)
    footer(dr, T)
    return im

def car_summary(k, c, T):
    im, dr = new(PAPER); progress(dr, 4, 4, T)
    text_lines(dr, ["⟪4つのことば⟫", "まとめ"], F(BLACK, 80), 90, 110, T["dark"], 104, mark=T["mark"])
    y = 340
    for n, (head, verse, src, msg) in enumerate(c["v"]):
        dr.rounded_rectangle((90, y, W - 90, y + 172), radius=30, fill=(255, 255, 255), outline=T["light"], width=4)
        dr.ellipse((120, y + 50, 196, y + 126), fill=T["acc"])
        dr.text((143, y + 56), str(n + 1), font=F(BLACK, 48), fill=CREAM)
        dr.text((230, y + 26), head, font=fit(dr, [head], BOLD, 34, 720), fill=T["acc"])
        m = msg.replace("\n", "")
        dr.text((230, y + 82), m, font=fit(dr, [m], BOLD, 44, 730), fill=INK)
        y += 190
    bookmark(dr, 96, y + 14, 36, T["acc"])
    dr.text((156, y + 16), "保存して、必要な日に見返してね", font=F(BOLD, 38), fill=T["acc"])
    footer(dr, T)
    return im

def car_cta(k, c, T):
    im, dr = new(T["dark"]); deco_circles(dr, T)
    sprout(dr, 150, 190, 1.5, T["soft"], T["pop"])
    ll = c["last"].split("\n"); lf = fit(dr, ll, BLACK, 80, 900)
    y = text_lines(dr, ll, lf, 90, 300, CREAM, lf.size * 1.35)
    y = cta_rows(dr, T, ["保存して、つらい日に見返す", "必要な人に、送ってあげる", "フォローで、毎日ひとこと"], y + 60)
    by = y + 20
    dr.rounded_rectangle((90, by, W - 90, by + 150), radius=30, outline=T["pop"], width=4)
    dr.text((126, by + 22), "コメントで教えてね", font=F(BOLD, 32), fill=T["pop"])
    q = "どのことばが、心に残った？（番号でOK）"
    dr.text((126, by + 70), q, font=fit(dr, [q], BLACK, 44, 820), fill=CREAM)
    dr.text((W - 90 - dr.textlength("@ch_rist_is_all", font=F(MED, 34)), H - 118), "@ch_rist_is_all", font=F(MED, 34), fill=T["soft"])
    footer(dr, T, dark=True, nxt=False)
    return im

def run_cars(keys):
    C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cars_all.json")))
    for k, c in C.items():
        if keys and k not in keys:
            continue
        T = car_theme(k)
        pages = [car_cover(k, c, T)] + [car_slide(k, c, i, T) for i in range(4)] + [car_summary(k, c, T), car_cta(k, c, T)]
        for j, p in enumerate(pages, 1):
            p.save(f"{OUT}/{k}_{j}.jpg", quality=93)

if __name__ == "__main__":
    mode = sys.argv[1]
    args = sys.argv[2:]
    if mode == "study":
        run_study([int(a) for a in args])
    else:
        run_cars(args)
    print("done")
