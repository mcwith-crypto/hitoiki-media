import numpy as np, subprocess, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def grade(path, crop_bottom=0.12, box=None, color=False):
    box = box or (0.01, 0.01, 0.99, 1-crop_bottom)
    im = Image.open(path).convert("RGB")
    w, h = im.size
    im = im.crop((int(w*box[0]), int(h*box[1]), int(w*box[2]), int(h*box[3])))
    if color:
        c = np.asarray(im).astype(np.float32)/255
        c = np.clip((c-0.03)/0.92, 0, 1)
        lum = c.mean(2, keepdims=True)
        c = lum + (c-lum)*0.85                                   # a little less saturation
        c = c*np.array([1.06, 1.0, 0.88], np.float32)            # warm
        c = np.clip(c, 0, 1)**0.95
        return c*255
    im = im.convert("L")
    a = np.asarray(im).astype(np.float32) / 255
    a = np.clip((a - 0.08) / 0.85, 0, 1) ** 0.9          # contrast
    lo = np.array([18, 12, 8], np.float32); mid = np.array([120, 82, 48], np.float32); hi = np.array([250, 226, 180], np.float32)
    t = a[..., None]
    rgb = np.where(t < 0.5, lo + (mid - lo) * (t / 0.5), mid + (hi - mid) * ((t - 0.5) / 0.5))
    return rgb  # float HxWx3

def vignette():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W/2) / (W*0.62))**2 + ((y - H*0.45) / (H*0.62))**2)
    return np.clip(1 - 0.75 * np.clip(d - 0.35, 0, 1)**1.4, 0, 1)[..., None]

def glow(cx, cy, r):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((x-cx)**2 + (y-cy)**2) / r
    return np.clip(1 - d, 0, 1)[..., None]**2

VIG = vignette()
GRAIN = [np.random.default_rng(i).normal(0, 4, (H//2, W//2)).astype(np.float32) for i in range(8)]
rng = random.Random(3)
DUST = [[rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), rng.uniform(-0.4, 0.4), rng.uniform(-1.2, -0.3), rng.uniform(0, 6.28)] for _ in range(70)]

def ease(t): return t*t*(3-2*t)

def shot(src, n, cam0, cam1, light):
    """cam = (cx, cy, window_height) in source-fraction units"""
    h, w, _ = src.shape
    img = Image.fromarray(src.astype(np.uint8))
    def get(f):
        t = ease(f/(n-1))
        cx = cam0[0] + (cam1[0]-cam0[0])*t; cy = cam0[1] + (cam1[1]-cam0[1])*t; wh = cam0[2] + (cam1[2]-cam0[2])*t
        ch = wh*h; cw = ch*W/H
        x0 = min(max(cx*w - cw/2, 0), w-cw); y0 = min(max(cy*h - ch/2, 0), h-ch)
        fr = np.asarray(img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0+cw, y0+ch))).astype(np.float32)
        return fr
    return get

def post(fr, f, light, flick=True):
    lx, ly, lr, li = light
    g = glow(lx, ly, lr)
    k = 1 + (0.03*math.sin(f*0.37) + 0.02*math.sin(f*1.3) if flick else 0)
    fr = fr * (0.82 + 0.0) + np.array([255, 196, 120], np.float32) * g * li * k
    fr = fr * VIG
    gr = np.repeat(np.repeat(GRAIN[(f // 2) % 8], 2, 0), 2, 1)[..., None]
    fr = np.clip(fr + gr, 0, 255).astype(np.uint8)
    im = Image.fromarray(fr)
    d = ImageDraw.Draw(im, "RGBA")
    for p in DUST:
        x = (p[0] + p[3]*f + 8*math.sin(f*0.03+p[5])) % W; y = (p[1] + p[4]*f) % H
        al = int(90 + 70*math.sin(f*0.08+p[5]))
        d.ellipse((x-p[2], y-p[2], x+p[2], y+p[2]), fill=(255, 225, 170, max(al, 0)))
    # letterbox bars
    d.rectangle((0, 0, W, 110), fill=(0, 0, 0, 255)); d.rectangle((0, H-110, W, H), fill=(0, 0, 0, 255))
    return im

def text(im, lines, alpha, y=1430, size=62, sub=None, en=None):
    if alpha <= 0: return im
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    fnt = ImageFont.truetype(SERIF, size, index=0)
    while size > 40 and max(d.textlength(ln, font=fnt) for ln in lines) > W - 70:   # 横にはみ出す行は字を小さく
        size -= 2; fnt = ImageFont.truetype(SERIF, size, index=0)
    yy = y
    for ln in lines:
        tw = d.textlength(ln, font=fnt)
        d.text(((W-tw)/2, yy), ln, font=fnt, fill=(255, 244, 222, int(255*alpha)), stroke_width=3, stroke_fill=(10, 6, 3, int(200*alpha)))
        yy += int(size*1.5)
    if sub:
        f2 = ImageFont.truetype(SERIF, 34, index=0); tw = d.textlength(sub, font=f2)
        d.text(((W-tw)/2, yy+18), sub, font=f2, fill=(232, 200, 140, int(230*alpha)))
    if en:
        import textwrap
        f3 = ImageFont.truetype(SERIF, 38, index=0); yy += 6
        for ln in textwrap.wrap(en, 40):
            tw = d.textlength(ln, font=f3)
            d.text(((W-tw)/2, yy), ln, font=f3, fill=(240, 218, 176, int(245*alpha)), stroke_width=3, stroke_fill=(10, 6, 3, int(215*alpha)))
            yy += 50
    sh = lay.filter(ImageFilter.GaussianBlur(10)); sh2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh2.putalpha(sh.getchannel("A").point(lambda v: int(v*0.7)))
    im = im.convert("RGBA"); im.alpha_composite(sh2); im.alpha_composite(lay)
    return im.convert("RGB")

import cv2
def load_depth(path, crop_bottom=0.12, box=None):
    box = box or (0.01, 0.01, 0.99, 1-crop_bottom)
    d = Image.open(path).convert("L"); w, h = d.size
    d = d.crop((int(w*box[0]), int(h*box[1]), int(w*box[2]), int(h*box[3])))
    a = np.asarray(d).astype(np.float32)/255
    a = cv2.GaussianBlur(a, (0, 0), 6)
    a = cv2.dilate(a, np.ones((9, 9), np.uint8))   # near objects grow a bit -> less tearing at edges
    a = cv2.GaussianBlur(a, (0, 0), 10)
    return (a - a.min())/(a.max()-a.min()+1e-6)

def shot3d(src, dep, n, cam0, cam1, px=0.05, py=0.0, zoom=0.10):
    """2.5D: near things move more than far things"""
    h, w, _ = src.shape
    S = src.astype(np.float32)
    uu, vv = np.meshgrid(np.arange(W, dtype=np.float32)/W, np.arange(H, dtype=np.float32)/H)
    def get(f):
        t = ease(f/(n-1))
        cx = cam0[0] + (cam1[0]-cam0[0])*t; cy = cam0[1] + (cam1[1]-cam0[1])*t; wh = cam0[2] + (cam1[2]-cam0[2])*t
        ch = wh*h; cw = ch*W/H
        x0 = min(max(cx*w - cw/2, 0), w-cw); y0 = min(max(cy*h - ch/2, 0), h-ch)
        sx = x0 + uu*cw; sy = y0 + vv*ch
        dd = cv2.remap(dep, sx, sy, cv2.INTER_LINEAR)
        k = t - 0.5
        m = 1 - zoom*t*(dd - 0.3)
        mx = x0 + cw/2; my = y0 + ch/2
        sx2 = mx + (sx - mx)*m - k*px*cw*(dd - 0.4)
        sy2 = my + (sy - my)*m - k*py*ch*(dd - 0.4)
        return cv2.remap(S, sx2, sy2, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return get
