# selesai.sh NN "TITLE" OLD t1,t2,t3 : waits for the full render, colours it, checks it, makes the 4K copy and the pieces for the upload
source /d/stick3d/env.sh; N=$1; T="$2"; P=${PROJ:-/d/stick3d/proj/T$N-nyata};  K=/d/stick3d/cartoon-kit/rick-match/kit3; L=/d/stick3d/tmp/luar; C=$K/cek; V="D:/ccc/versi baru/$T.mp4"
while ! grep -q "keluar" $P/uji/semua.log 2>/dev/null; do sleep 5; done; tail -2 $P/uji/semua.log
S=$P/uji/penuh.mp4; [ -f $P/uji/penuh_b.mp4 ] && S=$P/uji/penuh_b.mp4; python3 $K/warna.py $P $S "$V"
(cd /d/ccc; python3 $C/cahaya.py "$V" > $L/k1) & (python3 $C/halus.py "$V" > $L/k2 2>&1) & (ffmpeg -hide_banner -i "$V" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 > $L/k3; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,r_frame_rate,duration -of csv=p=0 "$V" >> $L/k3)& (python3 $C/lihat.py "$V" $L/akhir$N 1.2 > $L/k5 2>&1)&
[ -n "$3" ] && (python3 $K/uji_youtube.py $L/yt$N.jpg $4 "$V" "$3" > $L/k4 2>&1)& wait; cat $L/k[1235]; [ -n "$3" ] && cat $L/k4
bash $K/salinan.sh "$V" "D:/ccc/versi baru/$T"; mkdir -p /d/ccc/potong$N; split -b 10300000 -d -a 3 "D:/ccc/versi baru/$T (4K).mp4" /d/ccc/potong$N/p; ls /d/ccc/potong$N | wc -l; sha256sum "D:/ccc/versi baru/$T (4K).mp4"; date
