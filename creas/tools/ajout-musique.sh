#!/usr/bin/env bash
# Remplace la piste audio (muette) d'une vidéo par une musique.
#   bash tools/ajout-musique.sh <video.mp4> <musique.mp3|wav> [sortie.mp4]
# Sans sortie, la vidéo est remplacée sur place.
# La musique est coupée à la durée de la vidéo (ou complétée par du silence),
# avec fondu d'entrée 0,4 s, fondu de sortie 1,8 s et volume normalisé
# à -14 LUFS (cible de lecture YouTube), crête max -1,5 dBTP.
# L'image n'est pas réencodée.
set -euo pipefail

video="$1"; musique="$2"; sortie="${3:-$1}"
[ -f "$video" ] || { echo "Vidéo introuvable : $video" >&2; exit 1; }
[ -f "$musique" ] || { echo "Musique introuvable : $musique" >&2; exit 1; }

d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$video")
fin=$(awk -v d="$d" 'BEGIN{printf "%.3f", d-1.8}')
tmp="$(dirname "$sortie")/.tmp-$$-$(basename "$sortie")"

ffmpeg -hide_banner -loglevel error -y -i "$video" -i "$musique" \
  -map 0:v:0 -map 1:a:0 -c:v copy \
  -af "apad,atrim=0:${d},afade=t=in:d=0.4,afade=t=out:st=${fin}:d=1.8,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" \
  -c:a aac -b:a 192k -ac 2 -t "$d" -movflags +faststart "$tmp"
mv -f "$tmp" "$sortie"
echo "OK $(basename "$sortie") ($d s)"
