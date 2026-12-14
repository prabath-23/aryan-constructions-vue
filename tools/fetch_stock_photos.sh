#!/bin/sh
# Stock photos for the Services cards and the Why Aryan panel, so no project
# photo appears twice on the site. All from Unsplash (free licence: commercial
# use allowed, no attribution required; credited here anyway). They show
# generic work, never a project of Aryan's: keep them out of the portfolio.
#
#   sh tools/fetch_stock_photos.sh
#
# Writes WebP at 640, 1200 and 1800 wide into src/assets/photos, metadata
# stripped. Needs curl and ImageMagick.
set -e
OUT=src/assets/photos
TMP=$(mktemp -d)
while read -r key what url; do
  [ -z "$key" ] && continue
  curl -sfL "$url?w=2400&q=90&fm=jpg" -o "$TMP/$key.jpg"
  for w in 640 1200 1800; do
    magick "$TMP/$key.jpg" -resize "${w}x" -strip -quality 66 -define webp:method=6 "$OUT/$key-$w.webp"
  done
done <<'LIST'
service-turnkey        workers-on-rebar        https://images.unsplash.com/photo-1768926968986-a88590ce5025
service-construction   frame-in-formwork       https://images.unsplash.com/photo-1664662566501-73a7e41d8c19
service-architecture   architect-drafting      https://images.unsplash.com/photo-1503387762-592deb58ef4e
service-interiors      living-room-chandelier  https://images.unsplash.com/photo-1758448755952-42b404bc6f39
service-renovation     room-mid-renovation     https://images.unsplash.com/photo-1673978484281-e9370ac3b81c
service-consultation   engineers-at-wall       https://images.unsplash.com/photo-1694521787193-9293daeddbaa
why                    engineers-on-site       https://images.unsplash.com/photo-1694521787799-ad4ad241cb39
LIST
rm -rf "$TMP"
echo done
