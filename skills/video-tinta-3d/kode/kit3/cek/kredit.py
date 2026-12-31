"""licence and maker of every freesound number used in a gabung.py. python3 -I kredit.py GABUNG.py"""
import re,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor as TE
s=open(sys.argv[1],encoding="utf8").read(); I=sorted(set(re.findall(r"['\"](\d{4,6})['\"]",s)),key=int)
def f(i):
    try:
        u=urllib.request.urlopen(urllib.request.Request("https://freesound.org/s/%s/"%i,headers={"User-Agent":"Mozilla/5.0"}),timeout=40); h=u.read().decode("utf8","replace"); L=re.search(r"creativecommons\.org/(licenses|publicdomain)/([\w-]+)/([\d.]+)",h); t=re.search(r"<title>(.*?)</title>",h,re.S).group(1); return i,(L.group(2)+" "+L.group(3)) if L else "?",t.replace("Freesound -","").strip()
    except Exception as e: return i,"GAGAL",str(e)[:60]
for r in TE(6).map(f,I): print(*r,sep=" | ")
