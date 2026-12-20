from common import *
LOGO=f'{A}/Loga/erste-group-bila.png'; MARKW=f'{A}/Loga/sit-mark-bila.png'; CS=f'{A}/Loga/ceska-sporitelna-bila.svg'
CSS='''.fx{position:relative;overflow:hidden;color:#fff;background:var(--sec)}
/* Popisky formátu se počítají na zobrazenou velikost: min. 11 px po zmenšení. Thumbnail (zobrazený na ~1/3) má meta 36 px. */
.fx{--fx-meta:26px}.fx.is-thumb{--fx-meta:36px}
.fx .k{font:600 var(--fx-meta)/1.2 var(--font);display:flex;align-items:center;gap:.5em}.fx .k::before{content:"";width:.66em;height:.66em;border-radius:4px;background:#fff}
.fx h1{font-weight:700;letter-spacing:-.04em;line-height:.98;text-wrap:balance;position:relative;z-index:2}
.fx .tag{display:inline-flex;align-items:center;height:1.9em;padding:0 .66em;border-radius:4px;background:#fff;color:var(--sec);font:700 var(--fx-meta)/1 var(--font)}
.fx img.o{position:absolute;z-index:2}
'''
F={}
def video(sec,kick,title,tag,o,shape):
    return f'''<div class="fx is-thumb slide sec-{sec}" style="width:1280px;height:720px;padding:64px;display:flex;flex-direction:column">{shape}
<img class="o" src="{obj(o)}" style="right:56px;bottom:56px;width:460px">
<img src="{MARKW}" style="position:absolute;right:64px;top:56px;width:56px;z-index:3">
<div class="k">{kick}</div><h1 style="font-size:96px;margin-top:28px;max-width:640px">{title}</h1><div style="margin-top:auto"><span class="tag">{tag}</span></div></div>'''
F['F01a-video-modra']=(video('blue','Future Lab · Modul 3','Námitky klienta za&nbsp;5&nbsp;minut','Video · 6 min','lupa','<div class="sh sh-circle" style="right:-60px;bottom:-220px;width:660px;height:660px"></div>'),1280,720)
F['F01b-video-teal']=(video('teal','Kurz · Lekce 2','Otázky, které otevřou rozhovor','Kurz · 4 lekce','chat-otazka','<div class="sh sh-q-tl" style="right:0;bottom:0;width:560px;height:560px"></div>'),1280,720)
F['F01c-video-navy']=(video('navy','Pro manažery','Jak vést týdenní nácvik','Návod · 8 min','kalendar-hotovo','<div class="sh sh-half-l" style="right:0;top:120px;width:380px;height:600px"></div>'),1280,720)
F['F02-kurz-1x1']=(f'''<div class="fx is-thumb slide sec-teal" style="width:1080px;height:1080px;padding:80px;display:flex;flex-direction:column">
<div class="sh sh-pill" style="right:-200px;bottom:120px;width:920px;height:340px;transform:rotate(-30deg)"></div>
<img class="o" src="{obj('terc')}" style="right:60px;bottom:60px;width:560px">
<div class="k">Kurz · 4 lekce · 40 min</div><h1 style="font-size:112px;margin-top:32px;max-width:860px">Cíle, které tým opravdu splní</h1>
<img src="{MARKW}" style="width:72px;margin-top:auto;position:relative;z-index:2"></div>''',1080,1080)
F['F03-pozvanka-4x5']=(f'''<div class="fx is-thumb slide sec-navy" style="width:1080px;height:1350px;padding:80px;display:flex;flex-direction:column">
<div class="sh sh-q-tl" style="right:0;top:360px;width:520px;height:520px"></div>
<img class="o" src="{obj('medaile')}" style="right:80px;top:400px;width:420px">
<div class="k">Pozvánka · Future Lab</div>
<h1 style="font-size:104px;margin-top:40px;max-width:900px">Den nácviku pro vedoucí poboček</h1>
<div style="margin-top:auto;display:grid;grid-template-columns:auto auto;justify-content:start;gap:64px;border-top:2px solid rgba(255,255,255,.5);padding-top:32px;position:relative;z-index:2">
<div><div style="font:600 var(--fx-meta)/1.2 var(--font)">Kdy</div><div style="font:700 44px/1.15 var(--font);margin-top:8px">14. 1. 2027<br>9.00–15.00</div></div>
<div><div style="font:600 var(--fx-meta)/1.2 var(--font)">Kde</div><div style="font:700 44px/1.15 var(--font);margin-top:8px">Praha, Budějovická<br>sál 4.02</div></div></div>
<img src="{LOGO}" style="height:96px;margin-top:56px;align-self:flex-start;position:relative;z-index:2"></div>''',1080,1350)
F['F04-email-hlavicka']=(f'''<div class="fx slide sec-blue" style="width:1200px;height:400px;padding:56px 64px;display:flex;flex-direction:column">
<div class="sh sh-circle" style="right:110px;top:-130px;width:440px;height:440px"></div>
<img class="o" src="{obj('dokumenty')}" style="right:150px;top:40px;width:330px">
<div class="k">Newsletter sítě · prosinec</div><h1 style="font-size:68px;margin-top:20px;max-width:620px">Co se mění v&nbsp;lednu</h1>
<img src="{LOGO}" style="height:64px;margin-top:auto;align-self:flex-start"></div>''',1200,400)
F['F05-intranet-banner']=(f'''<div class="slide" style="width:1920px;height:600px;padding:0;display:grid;grid-template-columns:1120px 800px">
<div style="padding:88px 96px;display:flex;flex-direction:column"><div class="c-kicker">Síť · Future Lab</div><h1 class="c-title" style="font-size:80px;margin-top:24px;max-width:none">Výuka, kterou zítra použijete na&nbsp;pobočce</h1><div class="c-meta" style="margin-top:auto">Kurzy · Nácvik s&nbsp;Česlavem · Podklady pro manažery</div></div>
<div class="c-illu c-illu--bleed sec-navy" style="background:var(--navy)"><div class="sh sh-q-tr" style="left:0;bottom:0;width:480px;height:480px;--sec-shape:var(--navy-shape)"></div><img class="obj" src="{obj('kompas')}" style="left:200px;top:60px;width:480px"></div></div>''',1920,600)
F['F06-zahlavi-dokumentu']=(f'''<div class="slide" style="width:1240px;height:200px;padding:0;display:grid;grid-template-columns:1fr 320px">
<div style="padding:44px 88px 0;display:flex;flex-direction:column"><div class="c-kicker" style="font:var(--p-meta)">Retail Learning &amp; Development · interní</div><div style="font:700 40px/1.1 var(--font);letter-spacing:-.025em;margin-top:16px">Metodika nácviku s&nbsp;Česlavem</div><div style="font:var(--p-meta);font-weight:400;color:var(--ink-3);margin-top:8px">Verze 1.2 · 28. 11. 2026 · Daniel Rampas</div></div>
<div class="c-illu c-illu--bleed sec-blue" style="background:var(--blue);display:grid;place-items:center"><div class="sh sh-circle" style="right:-60px;bottom:-90px;width:220px;height:220px"></div><img src="{LOGO}" style="height:48px;position:relative;z-index:2"></div></div>''',1240,200)
F['F07-teams-prispevek']=(f'''<div class="fx slide sec-blue" style="width:1200px;height:675px;padding:64px;display:grid;grid-template-columns:1fr 1fr;gap:40px;background:#fff;color:var(--ink)">
<div style="display:flex;flex-direction:column"><div class="c-kicker" style="font-size:24px">Tip týdne · č. 12</div><h1 style="font-size:64px;margin-top:24px;letter-spacing:-.03em;line-height:1.04">Než klientovi řeknete cenu, zeptejte se na&nbsp;splátku</h1><div class="c-meta" style="margin-top:auto">Síť · Future Lab</div></div>
<div class="c-illu" style="border-radius:8px"><div class="sh sh-q-tl" style="right:0;bottom:0;width:400px;height:400px"></div><img class="obj" src="{obj('kalkulacka')}" style="left:60px;top:80px;width:420px"></div></div>''',1200,675)
for k,(v,w,h) in F.items(): write('formaty',k+'.html',page(v,k,CSS,w))
open('/workspace/v2build/formats_sizes.txt','w').write('\n'.join(f'{k} {w} {h}' for k,(v,w,h) in F.items()))
print(len(F))
