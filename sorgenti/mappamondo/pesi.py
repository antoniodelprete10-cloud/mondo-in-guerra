from PIL import Image
import os,io,json
import numpy as np
n=o=0
os.makedirs('jpg2',exist_ok=True)
def s(im,q):b=io.BytesIO();im.save(b,'webp',quality=q,method=6);return b.getvalue()
for f in sorted(os.listdir('jpg')):
    im=Image.open('jpg/'+f).convert('RGB');b=s(im,58);open('jpg2/'+f,'wb').write(b);n+=os.path.getsize('jpg/'+f);o+=len(b);a=np.asarray(im,float);c=np.asarray(Image.open(io.BytesIO(b)).convert('RGB'),float);print(f,im.size,os.path.getsize('jpg/'+f)//1000,len(b)//1000,'psnr',round(10*np.log10(255**2/((a-c)**2).mean()),1))
print(n,o)
for f,q in(('day',72),('night',66),('topo',80)):
    im=Image.open(f'../og/src/{f}.jpg');b=s(im.convert('RGB'),q);open(f'jpg2/_{f}.webp','wb').write(b);a=np.asarray(im.convert('L'),float);c=np.asarray(Image.open(io.BytesIO(b)).convert('L'),float);print(f,im.size,im.mode,os.path.getsize(f'../og/src/{f}.jpg')//1000,len(b)//1000,'psnr',round(10*np.log10(255**2/((a-c)**2).mean()),1))
