"""python sheet.py out.jpg height bg files... : side-by-side sheet"""
import sys
from PIL import Image
o, h, bg, fs = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:]
ims = [Image.open(f).convert("RGBA") for f in fs]; ims = [i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in ims]
W = Image.new("RGB", (sum(i.width for i in ims), h), bg); x = 0
for i in ims: W.paste(i, (x, 0), i); x += i.width
W.save(o, quality=92)
