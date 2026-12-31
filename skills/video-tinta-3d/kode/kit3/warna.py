"""colour step for any project, any frame rate: python3 warna.py PROJECT_DIR SRC DST
Measures every shot, brings its brightness near 118 and the colour near 26, adds the slow light change inside each shot
A bright sky may not pull the faces to grey: the darkening stops at 1.12, the rest is contrast (road and paint deeper, faces brighter).
(white and black stay), joins PROJECT/public/suara.wav. Shot times and D come from PROJECT/uji/cahaya_gerak.py."""
import re,subprocess,sys,numpy as np,cv2
PR,SRC,DST=sys.argv[1:4]; s=open(PR+"/uji/cahaya_gerak.py",encoding="utf8").read(); m=re.search(r"D=\d+,([\d.]+)",s); D=float(m.group(1)) if m else float(re.search(r"-t ([\d.]+) ",s).group(1)); T=eval(re.search(r"\nT=(\[.*?\])",s).group(1),{"D":D})
q=subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate","-of","csv=p=0",SRC],text=True).strip().split(","); w,h=int(q[0]),int(q[1]); a_,b_=q[2].split("/"); R=round(int(a_)/int(b_)); N=round(D*R)
# measure on a small copy
p=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-vf","scale=90:160:flags=area,format=bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE); H=[];C=[];Y=[]
for k in range(N):
    z=p.stdout.read(90*160*3)
    if len(z)<43200: sys.exit(f"source ends at frame {k} of {N}")
    f=np.frombuffer(z,np.uint8).reshape(160,90,3)
    if k%4: H.append(H[-1]);C.append(C[-1]);Y.append(Y[-1]); continue
    H.append(np.bincount(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).ravel(),minlength=256)/14400); l=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(float); C.append(np.hypot(l[...,1]-128,l[...,2]-128).mean()); Y.append(l[...,2].mean()-128)
p.stdout.close(); H=np.array(H);C=np.array(C);Y=np.array(Y); v=np.arange(256)/255; t=np.arange(N)/R; P=[];hi,lo=1.09,.91; G=[]; S=[]
for i,(a,b) in enumerate(zip(T,T[1:])):
    q=(t>=a-1e-6)&(t<b-1e-6); hh=H[q].mean(0); m0=(hh*v).sum()*255; tg=m0+.65*(118-m0); gs=np.linspace(.75,1.4,66); g=gs[np.argmin([abs((hh*v**x).sum()*255-tg) for x in gs])]; S+=[(a+.12*(b-a),max(0,g-1.12)/.28*.7),(b-.12*(b-a),max(0,g-1.12)/.28*.7)]; g=min(g,1.12); G.append(g); u,z=(hi,lo) if i%2==0 else (lo,hi); P+=[(a+.12*(b-a),u*g),(b-.12*(b-a),z*g)]
W=2*(R*4//30)+1; g=np.interp(t,*zip(*P)); g=np.convolve(np.pad(g,W//2,mode="edge"),np.ones(W)/W,"valid"); kt=np.interp(t,*zip(*S)); sat=float(np.clip(26/C.mean(),.95,1.3)); du=float(np.clip((Y.mean()-6)*.35,0,3.5)); mt=np.zeros(N)
KU=np.ones(N)      # rooms that come out too yellow: only the yellow and orange side is turned down, white and blue stay
for a,b in zip(T,T[1:]): q=(t>=a-1e-6)&(t<b-1e-6); KU[q]=np.clip(14.5/max(Y[q].mean()*sat,1e-6),.45,1) if Y[q].mean()*sat>14.5 else 1
KU=np.convolve(np.pad(KU,W//2,mode="edge"),np.ones(W)/W,"valid")
if "T13" in PR: mt=np.interp(t,[0,24.55,24.85,25.35,25.75,61.1,61.35,61.6,61.62,61.87,62.15,D],[0,0,1,1,0,0,.8,0,0,.8,0,0])   # night passes by: darker and blue
print("fps %d frames %d brightness %.0f colour %.1f yellow %.1f -> curve %.2f..%.2f saturation %.2f blue +%.1f"%(R,N,(H@v).mean()*255,C.mean(),Y.mean(),min(G),max(G),sat,du),flush=True)
sz=w*h*3//2; n=w*h; n4=n//4
d=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-f","rawvideo","-"],stdout=subprocess.PIPE)
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","yuv420p","-s",f"{w}x{h}","-r",str(R),"-i","-","-i",PR+"/public/suara.wav"]+"-map 0:v -map 1:a -vf unsharp=5:5:0.3:5:5:0 -c:v libx264 -preset fast -crf 14 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -movflags +faststart".split()+["-t",str(D),DST],stdin=subprocess.PIPE)
y=np.clip((np.arange(256)-16)/219,0,1); c=np.arange(256)-128.; tb=lambda x: np.clip(np.round(x),16,240).astype(np.uint8)
for k in range(N):
    b=np.frombuffer(d.stdout.read(sz),np.uint8).copy(); m=mt[k]; z=y**(g[k]+m); z=z-kt[k]*np.sin(2*np.pi*z)/(2*np.pi); b[:n]=cv2.LUT(b[:n],np.round(16+219*z).astype(np.uint8)).ravel(); b[n:n+n4]=cv2.LUT(b[n:n+n4],tb(128+np.where(c<0,c*KU[k],c)*sat*(1-.35*m)+15*m+du)).ravel(); b[n+n4:]=cv2.LUT(b[n+n4:],tb(128+np.where(c>0,c*(.12+.88*KU[k]),c)*sat*(1-.35*m)-7*m-du*.3)).ravel(); e.stdin.write(b)
e.stdin.close(); print("exit",e.wait())
