"""parts of ID02 into the film folder + rig.json"""
import json, os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); D="D:/stick3d/proj/ID02-kantor/"; B=json.load(open(H+"/art/rig.json")); R=json.load(open(D+"src/rig.json"))
for f in os.listdir(H+"/art"):
    if f.endswith(".png"): n=f[:-4]; im=Image.open(H+"/art/"+f).convert("RGBA"); im.resize((round(im.width*.62),round(im.height*.62)),Image.LANCZOS).save(D+"public/o/"+n+".webp",quality=92,method=4); R[n]=B[n]
json.dump(R,open(D+"src/rig.json","w")); print(len(R))
W=Image.new("RGB",(700,420),"#9ab")
for i,n in enumerate(("h_kun","b_pol")): m=Image.open(H+"/art/"+n+".png"); m.thumbnail((340,400)); W.paste(m,(i*350,5),m)
W.save(D+"uji/rb.jpg")
