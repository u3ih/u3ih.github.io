import sys,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
model,src,out_depth,out_photo=sys.argv[1:5]
im=Image.open(src).convert('RGB')
W,H=im.size
x=np.asarray(im.resize((518,518),Image.BICUBIC),dtype=np.float32)/255.
x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
x=x.transpose(2,0,1)[None].astype(np.float32)
s=ort.InferenceSession(model,providers=['CPUExecutionProvider'])
d=s.run(None,{s.get_inputs()[0].name:x})[0].squeeze()
print('raw',d.shape,float(d.min()),float(d.max()))
d=(d-d.min())/(d.max()-d.min())
img=Image.fromarray((d*255).astype(np.uint8)).resize((512,512),Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2))
img.save(out_depth)
im.resize((800,800),Image.LANCZOS).save(out_photo,quality=90)
print('ok')
