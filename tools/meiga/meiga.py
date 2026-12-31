"""名画で見る聖書（シネマ版）
python3 meiga.py ep.json voice   → 声だけ作って読みを表示
python3 meiga.py ep.json still k t → 1枚
python3 meiga.py ep.json         → 全部
"""
import sys, os, json, subprocess, math
import numpy as np
sys.path.insert(0, "/home/claude/church/v2"); sys.path.insert(0, "/home/claude/pd")
from cine import *
from PIL import Image, ImageDraw, ImageFont

EP = json.load(open(sys.argv[1])); MODE = sys.argv[2] if len(sys.argv) > 2 else "full"
WD = "/home/claude/pd/ep_" + EP["slug"]; os.makedirs(WD, exist_ok=True); os.chdir(WD)
VOICE = EP.get("voice", "jm_kumo"); TALK = EP.get("talk", 1.0); XF = 0.6
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

def make_voice():
    os.environ["HITOIKI_VOICE"] = VOICE; os.environ["HITOIKI_SPEED"] = str(TALK)
    import soundfile as sf, talk2
    info = {}
    for s in EP["scenes"]:
        sr = 24000; parts = [np.zeros(int(sr*0.4), np.float32)]; t = 0.4; marks = []
        for j, l in enumerate(s["voice"]):
            a, sr, ph = talk2.say(l); print(s["k"], ph)
            parts.append(a); t += len(a)/sr; marks.append(t)
            g = 0.45 if j < len(s["voice"])-1 else 0
            parts.append(np.zeros(int(sr*g), np.float32)); t += g
        tail = 4.2 if s.get("end") else 0.8
        parts.append(np.zeros(int(sr*tail), np.float32))
        v = np.concatenate(parts); sf.write(f"{s['k']}.wav", v, sr)
        info[s["k"]] = {"dur": round(len(v)/sr, 3), "marks": [round(m, 3) for m in marks]}
    json.dump(info, open("timing.json", "w"), indent=1)
    print("合計", round(sum(x["dur"] for x in info.values()), 1), "秒")

SRC = {}
def src(name):
    a = EP.get("art", {}).get(name, {})
    if name not in SRC: SRC[name] = grade("/home/claude/pd/" + name, box=a.get("box"), color=a.get("color", False))
    return SRC[name]

def label(im, txt, a=1.0):
    d = ImageDraw.Draw(im, "RGBA"); f = ImageFont.truetype(SERIF, 30, index=0)
    tw = d.textlength(txt, font=f); d.text(((W-tw)/2, 45), txt, font=f, fill=(226, 196, 140, int(230*a)))

def hook(im, txt, t):
    a = min(1, max(0, (2.6-t)/0.4))
    if a <= 0: return im
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = ImageFont.truetype(SANS, 66, index=0); yy = 300
    for ln in txt.split("\n"):
        tw = d.textlength(ln, font=f)
        d.rectangle(((W-tw)/2-26, yy-14, (W+tw)/2+26, yy+86), fill=(12, 8, 4, int(200*a)))
        d.text(((W-tw)/2, yy), ln, font=f, fill=(255, 220, 150, int(255*a))); yy += 112
    im = im.convert("RGBA"); im.alpha_composite(lay); return im.convert("RGB")

def title_card(im, t):
    """最初の約3秒：まん中に大きくタイトル（1枚目＝サムネイルにも出る）"""
    a = 1.0 if t < 2.6 else max(0.0, 1 - (t-2.6)/0.45)
    if a <= 0 or not EP.get("title"): return im
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cy = 900
    for k in range(260):   # 上下にやわらかく消える暗い帯
        al = int(170*a*(1 - abs(k-130)/130)**0.6)
        d.line((0, cy-130+k, W, cy-130+k), fill=(10, 6, 3, al))
    f1 = ImageFont.truetype(SERIF, 40, index=0); lab = EP["label"]
    tw = d.textlength(lab, font=f1); d.text(((W-tw)/2, cy-112), lab, font=f1, fill=(226, 190, 128, int(255*a)))
    ttl = EP["title"]; size = 132 if len(ttl) <= 5 else (112 if len(ttl) <= 7 else 96)
    f2 = ImageFont.truetype(SERIF, size, index=0); tw = d.textlength(ttl, font=f2)
    d.text(((W-tw)/2, cy-50), ttl, font=f2, fill=(255, 246, 228, int(255*a)), stroke_width=4, stroke_fill=(10, 6, 3, int(220*a)))
    y2 = cy-50+size+34
    d.line(((W-tw)/2, y2, (W+tw)/2, y2), fill=(214, 176, 110, int(230*a)), width=3)
    if EP.get("title_en"):
        f3 = ImageFont.truetype(SERIF, 42, index=0); te = EP["title_en"]; tw2 = d.textlength(te, font=f3)
        d.text(((W-tw2)/2, y2+18), te, font=f3, fill=(240, 218, 176, int(245*a)), stroke_width=3, stroke_fill=(10, 6, 3, int(210*a)))
    im = im.convert("RGBA"); im.alpha_composite(lay); return im.convert("RGB")

def bar(im, p):
    d = ImageDraw.Draw(im); d.rectangle((0, H-110, int(W*p), H-104), fill=(214, 176, 110))

def endcard(im, t, s):
    a = min(1, max(0, (t - s["end_at"])/0.8))
    if a <= 0: return im
    dark = Image.new("RGB", im.size, (14, 10, 6)); im = Image.blend(im, dark, 0.78*a)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = ImageFont.truetype(SERIF, 74, index=0); yy = 640
    for ln in s["big"].split("\n"):
        tw = d.textlength(ln, font=f); d.text(((W-tw)/2, yy), ln, font=f, fill=(255, 240, 214, int(255*a))); yy += 112
    f2 = ImageFont.truetype(SERIF, 36, index=0); tw = d.textlength(s["src"], font=f2)
    d.text(((W-tw)/2, yy+30), s["src"], font=f2, fill=(220, 186, 126, int(240*a)))
    if s.get("big_en"):
        import textwrap
        fe = ImageFont.truetype(SERIF, 38, index=0); ye = yy + 100
        for ln in textwrap.wrap(s["big_en"], 36):
            tw = d.textlength(ln, font=fe); d.text(((W-tw)/2, ye), ln, font=fe, fill=(236, 212, 168, int(235*a))); ye += 50
    f3 = ImageFont.truetype(SANS, 40, index=0)
    for k, ln in enumerate(["保存して、また見てね", "ひといき聖書"]):
        tw = d.textlength(ln, font=f3); d.text(((W-tw)/2, 1300+k*80), ln, font=f3, fill=(214, 176, 110, int(255*a)))
    f4 = ImageFont.truetype(SANS, 30, index=0); q = EP.get("endq", "")
    tw = d.textlength(q, font=f4); d.text(((W-tw)/2, 1500), q, font=f4, fill=(200, 180, 150, int(220*a)))
    im = im.convert("RGBA"); im.alpha_composite(lay); return im.convert("RGB")

def scene_frames(s, T):
    n = int(round(T["dur"]*FPS)) + int(XF*FPS)
    cam = shot(src(s["img"]), n, s["cam"][0], s["cam"][1], None)
    return n, cam

def caption_for(s, T, t):
    marks = T["marks"]; idx = 0 if (len(s["cap"]) == 1 or t < marks[0] + 0.2) else 1
    start = 0.15 if idx == 0 else marks[0] + 0.2
    end = marks[-1] + 0.6 if not s.get("end") else s.get("end_at", 99)
    a = min(1, max(0, (t-start)/0.35)) * min(1, max(0, (end - t)/0.3)) if idx == len(s["cap"])-1 else min(1, max(0, (t-start)/0.35)) * min(1, max(0, (marks[0]+0.2-t)/0.2))
    en = (s.get("cap_en") or [None]*len(s["cap"]))[idx]
    return s["cap"][idx].split("\n"), a, en

def render():
    TM = json.load(open("timing.json")); sc = EP["scenes"]
    total = sum(TM[s["k"]]["dur"] for s in sc); offs = []; o = 0
    for s in sc: offs.append(o); o += TM[s["k"]]["dur"]
    for s in sc:
        if s.get("end"): s["end_at"] = TM[s["k"]]["marks"][-1] + 0.2
    nfr = int(round(total*FPS))
    DEP = {}
    def dep(name):
        a = EP.get("art", {}).get(name, {})
        if name not in DEP: DEP[name] = load_depth("/home/claude/pd/" + name.rsplit(".",1)[0] + "_depth.png", box=a.get("box"))
        return DEP[name]
    def mk(s):
        n = int((TM[s["k"]]["dur"]+XF)*FPS)+2
        if EP.get("p3d", True):
            p = s.get("p3d", {})
            return shot3d(src(s["img"]), dep(s["img"]), n, tuple(s["cam"][0]), tuple(s["cam"][1]), px=p.get("px", 0.08), py=p.get("py", 0.0), zoom=p.get("zoom", 0.08))
        return shot(src(s["img"]), n, tuple(s["cam"][0]), tuple(s["cam"][1]), None)
    cams = {s["k"]: mk(s) for s in sc}
    def frame(i):
        tg = i/FPS; k = max(j for j in range(len(sc)) if offs[j] <= tg + 1e-6); s = sc[k]; T = TM[s["k"]]
        t = tg - offs[k]; fi = int(t*FPS) + int(XF*FPS)
        fr = cams[s["k"]](min(fi, int((T["dur"]+XF)*FPS)+1))
        if k > 0 and t < XF:
            p = sc[k-1]; pT = TM[p["k"]]; pf = int((pT["dur"]+t)*FPS) + int(XF*FPS)
            fr = cams[p["k"]](min(pf, int((pT["dur"]+XF)*FPS)+1))*(1-t/XF) + fr*(t/XF)
        im = post(fr, i, tuple(s.get("light", (540, 500, 900, 0.3))))
        if k == 0 and EP.get("hook"): im = hook(im, EP["hook"], t)
        if s.get("end"): im = endcard(im, t, s)
        if k == 0: im = title_card(im, t)
        lines, a, en = caption_for(s, T, t)
        if k == 0 and EP.get("title") and t < 3.0: a = 0
        if a > 0: im = text(im, lines, a, y=1440 - (len(lines)-1)*40 - (60 if en else 0), en=en)
        label(im, EP["label"]); bar(im, tg/total)
        return im
    return frame, nfr, sc

if MODE == "voice": make_voice()
elif MODE == "still":
    frame, nfr, sc = render(); TM = json.load(open("timing.json"))
    off = 0
    for s in sc:
        if s["k"] == sys.argv[3]: break
        off += TM[s["k"]]["dur"]
    for tt in sys.argv[4:]:
        i = int((off+float(tt))*FPS); frame(i).save(f"/tmp/m_{sys.argv[3]}_{tt}.jpg", quality=88)
elif MODE == "full":
    frame, nfr, sc = render()
    subprocess.run("ffmpeg -y -loglevel error " + " ".join(f"-i {s['k']}.wav" for s in sc) +
                   f" -filter_complex \"{''.join(f'[{j}:a]' for j in range(len(sc)))}concat=n={len(sc)}:v=0:a=1[a]\" -map \"[a]\" -ar 48000 voice.wav", shell=True, check=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", "voice.wav", "-c:v", "libx264", "-crf", "23", "-maxrate", "9M", "-bufsize", "18M", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(nfr): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace("tmp.mp4", EP["slug"] + ".mp4"); print("done")

if MODE == "sheet":
    frame, nfr, sc = render(); TM = json.load(open("timing.json")); off = 0; ims = []
    for s in sc:
        T = TM[s["k"]]; t = T["marks"][-1] if not s.get("end") else T["dur"] - 0.5
        ims.append(frame(int((off + t - 0.3)*FPS)).resize((360, 640))); off += T["dur"]
    S = Image.new("RGB", (360*5, 640*2))
    for i, im in enumerate(ims): S.paste(im, ((i % 5)*360, (i//5)*640))
    S.save(f"/tmp/sheet_{EP['slug']}.jpg", quality=85)
