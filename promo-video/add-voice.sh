#!/usr/bin/env bash
# Usage: bash add-voice.sh voice.mp3 [delay_seconds]
set -euo pipefail
VOICE="${1:?Give the voice-over file, e.g. voice.mp3}"
DELAY_MS=$(awk "BEGIN{printf \"%d\", ${2:-0}*1000}")
DIR="$(cd "$(dirname "$0")" && pwd)"
ffmpeg -y -i "$DIR/NISC-HackFest-2026-promo.mp4" -i "$VOICE" -filter_complex \
"[1:a]adelay=${DELAY_MS}|${DELAY_MS},highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5,apad[v];\
[v]asplit=2[vk][vm];\
[0:a][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[m];\
[m][vm]amix=inputs=2:duration=first:weights='0.8 1.2':normalize=0,alimiter=limit=0.95[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest "$DIR/NISC-HackFest-2026-promo-with-voice.mp4"
echo "Created $DIR/NISC-HackFest-2026-promo-with-voice.mp4"
