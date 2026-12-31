import sys, numpy as np, torch
from PIL import Image
from transformers import pipeline
p = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device="cpu")
for f in sys.argv[1:]:
    im = Image.open(f).convert("RGB")
    d = np.asarray(p(im)["predicted_depth"]).astype(np.float32) if False else None
    out = p(im)["depth"]  # PIL, bright = near
    out = out.resize(im.size, Image.BICUBIC)
    out.save(f.rsplit(".",1)[0] + "_depth.png"); print(f, im.size)
