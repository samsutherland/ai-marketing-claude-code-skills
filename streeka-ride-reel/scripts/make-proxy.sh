#!/bin/bash
# make-proxy.sh — cut one 9:16 1080x1920 proxy segment out of source footage.
#
#   ./make-proxy.sh IN.mp4 OUT.mp4 START DUR [auto|rotate-cw|rotate-ccw|crop-center]
#
# Import proxies into Palmier rather than the 4K originals: the reframe is already correct,
# the files are small, and a 7GB source never has to move.
#
# Orientation handling (the thing that goes wrong):
#   - Source decodes PORTRAIT  -> scale only. It is already 9:16-ish. Do NOT crop.
#   - Source decodes LANDSCAPE -> ambiguous. Either the camera held sideways with no rotation
#     metadata (needs a rotate) or genuinely landscape (needs a centre crop). `auto` picks
#     crop-center and warns; check the frame and override if the subject is on its side.

set -euo pipefail

IN="${1:?usage: make-proxy.sh IN OUT START DUR [mode]}"
OUT="${2:?usage: make-proxy.sh IN OUT START DUR [mode]}"
START="${3:?start seconds}"
DUR="${4:?duration seconds}"
MODE="${5:-auto}"

# ffprobe appends a trailing comma when the stream carries side data — strip to digits.
w=$(ffprobe -v error -select_streams v:0 -show_entries stream=width  -of csv=p=0 "$IN" | head -1 | tr -dc '0-9')
h=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$IN" | head -1 | tr -dc '0-9')
rot=$(ffprobe -v error -select_streams v:0 -show_entries stream_side_data=rotation \
      -of default=nw=1:nk=1 "$IN" 2>/dev/null | head -1 | tr -dc '0-9-')
rot=${rot:-0}

case "${rot%.*}" in
    90|-90|270|-270) dw=$h; dh=$w ;;
    *)               dw=$w; dh=$h ;;
esac

if [ "$MODE" = "auto" ]; then
    if [ "$dh" -gt "$dw" ]; then
        MODE="scale-only"
    else
        MODE="crop-center"
        echo "WARNING: $(basename "$IN") decodes LANDSCAPE (${dw}x${dh}, rotation=$rot)." >&2
        echo "         Using crop-center. If the subject appears on its side, re-run with" >&2
        echo "         rotate-cw or rotate-ccw." >&2
    fi
fi

case "$MODE" in
    scale-only)  VF="scale=1080:1920,setsar=1" ;;
    rotate-cw)   VF="transpose=1,scale=1080:1920,setsar=1" ;;
    rotate-ccw)  VF="transpose=2,scale=1080:1920,setsar=1" ;;
    crop-center)
        # Widest full-height 9:16 window, centred.
        cw=$(python3 -c "print(int($dh*9/16))")
        cx=$(python3 -c "print(int(($dw-$cw)/2))")
        VF="crop=${cw}:${dh}:${cx}:0,scale=1080:1920,setsar=1"
        ;;
    *) echo "unknown mode: $MODE" >&2; exit 1 ;;
esac

mkdir -p "$(dirname "$OUT")"
ffmpeg -nostdin -v error -ss "$START" -i "$IN" -t "$DUR" -vf "$VF" -an \
    -c:v libx264 -preset veryfast -crf 20 -r 24 "$OUT" -y

echo "$(basename "$OUT")  [$MODE]  ${START}s +${DUR}s"
