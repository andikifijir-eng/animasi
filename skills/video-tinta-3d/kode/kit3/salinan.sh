# salinan.sh VIDEO_1080.mp4 "D:/ccc/JUDUL" : buat "JUDUL (4K).mp4" untuk YouTube dan "JUDUL (HP).mp4" di bawah 30 MB untuk dikirim ke HP (tidak menimpa file yang ada)
set -e; source /d/stick3d/env.sh; I="$1"; O="$2"; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$I"); K=$(awk "BEGIN{print int(27*8192/$D-170)}"); [ $K -gt 6000 ] && K=6000
ffmpeg -v error -n -i "$I" -vf "scale=2160:3840:flags=lanczos,unsharp=5:5:0.35,format=yuv420p" -c:v libx264 -preset medium -crf 16 -maxrate 50M -bufsize 100M -profile:v high -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart "$O (4K).mp4"
P=D:/stick3d/tmp/hp; V="-map 0:v -c:v libx264 -preset medium -b:v ${K}k -pix_fmt yuv420p -passlogfile:v $P"
ffmpeg -v error -y -i "$I" $V -pass:v 1 -an -f null NUL; ffmpeg -v error -n -i "$I" $V -pass:v 2 -map 0:a -c:a aac -b:a 160k -movflags +faststart "$O (HP).mp4"; ls -la "$O"*
