"""Génère les sous-titres de l'intro (format ASS) à partir de phrases.tsv.
Chaque phrase apparaît mot à mot, au rythme de la narration (prise 1).
Usage : python3 make_ass.py [police] [décalage_en_secondes] > intro.ass"""
import sys
font = sys.argv[1] if len(sys.argv) > 1 else "Alegreya"
offset = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0  # silence avant la voix
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
rows=[l.rstrip("\n").split("\t") for l in open("phrases.tsv",encoding="utf-8") if l.strip()]
print(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Narration,{font},60,&H0082D6FF,&H0082D6FF,&H003C1C28,&H8028101A,0,0,0,0,100,100,0.5,0,1,3.5,2,2,160,160,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text""")
for i,(a,b,txt) in enumerate(rows):
    a=float(a)+offset; b=float(b)+offset
    nxt=float(rows[i+1][0])+offset if i+1<len(rows) else b+2.5
    end=min(nxt-0.05, b+2.5) if i+1<len(rows) else nxt
    words=txt.replace("|"," | ").split()
    chars=sum(len(w) for w in words if w!="|") or 1
    dur=(b-a)*1000; t=0.0; out=[]
    for w in words:
        if w=="|": out.append("\\N"); continue
        t0=int(t); out.append("{\\alpha&HFF&\\t(%d,%d,\\alpha&H00&)}%s "%(t0,t0+250,w))
        t+=dur*len(w)/chars
    fade="{\\fad(0,300)}"
    print(f"Dialogue: 0,{ts(a)},{ts(end)},Narration,,0,0,0,,{fade}{''.join(out).strip()}")
