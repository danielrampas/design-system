from common import *
import os
D=N+'/assets-v2'; os.makedirs(D+'/tvary',exist_ok=True); os.makedirs(D+'/vzory',exist_ok=True)
shapes={
 'kruh':'<circle cx="180" cy="180" r="180"/>',
 'ctvrtkruh':'<path d="M0 360 V0 A360 360 0 0 1 360 360 Z"/>',
 'pulkruh':'<path d="M0 270 A180 180 0 0 1 360 270 Z" transform="translate(0,-90)"/>',
 'pilulka':'<rect x="0" y="90" width="360" height="180" rx="90"/>',
 'sikma-pilulka':'<rect x="0" y="110" width="360" height="140" rx="70" transform="rotate(-30 180 180)"/>',
 'ctverec':'<rect x="0" y="0" width="360" height="360" rx="32"/>',
 'dva-kruhy':'<circle cx="110" cy="110" r="110"/><circle cx="270" cy="270" r="90"/>',
 'oblouk':'<path d="M0 360 A180 180 0 0 1 360 360 H270 A90 90 0 0 0 90 360 Z"/>',
}
for k,v in shapes.items():
    open(f'{D}/tvary/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 360" fill="currentColor">{v}</svg>')
fields={'modra':('#2870ed','#4a8ef0'),'teal':('#017273','#02a3a4'),'navy':('#1c425c','#245375')}
comps={
 'roh':lambda s:f'<path d="M1920 1080 H1240 A680 680 0 0 1 1920 400 Z" fill="{s}"/><circle cx="1300" cy="300" r="110" fill="{s}"/>',
 'pilulka':lambda s:f'<rect x="1080" y="470" width="1100" height="400" rx="200" fill="{s}" transform="rotate(-30 1630 670)"/>',
 'oblouk':lambda s:f'<path d="M1920 140 A400 400 0 0 0 1920 940 Z" fill="{s}"/><rect x="1180" y="700" width="220" height="220" rx="24" fill="{s}"/>',
}
for fk,(bg,sh) in fields.items():
    for ck,fn in comps.items():
        open(f'{D}/vzory/{ck}-{fk}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080"><rect width="1920" height="1080" fill="{bg}"/>{fn(sh)}</svg>')
print(len(os.listdir(D+'/tvary')),len(os.listdir(D+'/vzory')))
