import os
N=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A='../assets'
def obj(name): return f'{A}/3D-objekty/{name}.png'
def page(body, title='FutureBanker v2', extra_css='', w=1920):
    return f'''<!doctype html><html lang="cs"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="../tokens-v2.css"><link rel="stylesheet" href="../components-v2.css">
<style>body{{width:{w}px}}{extra_css}</style></head><body>
{body}
</body></html>'''
def foot(left, right, ex=False, auto=False):
    e=' · <span class="ex">Ukázková data</span>' if ex else ''
    a=' mt-auto' if auto else ''
    return f'<div class="s-foot{a}"><span>{left}{e}</span><span>{right}</span></div>'
def write(sub, name, html):
    d=os.path.join(N,sub); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,name),'w').write(html)
def columns_svg(cats, series, w=1100, h=520, mx=None, unit=''):
    # series: list of (name,color,values); last series = focus, labels on top
    mx=mx or max(max(v) for _,_,v in series)*1.15
    n=len(cats); k=len(series); gw=(w-40)/n; bw=min(96,(gw-48)/k); top=40; base=h-60
    out=[f'<svg width="100%" viewBox="0 0 {w} {h}" font-family="Inter" style="font-feature-settings:\'tnum\'">']
    out.append(f'<line x1="0" y1="{base}" x2="{w}" y2="{base}" style="stroke:var(--chart-axis)" stroke-width="2"/>')
    for i,c in enumerate(cats):
        gx=20+i*gw+(gw-k*bw-(k-1)*8)/2
        for j,(nm,col,vals) in enumerate(series):
            v=vals[i]; bh=(base-top)*v/mx; x=gx+j*(bw+8)
            out.append(f'<rect x="{x:.1f}" y="{base-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" style="fill:{col}" rx="2"/>')
            fw='600' if j==k-1 else '400'; fc='var(--ink)' if j==k-1 else 'var(--ink-2)'
            out.append(f'<text x="{x+bw/2:.1f}" y="{base-bh-14:.1f}" text-anchor="middle" font-size="24" font-weight="{fw}" style="fill:{fc}">{v}{unit}</text>')
        out.append(f'<text x="{20+i*gw+gw/2:.1f}" y="{base+42}" text-anchor="middle" font-size="24" style="fill:var(--ink-3)">{c}</text>')
    out.append('</svg>'); return ''.join(out)
import re as _re
_ID=os.path.join(N, 'assets', 'Ikony') + os.sep
def ICO(name, cls='', style=''):
    s=open(_ID+f'ikona-{name}.svg').read()
    s=s.replace('#2870ED','currentColor')
    s=_re.sub(r'<svg ',f'<svg class="c-ico {cls}" style="{style}" ',s,1)
    s=_re.sub(r' width="24" height="24"','',s,1)
    return s
