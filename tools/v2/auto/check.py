"""ひといき聖書 品質チェック（投稿前に必ず通す）
使い方:
  python3 auto/check.py caption キャプション.txt
  python3 auto/check.py images out/x_1.jpg out/x_2.jpg ...
  python3 auto/check.py video vout/h21.mp4
1つでも NG があれば終了コード1。NG のものは投稿しない。
"""
import sys, os, json, re, subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
BANK = json.load(open(os.path.join(BASE, "verse_bank.json")))["verses"]
SRCS = [v["src"] for v in BANK]

# 使わないことば（取りちがえ・誤解を防ぐ）
FORBID = ["エホバ", "ヱホバ", "ホバ", "Jehovah", "JEHOVAH"]
# 教会名・場所・個人がわかる情報は出さない
PRIVATE = ["枚方", "渚東", "大阪府", "教会の住所", "牧師の名前"]
# 不安をあおる・勧誘っぽい表現は使わない
PUSHY = ["入信", "救われないと", "地獄に", "今すぐ教会へ", "献金", "DMください", "LINE追加"]


def ng(msg):
    print("NG:", msg)
    return 1


def caption(path):
    t = open(path, encoding="utf-8").read()
    bad = 0
    tags = re.findall(r"#\S+", t)
    if len(tags) > 5: bad += ng(f"ハッシュタグ {len(tags)}個（5個まで）")
    if not t.rstrip().split("\n")[-1].startswith("#"): bad += ng("最後の行がハッシュタグじゃない")
    if len(t) > 2200: bad += ng(f"文字数 {len(t)}（2200まで）")
    for w in FORBID + PRIVATE + PUSHY:
        if w in t: bad += ng(f"使わないことば「{w}」")
    if "🌿 In English" not in t: bad += ng("英語ブロックがない")
    # 文語訳の引用は、聖句バンクの出典だけ
    for m in re.findall(r"（([^（）]*?)・文語訳）", t):
        if m.strip() not in SRCS: bad += ng(f"聖句バンクにない出典「{m}」→ 使わない（足立さんの確認が必要）")
    if "AI" in t and "AI音声" not in t: pass
    print("caption OK" if not bad else f"caption NG x{bad}")
    return bad


def images(paths):
    from PIL import Image
    bad = 0
    for p in paths:
        im = Image.open(p).convert("L")
        if im.size != (1080, 1350): bad += ng(f"{p} サイズ {im.size}")
        w, h = im.size
        # 端ぎりぎりに文字がかかっていないか（背景とちがう濃さが端12pxにあるか）
        px = im.load()
        bg = px[2, h // 2]
        edge = 0
        for y in range(0, h, 3):
            for x in list(range(4, 14)) + list(range(w - 14, w - 4)):
                if abs(px[x, y] - bg) > 90: edge += 1
        if edge > 40: bad += ng(f"{p} 文字が端にかかっているかも（{edge}）")
    print("images OK" if not bad else f"images NG x{bad}")
    return bad


def video(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,codec_name",
                        "-of", "json", p], capture_output=True, text=True)
    j = json.loads(r.stdout)
    bad = 0
    d = float(j["format"]["duration"])
    v = [s for s in j["streams"] if s.get("width")][0]
    if not (3 <= d <= 90): bad += ng(f"長さ {d}秒")
    if (v["width"], v["height"]) != (1080, 1920): bad += ng(f"サイズ {v['width']}x{v['height']}")
    if v["codec_name"] != "h264": bad += ng("h264じゃない")
    print("video OK" if not bad else f"video NG x{bad}")
    return bad


if __name__ == "__main__":
    mode, args = sys.argv[1], sys.argv[2:]
    n = caption(args[0]) if mode == "caption" else images(args) if mode == "images" else video(args[0])
    sys.exit(1 if n else 0)
