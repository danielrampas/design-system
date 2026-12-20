import json,sys,glob,os,re
from playwright.sync_api import sync_playwright
import os
N=os.environ.get('V2N', os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
SIZES={l.split()[0]:(int(l.split()[1]),int(l.split()[2])) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','formats_sizes.txt')).read().replace('675F','675\nF').split('\n') if l.strip() and len(l.split())==3}
JS=r'''
() => {
 function lum(c){const m=c.match(/[\d.]+/g); if(!m) return null; const [r,g,b]=m.slice(0,3).map(v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)}); return 0.2126*r+0.7152*g+0.0722*b}
 function alpha(c){const m=c.match(/[\d.]+/g); return m&&m.length>3?parseFloat(m[3]):1}
 function bg(el){ while(el){const s=getComputedStyle(el); if(s.backgroundColor && alpha(s.backgroundColor)>0.5 && s.backgroundColor!=='rgba(0, 0, 0, 0)') return s.backgroundColor; el=el.parentElement} return 'rgb(255,255,255)'}
 const W=document.documentElement.scrollWidth, H=document.documentElement.scrollHeight;
 const out={texts:[],overflow:[],anchors:{}};
 const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 let n; const seen=new Set();
 while(n=walker.nextNode()){ if(!n.textContent.trim()) continue; const el=n.parentElement; if(seen.has(el)) continue; seen.add(el);
   const s=getComputedStyle(el); if(s.visibility==='hidden'||s.display==='none') continue;
   const r=el.getBoundingClientRect(); if(r.width===0) continue;
   const fs=parseFloat(s.fontSize), fw=parseInt(s.fontWeight);
   const L1=lum(s.color), L2=lum(bg(el)); const cr=(Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
   out.texts.push({t:n.textContent.trim().slice(0,40),fs,fw,cr:Math.round(cr*100)/100,x:Math.round(r.left),y:Math.round(r.top),r:Math.round(r.right),b:Math.round(r.bottom),cls:el.className&&el.className.baseVal===undefined?el.className:''});
 }
 document.querySelectorAll('*').forEach(el=>{const s=getComputedStyle(el); if(el.scrollWidth>el.clientWidth+2 && (s.overflow==='hidden'||s.overflowX==='hidden') && el.clientWidth>0 && !el.matches('.slide,.c-illu,.c-photo,body,html')) out.overflow.push((el.className||el.tagName)+'');
   if(el.scrollHeight>el.clientHeight+2 && s.overflowY==='hidden' && el.clientHeight>0 && !el.matches('.slide,.c-illu,.c-photo,body,html')) out.overflow.push('V:'+(el.className||el.tagName));});
 for(const k of ['c-kicker','c-title','s-body','s-foot','c-action']){const e=document.querySelector('.'+k); if(e){const r=e.getBoundingClientRect(); out.anchors[k]=[Math.round(r.left),Math.round(r.top),Math.round(r.bottom)]}}
 const t=document.querySelector('.c-title'); if(t){const lh=parseFloat(getComputedStyle(t).lineHeight); out.titleLines=Math.round(t.getBoundingClientRect().height/lh); out.titleChars=t.textContent.trim().length}
 out.bars=[]; document.querySelectorAll('svg rect, .c-funnel__bar, .c-bar').forEach(el=>{const s=getComputedStyle(el); const c=el.tagName==='rect'?s.fill:s.backgroundColor; if(!c||c==='none') return; const L1=lum(c),L2=lum(bg(el.parentElement)); out.bars.push(Math.round((Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05)*100)/100)});
 out.W=W;out.H=H; return out;}
'''
def size(path):
    b=os.path.basename(path)[:-5]; d=path.split('/')[-2]
    if d=='layouty': return (1920,1080)
    if d=='onepagery': return (1240,1754)
    if d=='formaty': return SIZES[b]
    return (1920,1200)
def run(files):
    res={}
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        for f in files:
            w,h=size(f); pg=br.new_page(viewport={'width':w,'height':h})
            pg.goto('file://'+f); pg.wait_for_timeout(300)
            r=pg.evaluate(JS); r['vw']=w; r['vh']=h
            # out of bounds text (for fixed-size outputs)
            if f.split('/')[-2] in('layouty','onepagery','formaty'):
                r['oob']=[t['t'] for t in r['texts'] if t['r']>w+1 or t['b']>h+1 or t['x']<0]
            res[os.path.relpath(f,N)]=r; pg.close()
        br.close()
    return res
if __name__=='__main__':
    subs=sys.argv[2:] or ['layouty','onepagery','formaty','katalog','loga']
    files=[f for s in subs for f in sorted(glob.glob(f'{N}/{s}/*.html'))]
    res=run(files); json.dump(res,open(sys.argv[1],'w'),ensure_ascii=False)
    print(len(res),'files')
