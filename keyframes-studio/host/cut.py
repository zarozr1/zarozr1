import cv2,numpy as np,sys,os,glob
bg0=np.load('bgfit.npy').astype(np.float32);bg=cv2.resize(cv2.copyMakeBorder(bg0[:578],62,0,29,29,cv2.BORDER_REPLICATE),(512,512),interpolation=cv2.INTER_AREA)
Y,X=np.mgrid[:512,:512]
def cut(b):
  b=b.astype(np.float32);df=(b[...,2]-b[...,0])-(bg[...,2]-bg[...,0]);dist=np.sqrt(((b-bg)**2).sum(-1))
  al=np.clip((np.maximum(df*1.0,dist*.62)-34)/62,0,1)
  solid=(al>.6).astype(np.uint8)
  n,l,st,_=cv2.connectedComponentsWithStats(solid,connectivity=4);big=1+st[1:,4].argmax();solid=(l==big).astype(np.uint8)
  al*=cv2.dilate(solid,np.ones((9,9),np.uint8))                                        # nothing floats beside the head
  n,l,st,_=cv2.connectedComponentsWithStats(1-solid,connectivity=4);edge=set(l[0])|set(l[:,0])|set(l[:,-1]);hole=np.zeros((512,512),np.uint8)
  for i in range(1,n):
    cx=st[i,0]+st[i,2]/2
    if i not in edge and st[i,1]>200 and 140<cx<375:hole[l==i]=1                       # lenses and teeth stay solid
  hole=cv2.dilate(hole,np.ones((3,3),np.uint8));al=np.maximum(al,hole)
  inn=cv2.erode(np.maximum(solid,hole),np.ones((7,7),np.uint8));al=np.maximum(al,inn)
  c=np.clip(bg+(b-bg)/np.clip(al,.3,1)[...,None],0,255);soft=cv2.GaussianBlur((1-inn).astype(np.float32),(0,0),1.2)[...,None]
  # edge colour comes from just inside, so no pale outline is left
  w=inn.astype(np.float32)[...,None];fill=cv2.GaussianBlur(b*w,(0,0),5)/np.maximum(cv2.GaussianBlur(w[...,0],(0,0),5),1e-3)[...,None]
  lum=lambda q:q.mean(-1,keepdims=True);f2=fill*np.clip(lum(c)/np.maximum(lum(fill),1),.45,1.15);c=c*(1-.8*soft)+f2*.8*soft
  al=al**1.25
  return np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8)
