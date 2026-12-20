import sys
from PIL import Image, ImageChops
for f in sys.argv[1:]:
    im=Image.open(f).convert('RGB'); bg=Image.new('RGB',im.size,(255,255,255))
    bb=ImageChops.difference(im,bg).getbbox()
    if bb: im.crop((0,0,im.width,min(im.height,bb[3]+96))).save(f); print(f,im.width,bb[3]+96)
