"""8秒動画 v2: 1枚目=目を止めるひとこと（濃い色）、2枚目=聖句＋やさしく言うと＋メッセージ
使い方: python3 loop3.py [h1 h2 ...]
"""
import json, sys, os, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render2 as R

W, H = 1080, 1920
R.W, R.H = W, H
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "vout"); os.makedirs(OUT, exist_ok=True)
PARA = json.load(open(os.path.join(BASE, "para.json")))

def theme(k):
    if k in ("h9", "h10"): return R.THEMES["xmas"]
    if k in ("h15", "h16"): return R.THEMES["newyear"]
    return R.THEMES["verse"]

def frame_a(x, T):
    im = Image.new("RGB", (W, H), T["dark"]); dr = ImageDraw.Draw(im)
    c = tuple(min(255, v + 14) for v in T["dark"])
    dr.ellipse((W - 460, 120, W + 300, 880), fill=c); dr.ellipse((-340, H - 760, 360, H - 60), fill=c)
    R.sprout(dr, W // 2, 520, 2.0, T["soft"], T["pop"])
    hl = x["hook"].split("\n"); hf = R.fit(dr, hl, R.BLACK, 110, 920)
    y = 700
    for s in hl:
        w = dr.textlength(s, font=hf); dr.text(((W - w) / 2, y), s, font=hf, fill=R.CREAM); y += hf.size * 1.35
    s = "聖書のことばを、ひとつ。"; f = R.F(R.MED, 46)
    dr.text(((W - dr.textlength(s, font=f)) / 2, y + 60), s, font=f, fill=T["soft"])
    s = "ひといき聖書"; f = R.F(R.BOLD, 40)
    dr.text(((W - dr.textlength(s, font=f)) / 2, 1560), s, font=f, fill=T["pop"])
    return im

def frame_b(x, T):
    im = Image.new("RGB", (W, H), R.PAPER); dr = ImageDraw.Draw(im)
    hl = x["hook"].replace("\n", ""); hf = R.fit(dr, [hl], R.BLACK, 50, 820)
    w = dr.textlength(hl, font=hf)
    dr.rounded_rectangle(((W - w) / 2 - 40, 230, (W + w) / 2 + 40, 230 + hf.size + 40), radius=40, fill=T["acc"])
    dr.text(((W - w) / 2, 246), hl, font=hf, fill=R.CREAM)
    vl = x["v"].split("\n"); vf = R.fit(dr, vl, R.SERIFB, 84, 920); lh = vf.size * 1.6
    y = 420
    dr.text((80, y - 110), "“", font=R.F(R.SERIFB, 240), fill=T["light"])
    for s in vl:
        ww = dr.textlength(s, font=vf); dr.text(((W - ww) / 2, y), s, font=vf, fill=R.INK); y += lh
    s = f"（{x['src']}・文語訳）"; f = R.F(R.MED, 34)
    dr.text(((W - dr.textlength(s, font=f)) / 2, y + 6), s, font=f, fill=R.SUB); y += 110
    lab = "やさしく言うと"; lf = R.F(R.BOLD, 32); lw = dr.textlength(lab, font=lf)
    dr.rounded_rectangle(((W - lw) / 2 - 26, y, (W + lw) / 2 + 26, y + 58), radius=29, outline=T["acc"], width=4)
    dr.text(((W - lw) / 2, y + 8), lab, font=lf, fill=T["acc"]); y += 96
    pl = PARA[x["src"]].split("\n"); pf = R.fit(dr, pl, R.BOLD, 54, 920)
    for s in pl:
        ww = dr.textlength(s, font=pf); dr.text(((W - ww) / 2, y), s, font=pf, fill=R.INK); y += pf.size * 1.55
    ml = x["para"].split("\n"); mf = R.fit(dr, ml, R.BLACK, 64, 860); mh = len(ml) * mf.size * 1.42
    my = max(y + 80, 1330 - mh)
    box_bottom = my + mh + 30
    dr.rounded_rectangle((90, my - 44, W - 90, box_bottom), radius=40, fill=T["light"])
    for s in ml:
        ww = dr.textlength(s, font=mf); dr.text(((W - ww) / 2, my), s, font=mf, fill=T["dark"]); my += mf.size * 1.42
    cl = x["cta"].split("\n"); cf = R.F(R.MED, 40); cy = max(1460, int(box_bottom + 44))
    for s in cl:
        ww = dr.textlength(s, font=cf); dr.text(((W - ww) / 2, cy), s, font=cf, fill=R.SUB); cy += 58
    ly = max(1600, cy + 24)
    R.sprout(dr, W // 2 - 130, ly + 32, 0.6, T["acc"], T["soft"])
    s = "ひといき聖書"; f = R.F(R.BOLD, 40); dr.text((W // 2 - 90, ly), s, font=f, fill=T["acc"])
    return im

def build(x):
    T = theme(x["k"]); k = x["k"]
    a, b = f"{OUT}/{k}_a.png", f"{OUT}/{k}_b.png"
    frame_a(x, T).save(a); frame_b(x, T).save(b)
    Tt = 8
    cmd = (f"ffmpeg -y -loglevel error -loop 1 -t 3.0 -r 30 -i {a} -loop 1 -t 5.6 -r 30 -i {b} "
           f"-f lavfi -i \"aevalsrc='0.05*(sin(2*PI*130.81*t)+0.8*sin(2*PI*261.63*t)+0.6*sin(2*PI*329.63*t)+0.5*sin(2*PI*392*t))':s=48000:d={Tt}\" "
           f"-filter_complex \"[0][1]xfade=transition=fade:duration=0.5:offset=2.4,format=yuv420p[v];[2]afade=t=in:d=0.6,afade=t=out:st=7:d=1,lowpass=f=1800[a]\" "
           f"-map \"[v]\" -map \"[a]\" -c:v libx264 -preset veryfast -crf 20 -r 30 -c:a aac -b:a 128k -t {Tt} -movflags +faststart {OUT}/{k}.mp4")
    subprocess.run(cmd, shell=True, check=True)

if __name__ == "__main__":
    L = json.load(open(os.path.join(BASE, "loops_all.json")))
    want = sys.argv[1:]
    for x in L:
        if want and x["k"] not in want: continue
        build(x); print(x["k"])
