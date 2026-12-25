import json, sys
sys.path.insert(0,'/home/claude/church/v2')
import numpy as np, soundfile as sf
import talk2
S = [
 ("s1", ["ノアのはこぶね。", "どんなお話か、知ってる？"]),
 ("s2", ["むかし、世界は、争いや悪いことで、いっぱいになりました。", "神さまは、それを見て、心を痛めました。"]),
 ("s3", ["でも、ノアという人は、", "神さまといっしょに、歩んでいました。"]),
 ("s4", ["神さまは、ノアに言いました。", "大きな、はこぶねを、作りなさい。"]),
 ("s5", ["ノアは、家族と、", "動物たちを、ふたつずつ、はこぶねに乗せました。"]),
 ("s6", ["そして、雨がふりはじめました。", "よんじゅうにち、よんじゅうや。雨は、ふりつづけました。"]),
 ("s7", ["雨がやんで、ノアは、ハトを放しました。", "ハトは、オリーブの葉をくわえて、帰ってきました。"]),
 ("s8", ["はこぶねを出たノアたちに、神さまは、空に虹をかけて、約束しました。", "もう二度と、洪水で、世界をほろぼさない。"]),
 ("s9", ["あらしの中でも、神さまは、見すてない。", "雨のあとには、虹が出る。"]),
]
info = {}
for k, lines in S:
    parts=[]; sr=24000; marks=[]; t=0.5
    parts.append(np.zeros(int(sr*0.5),np.float32))
    for i,l in enumerate(lines):
        a,sr,ph = talk2.say(l); print(k, ph)
        parts.append(a); t+=len(a)/sr; marks.append(t)
        g = 0.45 if i < len(lines)-1 else 0.0
        parts.append(np.zeros(int(sr*g),np.float32)); t+=g
    tail = 2.2 if k=="s9" else 0.9
    parts.append(np.zeros(int(sr*tail),np.float32)); t+=tail
    v=np.concatenate(parts); sf.write(f"{k}.wav", v, sr)
    info[k]={"dur":round(len(v)/sr,3),"marks":[round(m,3) for m in marks]}
json.dump(info,open("timing.json","w"),indent=1)
print(json.dumps(info)); print("total", sum(x["dur"] for x in info.values()))
