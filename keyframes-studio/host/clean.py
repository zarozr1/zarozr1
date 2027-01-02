import cv2,numpy as np,sys
im=cv2.imread(sys.argv[1]);print(im.shape)
im=im[18:600,54:636].copy();h,w=im.shape[:2]   # inside the blue border
# background model: fit smooth colour surface to bluish pixels
m=np.ones((h,w),np.uint8)*255
cv2.circle(m,(588-54,66-18),34,0,-1)
for cx,cy in((0,0),(w,0),(0,h),(w,h)):cv2.circle(m,(cx,cy),0,0,-1)
Y,X=np.mgrid[:h,:w];r=60
for cx,cy,sx,sy in((r,r,-1,-1),(w-r,r,1,-1),(r,h-r,-1,1),(w-r,h-r,1,1)):
  m[((X-cx)*sx>0)&((Y-cy)*sy>0)&((X-cx)**2+(Y-cy)**2>(r-6)**2)]=0
m[:4]=0;m[-4:]=0;m[:,:4]=0;m[:,-4:]=0
f=im.astype(float);bg=(f[...,0]>f[...,2]+12)&(f[...,1]>150)&(m>0)
x=(X/w-.5);y=(Y/h-.5);A=np.stack([x**i*y**j for i in range(5) for j in range(5-i)],-1)
B=np.zeros_like(f)
for c in range(3):
  k=bg.copy()
  for _ in range(4):
    co,*_=np.linalg.lstsq(A[k][::7],f[...,c][k][::7],rcond=None);B[...,c]=A@co;k=bg&(abs(f[...,c]-B[...,c])<8)
d=np.abs(f-B).max(-1)
bad=(m==0);im[bad]=B[bad].clip(0,255)[...]
cv2.imwrite('c.png',im);np.save('bgfit.npy',B);print(bg.mean(),np.percentile(d[bg],[50,90,99]),B[0,0],B[h//2,10],B[-1,0])
