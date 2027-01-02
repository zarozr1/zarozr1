import numpy as np
# face sliders as offsets of LivePortrait's 21 implicit keypoints
def face(smile=0,aaa=0,eee=0,woo=0,brow=0,gx=0,gy=0):
  d=np.zeros((1,21,3),np.float32)
  def a(k,c,v):d[0,k,c]+=v
  a(20,1,smile*-.01);a(14,1,smile*-.02);a(17,1,smile*.0065);a(17,2,smile*.003);a(13,1,smile*-.00275);a(16,1,smile*-.00275);a(3,1,smile*-.0035);a(7,1,smile*-.0035)
  a(19,1,aaa*.001);a(19,2,aaa*.0001);a(17,1,aaa*-.0001)
  a(20,2,eee*-.001);a(20,1,eee*-.001);a(14,1,eee*-.001)
  a(14,1,woo*.001);a(3,1,woo*-.0005);a(7,1,woo*-.0005);a(17,2,woo*-.0005)
  if brow>0:a(1,1,brow*.001);a(2,1,brow*-.001)
  else:
    a(1,0,brow*-.001);a(2,0,brow*.001);a(1,1,brow*.0003);a(2,1,brow*-.0003)
  a(11,0,gx*.0007);a(15,0,gx*.001);a(11,1,gy*-.001);a(15,1,gy*-.001)
  return d
