import cv2,numpy as np,onnxruntime as ort,sys
sys.path.insert(0,'.')
def sess(n,th=4):
  o=ort.SessionOptions();o.intra_op_num_threads=th;o.log_severity_level=3
  return ort.InferenceSession(f'm/{n}.onnx',o,providers=['CPUExecutionProvider'])
def deg(p):
  p=p.reshape(1,-1)
  if p.shape[1]==66:e=np.exp(p-p.max());e/=e.sum();return float((e*np.arange(66)).sum()*3-97.5)
  return float(p[0,0])
def rot(p,y,r):
  p,y,r=[np.deg2rad(a) for a in(p,y,r)];c,s=np.cos,np.sin
  X=np.array([[1,0,0],[0,c(p),-s(p)],[0,s(p),c(p)]]);Y=np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]]);Z=np.array([[c(r),-s(r),0],[s(r),c(r),0],[0,0,1]])
  return (Z@Y@X).T.astype(np.float32)
class LP:
  def __init__(s,img,warp=True,th=4):           # img 512 BGR
    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB);a=cv2.resize(rgb,(256,256),interpolation=cv2.INTER_AREA)
    x=(a.astype(np.float32)/255).transpose(2,0,1)[None]
    o=sess('motion_extractor').run(None,{sess('motion_extractor').get_inputs()[0].name:x})
    p,y,r,t,e,sc,kp=o
    s.p,s.y,s.r=deg(p),deg(y),deg(r);s.t=t;s.e=e.reshape(1,21,3);s.s=float(sc.ravel()[0]);s.kp=kp.reshape(1,21,3)
    A=sess('appearance_feature_extractor');s.f=A.run(None,{A.get_inputs()[0].name:x})[0]
    s.st=sess('stitching',1);s.lip=sess('stitching_lip',1);s.eye=sess('stitching_eye',1)
    s.xs=s.key(0,0,0,0*s.e)
    if warp:s.w=sess('warp20',th);s.names=[i.name for i in s.w.get_inputs()]
  def key(s,dp,dy,dr,de,ds=1,dt=(0,0)):
    k=s.s*ds*(s.kp@rot(s.p+dp,s.y+dy,s.r+dr)+s.e+de);k[...,:2]+=s.t[:,None,:2]+np.array(dt,np.float32);return k.astype(np.float32)
  def run1(s,m,*a):return m.run(None,{m.get_inputs()[0].name:np.concatenate([b.reshape(1,-1) for b in a],1).astype(np.float32)})[0]
  def stitch(s,xd):
    d=s.run1(s.st,s.xs,xd);k=xd+d[:,:63].reshape(1,21,3);k[...,:2]+=d[:,63:65].reshape(1,1,2);return k
  def liprat(s,a,b):return s.run1(s.lip,s.xs,np.array([a,b])).reshape(1,21,3)
  def eyerat(s,a,b,c):return s.run1(s.eye,s.xs,np.array([a,b,c])).reshape(1,21,3)
  def draw(s,xd):
    v=s.w.run(None,dict(zip(s.names,(s.f,xd.astype(np.float32),s.xs))))[0][0]
    return cv2.cvtColor((v.clip(0,1)*255).transpose(1,2,0).astype(np.uint8),cv2.COLOR_RGB2BGR)
def source(size=640):
  im=cv2.imread('c.png');B=np.load('bgfit.npy')
  top=size-578;l=(size-582)//2;im=im[:578]
  cv=cv2.copyMakeBorder(im,top,0,l,size-582-l,cv2.BORDER_REPLICATE)
  return cv2.resize(cv,(512,512),interpolation=cv2.INTER_AREA)
