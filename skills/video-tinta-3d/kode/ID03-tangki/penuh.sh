#!/bin/bash
# penuh.sh S   full film 1080x1920 60 fps in 12 pieces -> uji/penuh/pNN.mp4, then uji/penuh.mp4 ; run again to continue
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID03-tangki; mkdir -p uji/penuh; [ -n "$LANJUT" ] || bash bundel.sh; [ -f bundel/index.html ] || { echo "GAGAL bundel"; exit 1; }
echo "{\"S\":${1:-16},\"teks\":true,\"suara\":false}" > uji/penuh.json; B=353; N=4236
for i in $(seq 0 11); do o=uji/penuh/p$(printf %02d $i); [ -f $o.mp4 ] && continue
  for k in 1 2 3; do s=$(date +%s); node_modules/.bin/remotion render --config=remotion.config.mjs bundel film $o.tmp.mp4 --codec=h264 --crf=15 --image-format=jpeg --jpeg-quality=96 --concurrency=1 --frames=$((i*B))-$((i*B+B>N?N-1:i*B+B-1)) --log=verbose --props=uji/penuh.json 2>&1 | grep -a "SIAP\|GAGAL\|THREE\|rror\|GAMBAR\|ontext" | cut -c1-300 > $o.log
    if [ -s $o.tmp.mp4 ] && ! grep -aqi "context lost\|GAGAL\|ANGLE (Intel" $o.log; then mv $o.tmp.mp4 $o.mp4; echo "$i jadi $(( $(date +%s)-s )) s $(date +%H:%M)"; break; fi; echo "$i ulang $k"; sleep 20; done
  [ -f $o.mp4 ] || { echo "GAGAL $i"; exit 1; }; done
for f in uji/penuh/p??.mp4; do echo "file 'penuh/$(basename $f)'"; done > uji/daftar.txt; ffmpeg -y -v error -f concat -safe 0 -i uji/daftar.txt -c copy uji/penuh.mp4; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,r_frame_rate -of csv=p=0 uji/penuh.mp4
