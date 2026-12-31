import sys, json
from PIL import Image, ImageDraw
boxes = json.loads(sys.argv[2]); out = sys.argv[1]
ims = []
for name, box in boxes.items():
    im = Image.open("art/"+name+".jpg").convert("RGB"); w, h = im.size
    im = im.crop((int(w*box[0]), int(h*box[1]), int(w*box[2]), int(h*box[3])))
    im.thumbnail((760, 600)); d = ImageDraw.Draw(im)
    for k in range(1, 10):
        x = im.width*k/10; d.line((x, 0, x, im.height), fill=(255, 0, 0)); d.text((x+2, 2), str(k/10), fill=(255, 0, 0))
        y = im.height*k/10; d.line((0, y, im.width, y), fill=(0, 160, 255)); d.text((2, y+2), str(k/10), fill=(0, 160, 255))
    d.text((5, im.height-14), name, fill=(255, 255, 0)); ims.append(im)
W = 2*770; H = sum(max(a.height for a in ims[i:i+2])+10 for i in range(0, len(ims), 2))
S = Image.new("RGB", (W, H), "white"); y = 0
for i in range(0, len(ims), 2):
    for j, im in enumerate(ims[i:i+2]): S.paste(im, (j*770, y))
    y += max(a.height for a in ims[i:i+2]) + 10
S.save(out)
