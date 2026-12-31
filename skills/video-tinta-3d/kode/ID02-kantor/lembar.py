import sys,glob,re
from PIL import Image,ImageDraw
n,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); lab=sys.argv[4:]
F=sorted(glob.glob(f'uji/{n}/*.jpeg'),key=lambda p:int(re.findall(r'(\d+)\.jpeg',p)[0])); I=[Image.open(p) for p in F]; h=round(w*I[0].height/I[0].width); W=Image.new('RGB',(c*(w+6),-(-len(F)//c)*(h+6)))
for i,m in enumerate(I):
    x,y=i%c*(w+6),i//c*(h+6); W.paste(m.resize((w,h),Image.LANCZOS),(x,y)); 
    if i<len(lab): ImageDraw.Draw(W).text((x+6,y+4),lab[i],fill='red',font_size=22)
W.save(f'uji/{n}.jpg',quality=90)
