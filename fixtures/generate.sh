set -eu
cd /media
cat >/tmp/book <<EOF
;FFMETADATA1
title=Quiet Shore
artist=Ada Fern
[CHAPTER]
TIMEBASE=1/1000
START=0
END=6000
title=Arrival
[CHAPTER]
TIMEBASE=1/1000
START=6000
END=12000
title=Departure
EOF
f='Ada Fern/Quiet Shore/Quiet Shore.m4b'
mkdir -p "$(dirname "$f")"
if [ ! -s "$f" ]; then
 ffmpeg -loglevel error -f lavfi -i sine=frequency=440:duration=12 -i /tmp/book -map_metadata 1 -map_chapters 1 -c:a aac -f mp4 "$f"
fi
ffprobe -v error -show_streams -show_chapters "$f" >/dev/null
