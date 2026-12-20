#!/usr/bin/env python3
"""Remplace la piste audio (muette) d'une vidéo par une musique.

    python3 tools/ajout-musique.py <video.mp4> <musique.mp3> [sortie.mp4]

Sans sortie, la vidéo est remplacée sur place. L'image n'est pas réencodée.

- Le silence en tête de la musique est retiré.
- Si la fin naturelle de la musique (son accord final) tombe à moins de 8 %
  de la durée de la vidéo, la musique est très légèrement accélérée ou ralentie
  (hauteur conservée, Rubber Band) pour que l'accord final tombe sur le dernier
  plan. Sinon, elle est coupée avec un fondu de sortie de 2 s.
- Volume normalisé en deux passes à -14 LUFS (niveau de lecture YouTube),
  crête limitée à -2 dBFS avant encodage (pas de saturation).
"""
import json
import os
import re
import subprocess
import sys

SEUIL = "-45dB"
ECART_MAX = 0.08


def duree(chemin):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", chemin],
        capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def bornes_musique(chemin, d):
    """Début du son (après le silence de tête) et fin naturelle (avant le silence final)."""
    err = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", chemin, "-af", f"silencedetect=n={SEUIL}:d=0.3", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    debuts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", err)]
    fins = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
    tete, fin = 0.0, d
    if debuts and debuts[0] < 0.05 and fins:
        tete = fins[0]
    if debuts and (len(fins) < len(debuts) or fins[-1] >= d - 0.1) and debuts[-1] > tete:
        fin = debuts[-1]
    return tete, fin


def main():
    video, musique = sys.argv[1], sys.argv[2]
    sortie = sys.argv[3] if len(sys.argv) > 3 else video
    D = duree(video)
    tete, fin = bornes_musique(musique, duree(musique))
    utile = fin - tete
    cible = D - 0.1
    ratio = utile / cible

    filtres = [f"atrim=start={tete:.3f}", "asetpts=PTS-STARTPTS"]
    if abs(ratio - 1) <= ECART_MAX:
        mode = f"calée sur la fin (tempo x{ratio:.3f})"
        filtres.append(f"rubberband=tempo={ratio:.5f}:transients=mixed:pitchq=quality")
        fondu_sortie = 0.4
    else:
        mode = "coupée avec fondu"
        fondu_sortie = 2.0
    filtres += ["apad", f"atrim=0:{D:.3f}", "afade=t=in:d=0.12",
                f"afade=t=out:st={D - fondu_sortie:.3f}:d={fondu_sortie}"]
    base = ",".join(filtres)

    # Passe 1 : mesure du volume
    err = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", musique, "-af",
         base + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    m = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    norm = ("loudnorm=I=-14:TP=-1.5:LRA=11:linear=true"
            f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
            f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
            f":offset={m['target_offset']}")

    # Passe 2 : mixage final, image copiée telle quelle
    tmp = os.path.join(os.path.dirname(os.path.abspath(sortie)), ".tmp-" + os.path.basename(sortie))
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-i", musique,
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
         "-af", base + "," + norm + ",alimiter=limit=0.79:attack=5:release=60:level=false,aresample=48000",
         "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", f"{D:.3f}",
         "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, sortie)
    print(f"OK {os.path.basename(sortie)} : {D:.1f} s, musique {mode}")


if __name__ == "__main__":
    main()
