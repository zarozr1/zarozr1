"""Face centre per frame. usage: face.py SRC_FRAMES_DIR out.json"""
import sys,cv2,glob,json,numpy as np
from multiprocessing import Pool
def f(p):
    c=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
    g=cv2.imread(p,0);r=c.detectMultiScale(cv2.resize(g,(360,640)),1.08,6,minSize=(70,70))
    if len(r)==0:return None
    x,y,w,h=max(r,key=lambda b:b[2]);return [float((x+w/2)*2),float((y+h/2)*2),float(w*2)]
if __name__=="__main__":
    fs=sorted(glob.glob(sys.argv[1]+"/*.jpg"))
    r=Pool(2).map(f,fs);json.dump(r,open(sys.argv[2],"w"))
    print(sum(x is None for x in r),len(r));print([ (round(i/23.976,1),[int(v) for v in x] if x else None) for i,x in enumerate(r) if i%12==0])
