import sys,glob
from PIL import Image,ImageDraw,ImageFont
d,out,cols,tw=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
fs=sorted(glob.glob(f'/workspace/v2build/png/{d}/*.png'))
if len(sys.argv)>5: fs=[f for f in fs if any(k in f for k in sys.argv[5].split(','))]
f=ImageFont.truetype('/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf',18)
ims=[Image.open(x).convert('RGB') for x in fs]
th=[int(i.height*tw/i.width) for i in ims]
rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
H=sum(max(th[i:i+cols])+34 for i in range(0,len(ims),cols))
S=Image.new('RGB',(cols*(tw+12)+12,H+12),'#9aa6b2');y=12;k=0
for r in rows:
    h=max(th[k:k+len(r)])
    for j,im in enumerate(r):
        S.paste(im.resize((tw,th[k+j])),(12+j*(tw+12),y+26)); ImageDraw.Draw(S).text((12+j*(tw+12),y+4),fs[k+j].split('/')[-1],fill='white',font=f)
    y+=h+34;k+=len(r)
S.save(out);print(S.size)
