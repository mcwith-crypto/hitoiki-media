import json,sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1350
serif="/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"; sans="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"; sansb="/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
F=lambda p,s: ImageFont.truetype(p,s,index=0)
BG=(236,242,236); CARD=(255,253,248); BROWN=(91,70,54); GREEN=(94,125,90); G2=(127,161,118); LIGHT=(138,122,106); PALE=(232,240,228); DG=(60,90,58); GOLD=(196,164,90)
def fit(dr,lines,p,size,maxw):
    f=F(p,size); mw=max(dr.textlength(s,font=f) for s in lines); return f if mw<=maxw else F(p,int(size*maxw/mw))
def center(dr,lines,f,y,fill,lh):
    for s in lines:
        w=dr.textlength(s,font=f); dr.text(((W-w)/2,y),s,font=f,fill=fill); y+=lh
    return y
def base():
    im=Image.new("RGB",(W,H),BG); dr=ImageDraw.Draw(im)
    dr.rounded_rectangle((50,50,W-50,H-50),radius=48,fill=CARD); return im,dr
def badge(dr,n,y=110):
    t=f"聖書のまなび  #{n:02d}"; f=F(sansb,38); w=dr.textlength(t,font=f)
    dr.rounded_rectangle(((W-w)/2-36,y,(W+w)/2+36,y+70),radius=35,fill=GREEN); dr.text(((W-w)/2,y+10),t,font=f,fill=(255,255,255))
def brand(dr): center(dr,["ひといき聖書"],F(serif,34),H-130,GREEN,40)
def book(dr,cx,cy,k=1.0):
    dr.polygon([(cx-110*k,cy-60*k),(cx,cy-40*k),(cx,cy+70*k),(cx-110*k,cy+50*k)],fill=G2)
    dr.polygon([(cx+110*k,cy-60*k),(cx,cy-40*k),(cx,cy+70*k),(cx+110*k,cy+50*k)],fill=GREEN)
def cover(x):
    im,dr=base(); badge(dr,x['n'],120); book(dr,W//2,330,1.0)
    lines=x['q'].split("\n"); f=fit(dr,lines,sansb,100,880)
    y=center(dr,lines,f,450,DG,f.size*1.35)
    fs=F(sans,42); tw=dr.textlength(x['sum'].replace(chr(10),''),font=fs); n=int(tw//820)+1; sl=x['sum'].split('\n') if '\n' in x['sum'] else wrap(dr,x['sum'],fs,min(820,tw/n+60)); fs=fit(dr,sl,sans,42,860); center(dr,sl,fs,y+50,BROWN,62)
    f3=F(sansb,40); s="スワイプして学ぼう  →"; w=dr.textlength(s,font=f3)
    dr.rounded_rectangle(((W-w)/2-40,H-262,(W+w)/2+40,H-177),radius=42,fill=GOLD); dr.text(((W-w)/2,H-252),s,font=f3,fill=(255,255,255))
    brand(dr); return im
NG="、。」）"
def wrap(dr,text,font,maxw):
    out=[];cur=""
    for ch in text:
        if dr.textlength(cur+ch,font=font)>maxw and ch not in NG: out.append(cur);cur=ch
        else: cur+=ch
    out.append(cur); return out
def slide(x,i,head,body,note):
    im,dr=base()
    dr.text((110,100),f"#{x['n']:02d}",font=F(sansb,36),fill=G2); s=f"{i} / 4"; f=F(sansb,36); dr.text((W-110-dr.textlength(s,font=f),100),s,font=f,fill=G2)
    fh=fit(dr,[head],sansb,64,860); hw=dr.textlength(head,font=fh)
    dr.rounded_rectangle(((W-hw)/2-50,200,(W+hw)/2+50,200+fh.size+56),radius=40,fill=PALE); center(dr,[head],fh,222,DG,90)
    bl=body.split("\n"); isverse=body.startswith("「")
    fb=fit(dr,bl,serif if isverse else sansb,70 if isverse else 62,880); lh=fb.size*1.6
    total=len(bl)*lh+(80 if note else 0); y=380+(H-380-260-total)/2
    y=center(dr,bl,fb,y,BROWN if isverse else (50,50,50) if False else BROWN,lh)
    if note:
        nf=fit(dr,[note],sans,38,860); y+=20
        if not isverse:
            nw=dr.textlength(note,font=nf); dr.rounded_rectangle(((W-nw)/2-30,y-8,(W+nw)/2+30,y+nf.size+22),radius=26,outline=G2,width=3)
        center(dr,[note],nf,y,LIGHT if isverse else GREEN,50)
    brand(dr); return im
def last(x):
    im,dr=base(); badge(dr,x['n'],120); book(dr,W//2,330,0.8)
    y=center(dr,["知らなかった！と思ったら","保存しておいてね"],F(sansb,62),430,DG,92)
    f2=F(sansb,44); y+=50
    for t in ["保存して、あとで見返そう","気になる人に、送ってあげてね","質問は、コメントで気軽にどうぞ"]:
        w=dr.textlength(t,font=f2); dr.rounded_rectangle((120,y,W-120,y+100),radius=50,fill=PALE); dr.text(((W-w)/2,y+18),t,font=f2,fill=BROWN); y+=130
    center(dr,["@ch_rist_is_all"],F(sans,38),y+10,LIGHT,50)
    brand(dr); return im
D=json.load(open("study.json")); want=[int(a) for a in sys.argv[1:]] or [x['n'] for x in D]
for x in D:
    if x['n'] not in want: continue
    k=f"s{x['n']:02d}"
    cover(x).save(f"{k}_1.jpg",quality=92)
    for i,(h,b,nt) in enumerate(x['s'],1): slide(x,i,h,b,nt).save(f"{k}_{i+1}.jpg",quality=92)
    last(x).save(f"{k}_6.jpg",quality=92)
print("done")
