from PIL import Image,ImageDraw,ImageFilter,ImageFont
import numpy as np
a=Image.open('im/a_contrast_iphone_18_pro_alt__gcw09g1aoqie_large_2x.jpg').convert('RGB')
# t1 coords /2 + (340,105)
a.crop((359,125,603,658)).resize((720,1570),3).save('tex/ipw.png')
b=Image.open('im/c1.jpg').convert('RGB')
f=lambda x,y:((x-570)/2+370,y/2+60)
tl,tr,br,bl=f(638,38),f(1112,88),f(1112,1228),f(638,1275)
q=b.transform((720,1553),Image.QUAD,(*tl,*bl,*br,*tr),3)
# true perspective is mild; fill the rounded black corners by clamping
q.save('tex/gaw.png')
def corners(p):
    im=Image.open(p).convert('RGB');A=np.asarray(im).astype(float).copy();h,w,_=A.shape;r=95
    yy,xx=np.mgrid[0:h,0:w]
    for cx,cy,sx,sy in((r,r,-1,-1),(w-1-r,r,1,-1),(r,h-1-r,-1,1),(w-1-r,h-1-r,1,1)):
        m=((xx-cx)*sx>0)&((yy-cy)*sy>0);d=np.hypot(xx-cx,yy-cy);m&=d>r-12
        k=(r-14)/np.maximum(d,1);X=(cx+(xx-cx)*k).astype(int);Y=(cy+(yy-cy)*k).astype(int);A[m]=A[Y[m],X[m]]
    e=8;A[:, :e]=A[:,e:e+1];A[:,-e:]=A[:,-e-1:-e];A[:e]=A[e:e+1];A[-e:]=A[-e-1:-e]
    Image.fromarray(A.astype('uint8')).save(p)
corners('tex/ipw.png');corners('tex/gaw.png')
F=ImageFont.truetype('inter700.ttf',24)
def card(src,box,size,out,cr,dark=1):
    im=Image.open(src).convert('RGB').crop(box).resize(size,3)
    if 'c3' in src:im=im.point(lambda v:int(255*(v/255)**.62))
    d=ImageDraw.Draw(im);d.text((26,size[1]-46),cr,font=F,fill='#B8B8BE');im.save(out)
card('im/a_aio_hero__elo7tt0mnqy6_large_2x.jpg',(0,0,1496,988),(1200,792),'tex/c_ip.png','Image: Apple')
card('im/c3.jpg',(780,55,1400,464),(1200,792),'tex/c_ga.png','Image: Samsung')
card('im/b_siri_ai_assistant__el1seyzgpv0i.jpg',(300,50,1110,904),(1200,1265),'tex/c_siri.png','Image: Apple')
# moon
n=512;yy,xx=np.mgrid[0:n,0:n]/(n/2)-1;r=np.hypot(xx,yy);rng=np.random.default_rng(5);g=np.full((n,n),.92)
for mx,my,mr in((-.35,-.4,.34),(.12,-.45,.26),(.4,-.15,.24),(-.5,.05,.3),(-.15,.1,.2),(.62,.2,.14)):g-=.33*np.exp(-(np.hypot(xx-mx,yy-my)/mr)**4)
for s,v in((9,.16),(28,.13),(70,.1)):
    z=Image.fromarray((rng.random((s,s))*255).astype('uint8')).resize((n,n),3);g+=(np.asarray(z)/255-.5)*v
for _ in range(26):
    cx,cy=rng.uniform(-.9,.9,2);R=rng.uniform(.015,.06);d=np.hypot(xx-cx,yy-cy)/R;g+=np.where(d<1,-.10*(1-d*d),0)+0.07*np.exp(-((d-1)/.13)**2)
g*=np.clip(1-r**6*.45,0,1);c=np.clip(np.stack([g,g*.97,g*.9],-1),0,1);Image.fromarray((c*255).astype('uint8')).save('tex/moon.png')
