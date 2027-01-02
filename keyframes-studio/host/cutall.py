import glob,sys,os,cv2
from multiprocessing import Pool
from cut import cut
def go(f):
  a=cut(cv2.imread(f));cv2.imwrite(f'{sys.argv[1]}/{os.path.basename(f)[:4]}.webp',a,[cv2.IMWRITE_WEBP_QUALITY,93]);return a[...,3].mean()
if __name__=='__main__':
  cv2.setNumThreads(1);r=Pool(4).map(go,sorted(glob.glob('raw/????.png')));print(len(r),min(r),max(r))
