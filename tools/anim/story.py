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
TALK = 1.1            # しゃべる速さ（12/26 足立さん「もっとテンポ良く」→ 0.88から1.1へ）


def caption_box(c, jp, en, t, marks):
    idx = 0 if t < marks[0] + 0.15 else 1
    line = jp[idx]
    start = 0.35 if idx == 0 else marks[0] + 0.15
    a = ease((t - start) / 0.25)
    n = line.count("\n") + 1
    bh = 60 + n * 74 + 56
    y0 = 1330
    c.save(); rrect(c, 70, y0, W - 140, bh, 36); c.set_source_rgba(1, 1, 1, 0.9); c.fill(); c.restore()
    text_c(c, line, W / 2, y0 + 88 + (1 - a) * 12, 56, INK, alpha=a)
    text_c(c, en, W / 2, y0 + bh - 34, 28, hexc("5C554C"), cairo.FONT_WEIGHT_NORMAL)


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


def draw(s, t, d, m, surf, TITLE, END):
    c = cairo.Context(surf); c.set_line_join(cairo.LINE_JOIN_ROUND)
    z = 1.0 + 0.035 * (t / d)
    c.save(); c.translate(W / 2, H * 0.45); c.scale(z, z); c.translate(-W / 2, -H * 0.45)
    s["fn"](c, t, d, m)
    c.restore()
    covered = False
    if s.get("end"):
        covered = endcard(c, t, d, END[0], END[1], d - 2.2)
    if not covered:
        header_pill(c, TITLE)
        caption_box(c, s["cap"], s["en"], t, m)
    first = s is not None and s.get("first")
    fi = 0 if first else 1 - ease(t / 0.35)
    fo = 0 if s.get("end") else ease((t - (d - 0.3)) / 0.3)
    a = max(fi, fo)
    if a > 0:
        c.set_source_rgba(*CREAM, a); c.paint()


def render_scene(s, T, TITLE, END):
    k = s["k"]; d = T[k]["dur"]; m = T[k]["marks"]; n = int(round(d * FPS))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    tmp = f"seg/{k}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(n):
        draw(s, i / FPS, d, m, surf, TITLE, END); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, f"seg/{k}.mp4")


def run(SLUG, TITLE, SCENES, END):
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
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); draw(s, t, T[k]["dur"], T[k]["marks"], surf, TITLE, END)
            surf.write_to_png(f"still/{k}_{t}.png")
        print("ok"); return
    for s in SCENES:
        if arg and s["k"] not in arg: continue
        render_scene(s, T, TITLE, END); print(s["k"], flush=True)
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
