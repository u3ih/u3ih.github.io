import sys,numpy as np,cv2
src,dep,outdir=sys.argv[1:4]
im=cv2.imread(src,cv2.IMREAD_COLOR)                      # 400x400 BGR
d=cv2.imread(dep,cv2.IMREAD_GRAYSCALE).astype(np.float32)/255.
d=cv2.resize(d,(400,400),interpolation=cv2.INTER_AREA)
m=(d>0.6).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m)
big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]);m=(lab==big).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
print('person px',int(m.sum()))
# background: remove person, fill the hole
hole=cv2.dilate(m,np.ones((9,9),np.uint8))*255
bg=cv2.inpaint(im,hole,18,cv2.INPAINT_TELEA)
bg=cv2.GaussianBlur(bg,(0,0),0.6)
cv2.imwrite(outdir+'/bg.jpg',cv2.resize(bg,(800,800),interpolation=cv2.INTER_LANCZOS4),[cv2.IMWRITE_JPEG_QUALITY,88])
# person: rgba cut-out with soft edge
a=cv2.GaussianBlur((m*255).astype(np.uint8),(0,0),1.0)
rgba=np.dstack([im,a])
cv2.imwrite(outdir+'/me.png',cv2.resize(rgba,(800,800),interpolation=cv2.INTER_LANCZOS4))
# relief map: R = background depth (person region filled), G = person volume, B = mask
bgd=cv2.inpaint((d*255).astype(np.uint8),hole,18,cv2.INPAINT_TELEA).astype(np.float32)/255.
dist=cv2.distanceTransform(m,cv2.DIST_L2,5);dist=np.sqrt(dist/dist.max())
inner=np.where(m>0,(d-0.6)/0.4,0).clip(0,1)
vol=(0.7*dist+0.3*inner)*m
vol=cv2.GaussianBlur(vol,(0,0),2.0)
rel=np.dstack([(m*255).astype(np.uint8),(vol*255).astype(np.uint8),(bgd*255).clip(0,255).astype(np.uint8)])  # BGR order -> R=bgd,G=vol,B=mask
cv2.imwrite(outdir+'/relief.png',cv2.resize(rel,(512,512),interpolation=cv2.INTER_LINEAR))
print('ok')
