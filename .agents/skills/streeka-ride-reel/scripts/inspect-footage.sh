#!/bin/bash
# inspect-footage.sh — survey a folder of ride footage before cutting anything.
#
#   ./inspect-footage.sh "/path/to/footage" /path/to/scratch
#
# Prints a per-clip table (duration, decoded orientation, rotation metadata) and writes
# contact sheets so the agent can SEE the footage instead of guessing from filenames.
#
# The rotation column is the important one. Action and 360 cameras write rotation metadata
# on some clips and not others; ffmpeg applies it on decode, so a clip reported as
# 3840x2160 may actually decode as 2160x3840 portrait. Cropping "to 9:16" without checking
# fights the rotation and fills the frame with sky.

set -u

SRC="${1:?usage: inspect-footage.sh <footage-dir> <out-dir>}"
OUT="${2:?usage: inspect-footage.sh <footage-dir> <out-dir>}"
mkdir -p "$OUT/frames"
rm -f "$OUT/frames"/*.jpg 2>/dev/null

printf "%-38s %8s %12s %10s %9s\n" FILE DUR CODED ROTATION DECODED
printf "%-38s %8s %12s %10s %9s\n" "------" "---" "-----" "--------" "-------"

i=0
shopt -s nullglob
for f in "$SRC"/*.[mM][pP]4 "$SRC"/*.[mM][oO][vV]; do
    i=$((i + 1))
    n=$(printf "%02d" $i)
    b=$(basename "$f")

    dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
    # ffprobe appends a trailing comma when the stream carries side data — strip to digits.
    w=$(ffprobe -v error -select_streams v:0 -show_entries stream=width  -of csv=p=0 "$f" | head -1 | tr -dc '0-9')
    h=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$f" | head -1 | tr -dc '0-9')
    rot=$(ffprobe -v error -select_streams v:0 -show_entries stream_side_data=rotation \
          -of default=nw=1:nk=1 "$f" 2>/dev/null | head -1 | tr -dc '0-9-')
    rot=${rot:-0}

    # ffmpeg applies rotation on decode: +-90/270 swaps the axes.
    case "${rot%.*}" in
        90|-90|270|-270) dw=$h; dh=$w ;;
        *)               dw=$w; dh=$h ;;
    esac
    [ "$dh" -gt "$dw" ] && orient="PORTRAIT" || orient="LANDSCAPE"

    printf "%-38s %8.1f %12s %10s %9s\n" "$b" "$dur" "${w}x${h}" "$rot" "$orient"

    # Three frames per clip so the agent can read what is actually in it.
    for frac in 0.15 0.5 0.85; do
        t=$(python3 -c "print(f'{$dur*$frac:.1f}')")
        ffmpeg -nostdin -v error -ss "$t" -i "$f" -frames:v 1 \
            -vf "scale=440:-1,drawtext=text='$n @ ${t}s':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6" \
            -q:v 6 "$OUT/frames/${n}_${frac}.jpg" -y 2>/dev/null
    done
done

# Tile into sheets of 21 (3x7) — few enough images for the agent to read in one pass.
ffmpeg -nostdin -v error -pattern_type glob -i "$OUT/frames/*.jpg" \
    -filter_complex "tile=3x7:margin=4:padding=4" -q:v 4 "$OUT/frames/sheet_%d.jpg" -y 2>/dev/null

echo
echo "Contact sheets: $OUT/frames/sheet_*.jpg  — READ THESE before planning the cut."
echo "Map every clip to a story beat, and note which ones are unusable."
