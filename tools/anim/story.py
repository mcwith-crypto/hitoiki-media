"""聖書のお話アニメ 共通の仕組み
各お話のファイル（lostsheep.py など）が TITLE, SLUG, SCENES を決めて run() を呼ぶ。
SCENES の1つ = dict(k, voice=[文1, 文2], cap=[字幕1, 字幕2], en=英語, fn=描く関数(c,t,d,m), end=最後の場面か)
python3 xxx.py voice   → 声だけ作る（読みを表示）
python3 xxx.py still s3 2.0 → 1枚だけ描く
python3 xxx.py         → 全部描いてつなぎ、1.5倍速で out/<SLUG>.mp4
"""
import sys, os, json, subprocess, math
sys.path.insert(0, "/home/claude/anim"); sys.path.insert(0, "/home/claude/church/v2")
import cairocffi as cairo
import R
from R import *  # 形の部品

W, H, FPS = R.W, R.H, R.FPS
SPEED = 1.5   # 足立さんの希望：アニメは1.5倍速がふつう
VOICE = "jf_nezumi"   # 足立さんが選んだ声（B：少し高め）
PITCH = 1.1           # 声の高さ（1.1倍）
SERIES = "聖書のお話"   # シリーズ名（聖書と今 などで上書き）
ENDQ = "次は、どのお話がいい？\nコメントで教えてね"
TALK = 1.1            # しゃべる速さ（12/26 足立さん「もっとテンポ良く」→ 0.88から1.1へ）


def caption_box(c, jp, en, t, marks):
    idx = 0 if (t < marks[0] + 0.15 or len(jp) == 1) else 1
    line = jp[idx]
    start = -0.25 if idx == 0 else marks[0] + 0.15
    a = ease((t - start) / 0.25)
    n = line.count("\n") + 1
    bh = 60 + n * 74 + 56
    y0 = 1330
    c.save(); rrect(c, 70, y0, W - 140, bh, 36); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); c.restore()
    text_c(c, line, W / 2, y0 + 88 + (1 - a) * 12, 56, INK, alpha=a)
    c.select_font_face(R.JP, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(28)
    ew = c.text_extents(en)[4]; es = 28 if ew < 880 else max(20, 28 * 880 / ew)
    text_c(c, en, W / 2, y0 + bh - 34, es, hexc("5C554C"), cairo.FONT_WEIGHT_NORMAL)


def header_pill(c, title):
    c.select_font_face(R.JP, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30)
    w = c.text_extents(title)[4] + 80
    rrect(c, W / 2 - w / 2, 200, w, 64, 32); c.set_source_rgba(*GREEN, 0.92); c.fill()
    text_c(c, title, W / 2, 245, 30, CREAM)


def endcard(c, t, d, big, src, start):
    a = ease((t - start) / 0.5)
    if a <= 0: return False
    c.set_source_rgba(*CREAM, 0.93 * a); c.paint()
    text_c(c, big, W / 2, 760, 84, GREEN, 'black', alpha=a)
    text_c(c, src, W / 2, 1010, 36, hexc("5C554C"), cairo.FONT_WEIGHT_NORMAL, alpha=a)
    c.save(); rrect(c, W / 2 - 240, 1110, 480, 90, 45); c.set_source_rgba(*GREEN, a); c.fill(); c.restore()
    text_c(c, "保存して、また見てね", W / 2, 1170, 36, CREAM, alpha=a)
    c.save(); c.translate(W / 2 - 150, 1320); c.set_source_rgba(*GREEN, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 20); c.line_to(0, -10); c.stroke()
    ellipse(c, -16, -16, 18, 10, hexc("BFD9A8"), 0, False, rot=0.3); ellipse(c, 16, -22, 18, 10, hexc("F3D36B"), 0, False, rot=-0.3)
    c.restore()
    text_c(c, "ひといき聖書", W / 2 + 20, 1336, 44, GREEN, 'black', alpha=a)
    text_c(c, ENDQ, W / 2, 1480, 34, hexc("5C554C"), cairo.FONT_WEIGHT_NORMAL, alpha=a)
    return a > 0.5


def make_voice(SCENES):
    os.environ["HITOIKI_VOICE"] = VOICE
    os.environ["HITOIKI_SPEED"] = str(TALK)
    import numpy as np, soundfile as sf, talk2
    info = {}
    for i, s in enumerate(SCENES):
        parts = []; sr = 24000; marks = []; t = 0.35
        parts.append(np.zeros(int(sr * 0.35), np.float32))
        for j, l in enumerate(s["voice"]):
            a, sr, ph = talk2.say(l); print(s["k"], ph)
            parts.append(a); t += len(a) / sr; marks.append(t)
            g = 0.3 if j < len(s["voice"]) - 1 else 0.0
            parts.append(np.zeros(int(sr * g), np.float32)); t += g
        tail = 2.6 if s.get("end") else 0.7
        parts.append(np.zeros(int(sr * tail), np.float32)); t += tail
        v = np.concatenate(parts); sf.write(f"{s['k']}.wav", v, sr)
        info[s["k"]] = {"dur": round(len(v) / sr, 3), "marks": [round(m, 3) for m in marks]}
    json.dump(info, open("timing.json", "w"), indent=1)
    print("合計", round(sum(x["dur"] for x in info.values()) / SPEED, 1), "秒（1.5倍速）")


def pop(t, t0=0.0, dur=0.28):
    """ぽんっと出る大きさ（1.25→1.0）"""
    k = ease((t - t0) / dur)
    return lerp(1.25, 1.0, k), k


def hook_banner(c, text, t):
    sc, k = pop(t, 0.0, 0.25)
    c.select_font_face(R.JP + " Black", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(58)
    lines = text.split("\n"); w = max(c.text_extents(l)[4] for l in lines) + 90; h = len(lines) * 78 + 44
    c.save(); c.translate(W / 2, 330 + h / 2); c.scale(sc, sc); c.rotate(-0.02)
    rrect(c, -w / 2, -h / 2, w, h, 26); c.set_source_rgb(*hexc("F3D36B")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()
    c.save(); c.translate(W / 2, 330 + h / 2); c.scale(sc, sc); c.rotate(-0.02); c.translate(-W / 2, -(330 + h / 2))
    text_c(c, text, W / 2, 330 + 22 + 58, 58, INK, 'black')
    c.restore()


def vignette(c):
    g = cairo.RadialGradient(W / 2, H * 0.42, H * 0.3, W / 2, H * 0.42, H * 0.8)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.1, 0.08, 0.05, 0.22)
    c.set_source(g); c.paint()


def progress(c, p):
    rrect(c, 90, 168, W - 180, 10, 5); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    if p > 0.01:
        rrect(c, 90, 168, (W - 180) * min(1, p), 10, 5); c.set_source_rgb(*hexc("E3A04B")); c.fill()


def draw(s, t, d, m, surf, TITLE, END, prog=None, hook=None):
    c = cairo.Context(surf); c.set_line_join(cairo.LINE_JOIN_ROUND)
    z = 1.0 + 0.05 * (t / d)
    c.save(); c.translate(W / 2, H * 0.45); c.scale(z, z); c.translate(-W / 2, -H * 0.45)
    s["fn"](c, t, d, m)
    c.restore()
    vignette(c)
    covered = False
    if s.get("end"):
        covered = endcard(c, t, d, END[0], END[1], d - 2.2)
    if not covered:
        header_pill(c, TITLE)
        caption_box(c, s["cap"], s["en"], t, m)
        if prog is not None: progress(c, prog)
        if hook and s.get("first") and t < m[0] + 0.2:
            hook_banner(c, hook, t)
    first = s.get("first")
    fi = 0 if first else 1 - ease(t / 0.22)
    fo = 0 if s.get("end") else ease((t - (d - 0.18)) / 0.18)
    a = max(fi, fo)
    if a > 0:
        c.set_source_rgba(*CREAM, a); c.paint()


def render_scene(s, T, TITLE, END, off=0.0, total=None, hook=None):
    k = s["k"]; d = T[k]["dur"]; m = T[k]["marks"]; n = int(round(d * FPS))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    tmp = f"seg/{k}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n):
        draw(s, i / FPS, d, m, surf, TITLE, END, (off + i / FPS) / total if total else None, hook); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, f"seg/{k}.mp4")


def run(SLUG, TITLE, SCENES, END, HOOK=None, NO=None):
    if NO: TITLE = f"{SERIES} #{NO}｜{TITLE}"
    SCENES[0]["first"] = True; SCENES[-1]["end"] = True
    os.makedirs("seg", exist_ok=True); os.makedirs("still", exist_ok=True)
    arg = sys.argv[1:]
    if arg and arg[0] == "voice":
        make_voice(SCENES); return
    if not os.path.exists("timing.json"): make_voice(SCENES)
    T = json.load(open("timing.json"))
    if arg and arg[0] == "still":
        for i in range(1, len(arg), 2):
            k, t = arg[i], float(arg[i + 1]); s = next(x for x in SCENES if x["k"] == k)
            off = sum(T[x["k"]]["dur"] for x in SCENES[:SCENES.index(s)]); total = sum(T[x["k"]]["dur"] for x in SCENES)
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); draw(s, t, T[k]["dur"], T[k]["marks"], surf, TITLE, END, (off + t) / total, HOOK)
            surf.write_to_png(f"still/{k}_{t}.png")
        print("ok"); return
    total = sum(T[x["k"]]["dur"] for x in SCENES); off = 0.0
    for s in SCENES:
        if not (arg and s["k"] not in arg):
            render_scene(s, T, TITLE, END, off, total, HOOK); print(s["k"], flush=True)
        off += T[s["k"]]["dur"]
    with open("list.txt", "w") as f:
        for s in SCENES: f.write(f"file 'seg/{s['k']}.mp4'\n")
    with open("alist.txt", "w") as f:
        for s in SCENES: f.write(f"file '{s['k']}.wav'\n")
    sh = lambda x: subprocess.run(x, shell=True, check=True)
    sh("ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video.mp4")
    sh("ffmpeg -y -loglevel error -f concat -safe 0 -i alist.txt -c copy voice.wav")
    D = float(subprocess.check_output("ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4", shell=True))
    sh(f"ffmpeg -y -loglevel error -i video.mp4 -i voice.wav -f lavfi -i \"aevalsrc='0.018*(sin(2*PI*130.81*t)+0.8*sin(2*PI*261.63*t)+0.6*sin(2*PI*329.63*t))':s=48000:d={D}\" "
       f"-filter_complex \"[1]aresample=48000,volume=1.6[vo];[2]afade=t=in:d=1,afade=t=out:st={D-1.5}:d=1.5,lowpass=f=1500[bg];[vo][bg]amix=inputs=2:normalize=0[a]\" "
       f"-map 0:v -map \"[a]\" -c:v copy -c:a aac -b:a 160k -t {D} full.mp4")
    os.makedirs("out", exist_ok=True)
    sh(f"ffmpeg -y -loglevel error -i full.mp4 -filter_complex \"[0:v]setpts=PTS/{SPEED},fps=30[v];[0:a]asetrate=48000*{PITCH},aresample=48000,atempo={SPEED/PITCH:.6f}[a]\" -map \"[v]\" -map \"[a]\" "
       f"-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart out/{SLUG}.tmp.mp4")
    os.replace(f"out/{SLUG}.tmp.mp4", f"out/{SLUG}.mp4")
    print("できた", SLUG, round(D / SPEED, 1), "秒")


# ---------- 追加の部品 ----------
def staff(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*INK); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(0, 0); c.line_to(0, -230); c.curve_to(0, -270, 40, -270, 40, -240); c.stroke_preserve()
    c.set_source_rgb(*HULL); c.set_line_width(8); c.stroke(); c.restore()


def pig(c, x, y, s, t, walk=False):
    c.save(); c.translate(x, y - (abs(math.sin(t * 8)) * 4 if walk else 0)); c.scale(s, s)
    col = hexc("F2B6B0")
    legs(c, [-30, -10, 14, 32], 0, t if walk else 0, col, 28)
    ellipse(c, 0, -38, 52, 34, col, 5)
    circle(c, 50, -50, 28, col, 5)
    ellipse(c, 70, -46, 12, 10, hexc("E89A93"), 4)
    circle(c, 67, -46, 2.5, INK, 0, False); circle(c, 73, -46, 2.5, INK, 0, False)
    c.new_path(); c.move_to(40, -76); c.line_to(48, -92); c.line_to(56, -76); c.close_path(); stroke_fill(c, col, 4)
    eye(c, 50, -58, 3.5)
    c.restore()


def house(c, x, y, s=1.0, wall=CAB, roof=hexc("D9765F"), light=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -150, 220, 150, 10); stroke_fill(c, wall, 7)
    c.new_path(); c.move_to(-135, -140); c.line_to(0, -250); c.line_to(135, -140); c.close_path(); stroke_fill(c, roof, 7)
    rrect(c, -30, -90, 60, 90, 10); stroke_fill(c, HULL2, 6)
    rrect(c, 50, -120, 40, 40, 6); stroke_fill(c, hexc("F3D36B") if light else hexc("DCEBEF"), 5)
    c.restore()


def coin(c, x, y, r=16):
    circle(c, x, y, r, hexc("F3D36B"), 4); circle(c, x, y, r * 0.55, hexc("E3B54B"), 0, False)


def stars(c, t, n=40, seed=5):
    import random
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 900); tw = 0.5 + 0.5 * math.sin(t * 3 + i)
        c.set_source_rgba(1, 0.95, 0.7, 0.4 + 0.6 * tw); c.new_path(); c.arc(x, y, rnd.uniform(2, 5), 0, 2 * math.pi); c.fill()


def moon(c, x, y, r, bg):
    circle(c, x, y, r, hexc("F6E7A8"), 0, False); circle(c, x + r * 0.45, y - r * 0.25, r * 0.9, bg, 0, False)


def bush(c, x, y, s=1.0, col=hexc("8DB255")):
    for dx, dy, r in [(-40, 0, 40), (0, -20, 50), (45, 0, 40)]:
        circle(c, x + dx * s, y + dy * s, r * s, col, 5)


def hills(c, y, col=hexc("BFD9A8"), col2=hexc("A9CC8F")):
    c.new_path(); c.move_to(0, y); c.curve_to(250, y - 120, 450, y - 120, 640, y - 10); c.curve_to(800, y - 90, 950, y - 90, W, y - 20); c.line_to(W, H); c.line_to(0, H); c.close_path()
    c.set_source_rgb(*col2); c.fill()
    ground(c, y + 40, col)


def heart(c, x, y, s, col=PINK, alpha=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(0, 30); c.curve_to(-60, -10, -40, -60, 0, -32); c.curve_to(40, -60, 60, -10, 0, 30); c.close_path()
    c.set_source_rgba(*col, alpha); c.fill(); c.restore()


def sparkle(c, x, y, r, t, i=0, col=(1, 0.86, 0.45)):
    c.save(); c.translate(x, y); c.rotate(t * 0.8 + i); c.set_source_rgba(*col, 0.85)
    c.new_path(); c.move_to(0, -r); c.line_to(r * 0.28, -r * 0.28); c.line_to(r, 0); c.line_to(r * 0.28, r * 0.28); c.line_to(0, r)
    c.line_to(-r * 0.28, r * 0.28); c.line_to(-r, 0); c.line_to(-r * 0.28, -r * 0.28); c.close_path(); c.fill(); c.restore()


def speech(c, x, y, txt, size=46, alpha=1.0):
    c.select_font_face(R.JP, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    lines = txt.split("\n"); w = max(c.text_extents(l)[4] for l in lines) + 70; h = len(lines) * size * 1.35 + 44
    c.save(); rrect(c, x - w / 2, y - h, w, h, 30); c.set_source_rgba(1, 1, 1, 0.95 * alpha); c.fill_preserve()
    c.set_source_rgba(*INK, alpha); c.set_line_width(4); c.stroke()
    c.new_path(); c.move_to(x - 20, y - 2); c.line_to(x, y + 28); c.line_to(x + 20, y - 2); c.close_path(); c.set_source_rgba(1, 1, 1, 0.95 * alpha); c.fill(); c.restore()
    text_c(c, txt, x, y - h + 22 + size, size, INK, alpha=alpha)


# ---------- 追加の部品（第2弾） ----------
def stripes(cols, x0=-48, x1=48):
    g = cairo.LinearGradient(x0, 0, x1, 0); n = len(cols)
    for i, h in enumerate(cols):
        g.add_color_stop_rgb(i / n, *hexc(h)); g.add_color_stop_rgb((i + 1) / n - 0.001, *hexc(h))
    return g


def crown(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); c.move_to(-34, 0); c.line_to(-34, -30); c.line_to(-17, -14); c.line_to(0, -36); c.line_to(17, -14); c.line_to(34, -30); c.line_to(34, 0); c.close_path()
    stroke_fill(c, hexc("F3C75F"), 4); circle(c, 0, -10, 5, hexc("E98C82"), 0, False); c.restore()


def wall(c, x, y, w, h, col=hexc("D9C29A"), fall=0.0, seed=1):
    import random
    rnd = random.Random(seed)
    bw, bh = 70, 36
    for r in range(int(h // bh)):
        for k in range(int(w // bw) + 1):
            bx = x + k * bw - (bw / 2 if r % 2 else 0); by = y - (r + 1) * bh
            if bx < x - bw / 2 or bx > x + w: continue
            dy = fall * rnd.uniform(200, 600) * (r + 1) / (h / bh); dx = fall * rnd.uniform(-120, 120); rot = fall * rnd.uniform(-1, 1)
            c.save(); c.translate(bx + bw / 2 + dx, by + bh / 2 + dy); c.rotate(rot)
            rrect(c, -bw / 2 + 2, -bh / 2 + 2, bw - 4, bh - 4, 5); stroke_fill(c, col, 3); c.restore()


def tower(c, x, y, tiers, prog=1.0):
    shown = tiers * prog
    for i in range(int(math.ceil(shown))):
        w = 420 - i * 46; h = 90
        a = min(1, shown - i)
        c.save(); c.push_group()
        rrect(c, x - w / 2, y - (i + 1) * h, w, h, 6); stroke_fill(c, hexc("D9A35F"), 5)
        c.set_source_rgb(*hexc("B07443")); c.set_line_width(3)
        for k in range(1, 4):
            c.new_path(); c.move_to(x - w / 2 + 8, y - i * h - k * h / 4); c.line_to(x + w / 2 - 8, y - i * h - k * h / 4); c.stroke()
        rrect(c, x - 16, y - i * h - 60, 32, 46, 14); stroke_fill(c, hexc("6B4A33"), 4)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def horn(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.move_to(0, 0); c.curve_to(30, -10, 70, -30, 90, -70); c.line_to(110, -60); c.curve_to(90, -10, 40, 14, 0, 12); c.close_path()
    stroke_fill(c, hexc("E8D4AE"), 4); c.restore()


def wheat(c, x, y, h, t, i=0):
    sw = math.sin(t * 1.5 + i) * 6
    c.set_source_rgb(*hexc("C9A04B")); c.set_line_width(4); c.new_path(); c.move_to(x, y); c.curve_to(x, y - h * 0.5, x + sw, y - h * 0.8, x + sw, y - h); c.stroke()
    for k in range(5):
        ellipse(c, x + sw - 6, y - h + 8 + k * 12, 6, 9, hexc("E3B54B"), 0, False, rot=0.4)
        ellipse(c, x + sw + 6, y - h + 8 + k * 12, 6, 9, hexc("E3B54B"), 0, False, rot=-0.4)


def donkey(c, x, y, s, t, walk=False, rider=False):
    c.save(); c.translate(x, y - (abs(math.sin(t * 7)) * 4 if walk else 0)); c.scale(s, s)
    col = hexc("A9A3A0")
    legs(c, [-38, -14, 16, 40], 0, t if walk else 0, col, 46)
    ellipse(c, 0, -60, 62, 34, col, 5)
    c.new_path(); c.move_to(42, -78); c.line_to(70, -130); c.line_to(96, -118); c.line_to(66, -64); c.close_path(); stroke_fill(c, col, 5)
    ellipse(c, 100, -124, 30, 20, col, 5, rot=0.4)
    for ex in (78, 90): ellipse(c, ex, -158, 7, 20, col, 4, rot=-0.2)
    eye(c, 102, -130, 3.5)
    c.restore()


def pyramid(c, x, y, s=1.0):
    c.new_path(); c.move_to(x - 160 * s, y); c.line_to(x, y - 170 * s); c.line_to(x + 160 * s, y); c.close_path(); stroke_fill(c, hexc("E3C78F"), 5)
    c.new_path(); c.move_to(x, y - 170 * s); c.line_to(x + 40 * s, y); c.set_source_rgba(0, 0, 0, 0.08); c.line_to(x + 160 * s, y); c.close_path(); c.fill()


def palm(c, x, y, s=1.0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*hexc("9C7A55")); c.set_line_width(16); c.new_path(); c.move_to(0, 0); c.curve_to(6, -80, -4, -160, 10, -230); c.stroke()
    for a in range(5):
        ang = -math.pi / 2 + (a - 2) * 0.6 + math.sin(t + a) * 0.05
        c.save(); c.translate(10, -230); c.rotate(ang)
        c.new_path(); c.move_to(0, 0); c.curve_to(40, -20, 90, -10, 120, 30); c.curve_to(80, 0, 40, 6, 0, 0); c.close_path(); stroke_fill(c, hexc("7FAF6A"), 4)
        c.restore()
    c.restore()


def small_fish(c, x, y, s, col, t=0, flip=False):
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    c.new_path(); c.move_to(-30, 0); c.line_to(-50, -16); c.line_to(-50, 16); c.close_path(); stroke_fill(c, col, 3)
    ellipse(c, 0, 0, 34, 20, col, 3); circle(c, 16, -4, 3.5, INK, 0, False); c.restore()


def lamp(c, x, y, s=1.0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = cairo.RadialGradient(0, -40, 4, 0, -40, 160); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.5); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    c.set_source(g); c.arc(0, -40, 160, 0, 2 * math.pi); c.fill()
    ellipse(c, 0, 0, 40, 16, hexc("C98B5A"), 4)
    fl = 1 + math.sin(t * 10) * 0.08
    c.save(); c.translate(26, -10); c.scale(1, fl); c.new_path(); c.move_to(0, 0); c.curve_to(-12, -14, -4, -30, 0, -40); c.curve_to(4, -30, 12, -14, 0, 0); c.restore()
    c.set_source_rgb(*hexc("F2A65A")); c.fill(); c.restore()


def lying(c, x, y, s, robe, t=0, hair=None, bandage=False):
    c.save(); c.translate(x, y); c.rotate(-math.pi / 2); person(c, 0, 0, s, robe, t=t, hair=hair, sad=not bandage); c.restore()
    if bandage:
        c.save(); c.translate(x, y); c.rotate(-math.pi / 2)
        c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(10 * s); c.new_path(); c.arc(0, -160 * s, 46 * s, 1.1 * math.pi, 1.9 * math.pi); c.stroke(); c.restore()


def glow(c, x, y, r, col=(1, 0.92, 0.6), a=0.5):
    g = cairo.RadialGradient(x, y, 4, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def title_pop(c, t, small, big, y1=700, y2=830, col=GREEN, scol=INK):
    sc, k = pop(t, 0.0, 0.3)
    c.save(); c.translate(W / 2, y2); c.scale(sc, sc); c.translate(-W / 2, -y2)
    if scol == INK:
        rrect(c, 90, (y1 - 90) if small else (y2 - 130), W - 180, (y2 + 50) - ((y1 - 90) if small else (y2 - 130)), 40); c.set_source_rgba(1, 1, 1, 0.72); c.fill()
    if small: text_c(c, small, W / 2, y1, 66, scol)
    text_c(c, big, W / 2, y2, 118, col, 'black')
    c.restore()
