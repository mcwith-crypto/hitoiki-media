"""しゃべるリール v2: 8秒動画と同じ絵に、AIのやさしい声をのせる（約15〜20秒）
声で読むのは「ひとこと」「やさしく言うと」「メッセージ」だけ。文語訳は画面に出すだけで読まない（読みまちがい防止）。
使い方: python3 talk2.py h11 h12 ...   → vout/t_h11.mp4
声のモデル: ~/tts/kokoro-v1.0.onnx, voices-v1.0.bin（kokoro-onnx + misaki[ja]）
"""
import json, sys, os, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loop3 as L3

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = L3.OUT
TTS = os.environ.get("HITOIKI_TTS", "/home/claude/tts")
VOICE = os.environ.get("HITOIKI_VOICE", "jf_alpha")
_k = _g = None


def say(text):
    global _k, _g
    if _k is None:
        from kokoro_onnx import Kokoro
        from misaki import ja
        _k = Kokoro(f"{TTS}/kokoro-v1.0.onnx", f"{TTS}/voices-v1.0.bin"); _g = ja.JAG2P()
    r = _g(text); ph = r if isinstance(r, str) else r[0]
    a, sr = _k.create(ph, voice=VOICE, speed=float(os.environ.get("HITOIKI_SPEED", "0.88")), lang="ja", is_phonemes=True)
    return np.asarray(a, dtype=np.float32), sr, ph


def build(x):
    k = x["k"]; T = L3.theme(k)
    a_png, b_png = f"{OUT}/{k}_a.png", f"{OUT}/{k}_b.png"
    L3.frame_a(x, T).save(a_png); L3.frame_b(x, T).save(b_png)
    lines = [x["hook"].replace("\n", ""), "聖書には、こんなことばがあります。",
             L3.PARA[x["src"]].replace("\n", ""), x["para"].replace("\n", "")]
    parts, sr, log = [], 24000, []
    gaps = [0.5, 0.35, 0.55, 0.0]
    lead = 0.4
    parts.append(np.zeros(int(sr * lead), np.float32))
    t = lead; marks = []
    for s, g in zip(lines, gaps):
        a, sr, ph = say(s); log.append(ph)
        parts.append(a); t += len(a) / sr; marks.append(t)
        parts.append(np.zeros(int(sr * g), np.float32)); t += g
    tail = 1.8
    parts.append(np.zeros(int(sr * tail), np.float32))
    voice = np.concatenate(parts); dur = len(voice) / sr
    wav = f"{OUT}/t_{k}.wav"; sf.write(wav, voice, sr)
    cut = marks[0] + 0.25          # 1つ目の声が終わったら2枚目へ
    cmd = (f"ffmpeg -y -loglevel error -loop 1 -t {cut + 0.5:.2f} -r 30 -i {a_png} -loop 1 -t {dur - cut + 0.5:.2f} -r 30 -i {b_png} "
           f"-i {wav} -f lavfi -i \"aevalsrc='0.018*(sin(2*PI*130.81*t)+0.8*sin(2*PI*261.63*t)+0.6*sin(2*PI*329.63*t))':s=48000:d={dur:.2f}\" "
           f"-filter_complex \"[0][1]xfade=transition=fade:duration=0.5:offset={cut:.2f},format=yuv420p[v];"
           f"[2]aresample=48000,volume=1.6[vo];[3]afade=t=in:d=0.8,afade=t=out:st={dur - 1.2:.2f}:d=1.2,lowpass=f=1500[bg];[vo][bg]amix=inputs=2:normalize=0[a]\" "
           f"-map \"[v]\" -map \"[a]\" -c:v libx264 -preset veryfast -crf 20 -r 30 -c:a aac -b:a 160k -t {dur:.2f} -movflags +faststart {OUT}/t_{k}.mp4")
    subprocess.run(cmd, shell=True, check=True)
    return dur, log


if __name__ == "__main__":
    LL = json.load(open(os.path.join(BASE, "loops_all.json")))
    want = sys.argv[1:]
    for x in LL:
        if want and x["k"] not in want: continue
        d, log = build(x)
        print(x["k"], round(d, 1), "秒")
        for p in log: print("   ", p)
