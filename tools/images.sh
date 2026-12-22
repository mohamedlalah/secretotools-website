#!/bin/bash
# Make the web copies of one screenshot. Originals are never changed. Needs cwebp (and ffmpeg for "glow").
#   tools/images.sh tv    SOURCE NAME    16:9 screenshot -> NAME.webp (1440 wide) and NAME-800.webp
#   tools/images.sh phone SOURCE NAME    phone screenshot -> NAME.webp (560 wide)
#   tools/images.sh photo SOURCE NAME    portrait -> NAME.webp (900 wide)
#   tools/images.sh glow  NAME           soft light behind a homepage remote screen -> NAME-glow.webp
# Reuse an existing NAME to replace a picture: page layout does not change.
set -e; cd "$(dirname "$0")/.."; O=assets/img/site
case "$1" in
 tv) cwebp -quiet -q 82 -resize 1440 810 "$2" -o "$O/$3.webp"; cwebp -quiet -q 78 -resize 800 450 "$2" -o "$O/$3-800.webp";;
 phone) cwebp -quiet -q 80 -resize 560 0 "$2" -o "$O/$3.webp";;
 photo) cwebp -quiet -q 82 -resize 900 0 "$2" -o "$O/$3.webp";;
 glow) t=$(mktemp -d); ffmpeg -v error -y -i "$O/$2-800.webp" -vf "scale=24:14:flags=area,gblur=sigma=2.2,normalize=smoothing=0:strength=0.55:independence=0,eq=saturation=1.9:brightness=0.04" -frames:v 1 "$t/g.png"; cwebp -quiet -q 85 "$t/g.png" -o "$O/$2-glow.webp"; rm -r "$t";;
 *) sed -n 2,8p "$0"; exit 2;;
esac
