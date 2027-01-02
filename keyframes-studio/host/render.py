"""Draw the performance: host.py <worker> <workers> [frames...]; cut-out 512 px frames in h/"""
from lp import *;from fast import Fast;from rig import face;import os,torch
torch.set_num_threads(1)
a=[int(x) for x in sys.argv[1:]];P=np.load('perf.npz');N=len(P['o']);fr=a[2:] or list(range(a[0],N,a[1]));fr=fr[a[0]::a[1]] if a[2:] else fr
L=LP(source(),warp=False);f=Fast('m/warp20.onnx');os.makedirs('raw',exist_ok=True)
blink=L.eyerat(.35,.35,0)
for i in fr:
  p={k:float(P[k][i]) for k in P.files};o=f'raw/{i:04}.png'
  if os.path.exists(o) and not a[2:]:continue
  x=L.key(p['pitch'],p['yaw'],p['roll'],face(smile=p['smile'],aaa=p['o'],eee=p['eee'],woo=p['woo'],brow=p['brow'],gx=p['gx'],gy=p['gy']*(1-p['bl'])),dt=(p['dx'],0))
  k=L.stitch(x)+blink*p['bl']
  b=f(feature_3d=L.f,kp_driving=k.astype(np.float32),kp_source=L.xs)
  b=cv2.cvtColor((b[0].clip(0,1)*255).transpose(1,2,0).astype(np.uint8),cv2.COLOR_RGB2BGR);cv2.imwrite(o+'.tmp.png',b);os.replace(o+'.tmp.png',o)
