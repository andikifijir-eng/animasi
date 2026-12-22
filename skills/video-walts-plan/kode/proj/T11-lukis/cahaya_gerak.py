"""slow light change inside every shot (white and black stay): python3 cahaya_gerak.py IN.mp4 OUT.mp4 ; sound from public/suara.wav"""
import os
import re,os,sys,subprocess,numpy as np
IN,OUT=sys.argv[1:3]
s=open((os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../..").replace("\\", "/") + "/rick-match/stories/T11-lukis/adegan.py"),encoding="utf8").read(); s=s[s.index("VIEWS = ["):s.index("for a_, b_ in zip")]; T=sorted({float(x) for x in re.findall(r"v_\(([\d.]+), ",s)}); T=[t for t in T if t<69.5]+[70.2]
P=[];hi,lo=1.17,.885
for i,(a,b) in enumerate(zip(T,T[1:])): u,v=(hi,lo) if i%2==0 else (lo,hi); P+=[(a+.12*(b-a),u),(b-.12*(b-a),v)]
t=np.arange(2106)/30; g=np.interp(t,*zip(*P)); g=np.convolve(np.pad(g,4,mode="edge"),np.ones(9)/9,"valid"); x=np.linspace(0,1,256)
sz=1080*1920*3//2; d=subprocess.Popen([dict(MASUK=IN,KELUAR=OUT,SUARA=os.path.dirname(os.path.abspath(__file__))+"/public/suara.wav").get(q,q) for q in "ffmpeg -v error -i MASUK -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -f rawvideo -".split()],stdout=subprocess.PIPE)
e=subprocess.Popen([dict(MASUK=IN,KELUAR=OUT,SUARA=os.path.dirname(os.path.abspath(__file__))+"/public/suara.wav").get(q,q) for q in "ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s 1080x1920 -r 30 -i - -i SUARA -map 0:v -map 1:a -vf unsharp=5:5:0.3:5:5:0 -c:v libx264 -preset medium -crf 14 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -t 70.2 -movflags +faststart KELUAR".split()],stdin=subprocess.PIPE); n=1080*1920
import cv2
for k in range(2106):
    b=np.frombuffer(d.stdout.read(sz),np.uint8).copy(); y=np.clip((np.arange(256)-16)/219,0,1); b[:n]=cv2.LUT(b[:n],np.round(16+219*y**g[k]).astype(np.uint8)).ravel(); e.stdin.write(b.tobytes())
e.stdin.close(); print(e.wait())
