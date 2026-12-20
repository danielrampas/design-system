import os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
P=os.path.join(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'Postavy')), '')
import sys
for n in ['ceslav-otevrene-dlane','ceslav-tablet','ceslav-zkrizene-ruce']:
    im=np.array(Image.open(P+n+'.png').convert('RGB')).astype(int)
    mx=im.max(axis=2)
    bgc=mx<=int(sys.argv[1]) if len(sys.argv)>1 else mx<=10
    lab,_=ndimage.label(bgc)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    fg=~bg
    fg=ndimage.binary_fill_holes(fg)
    # keep largest component
    l2,k=ndimage.label(fg); sizes=ndimage.sum(fg,l2,range(1,k+1)); fg=l2==(np.argmax(sizes)+1); fg=ndimage.binary_erosion(fg,iterations=int(sys.argv[2]) if len(sys.argv)>2 else 2)
    a=Image.fromarray((fg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    out=Image.fromarray(im.astype('uint8')).convert('RGBA'); out.putalpha(a)
    bb=a.getbbox(); print(n,bb, fg.mean())
    out.save(f'/workspace/v2audit/{n}-cut.png')
