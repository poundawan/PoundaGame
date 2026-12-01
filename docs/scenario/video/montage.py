#!/usr/bin/env python3
"""Monte la vidéo d'introduction de PoundaGame.

Entrées (voir montage.json) :
  - les clips vidéo dans clips/ (un fichier par plan, téléchargés depuis ElevenLabs) ;
  - la narration dans clips/narration.mp3 (voix « Narrateur PoundaGame », prise 1) ;
  - les sous-titres intro-sous-titres.ass et la police fonts/Almendra-Regular.ttf.

Sortie : intro-poundagame.mp4 (1920x1080, 25 i/s, environ 2 min 32).

Règles de calage :
  - chaque plan occupe exactement [debut, fin] ; s'il a plusieurs clips, la durée est
    partagée à parts égales ;
  - un clip trop long est coupé (on garde le début) ; un clip trop court est ralenti ;
  - fondu enchaîné de `fondu` secondes entre deux clips, centré sur la coupe ;
  - la narration démarre à `narration.debut` secondes ; le texte s'affiche mot à mot.

Usage : python3 montage.py   (depuis docs/scenario/video/, ffmpeg requis)
"""
import json, os, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
os.chdir(ICI)
cfg = json.load(open("montage.json", encoding="utf-8"))
F = cfg["fondu"]
TMP = "tmp-montage"
os.makedirs(TMP, exist_ok=True)


def duree(fichier):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "csv=p=0", fichier])
    return float(out)


# 1. Liste des segments (un par clip) avec leur durée utile.
segments = []
for p in cfg["plans"]:
    n = len(p["clips"])
    part = (p["fin"] - p["debut"]) / n
    for c in p["clips"]:
        if not os.path.exists(c["fichier"]):
            sys.exit(f"Clip manquant : {c['fichier']} (plan {p['plan']})")
        segments.append((c["fichier"], part))

# 2. Normalisation : 1920x1080, 25 i/s, durée = part (+ fondu sauf pour le dernier).
fichiers = []
for i, (src, part) in enumerate(segments):
    voulu = part + (F if i < len(segments) - 1 else 0)
    d = duree(src)
    lent = f"setpts={voulu / d:.4f}*PTS," if d < voulu else ""
    dst = f"{TMP}/seg{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf",
                    f"{lent}scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
                    f"fps=25,format=yuv420p,trim=0:{voulu:.3f},setpts=PTS-STARTPTS",
                    "-c:v", "libx264", "-crf", "16", "-preset", "fast", dst], check=True)
    fichiers.append((dst, part))

# 3. Enchaînement avec fondus, sous-titres et narration.
total = sum(part for _, part in fichiers)
cmd = ["ffmpeg", "-v", "error", "-y"]
for f, _ in fichiers:
    cmd += ["-i", f]
cmd += ["-i", cfg["narration"]["fichier"]]
graphe, prec, t = [], "[0:v]", 0.0
for i in range(1, len(fichiers)):
    t += fichiers[i - 1][1]
    graphe.append(f"{prec}[{i}:v]xfade=transition=fade:duration={F}:offset={t - F / 2:.3f}[v{i}]")
    prec = f"[v{i}]"
graphe.append(f"{prec}subtitles={cfg['sous_titres']}:fontsdir=fonts,"
              f"fade=t=in:st=0:d=1,fade=t=out:st={total - 1.5:.2f}:d=1.5[vout]")
retard = int(cfg["narration"]["debut"] * 1000)
graphe.append(f"[{len(fichiers)}:a]adelay={retard}|{retard},apad,atrim=0:{total:.3f},"
              f"afade=t=out:st={total - 1.5:.2f}:d=1.5[aout]")
cmd += ["-filter_complex", ";".join(graphe), "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", "intro-poundagame.mp4"]
subprocess.run(cmd, check=True)
print(f"OK : intro-poundagame.mp4 ({total:.1f} s)")
