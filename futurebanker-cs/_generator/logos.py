from common import *
E=f'{A}/Loga/erste-group-bila.png'; CS=f'{A}/Loga/ceska-sporitelna-bila.svg'; MT=f'{A}/Loga/sit-mark-teal.png'; MW=f'{A}/Loga/sit-mark-bila.png'
CSS='''.lg{width:1920px;padding:72px 96px 96px;background:#fff}
.row{display:grid;grid-template-columns:repeat(4,1fr);gap:32px;margin-top:28px}
.t{height:280px;border-radius:8px;position:relative;display:grid;place-items:center;overflow:hidden}
.cap{font:400 24px/1.4 var(--font);color:var(--ink-2);margin-top:16px}.cap b{display:block;color:var(--ink);font-weight:600}
.no .cap b{color:var(--signal)} .ok .cap b{color:var(--teal-text)}
.x::after{content:"";position:absolute;left:24px;top:24px;width:40px;height:40px;border-radius:4px;background:var(--signal)}
.x::before{content:"×";position:absolute;left:24px;top:24px;width:40px;height:40px;color:#fff;font:700 32px/40px var(--font);text-align:center;z-index:2}
h2{font:700 40px/1.15 var(--font);letter-spacing:-.015em;margin-top:72px;padding-top:24px;border-top:2px solid var(--ink)}
'''
def t(bg,inner,cls='',extra=''): return f'<div class="t {cls}" style="background:{bg};{extra}">{inner}</div>'
body=f'''<div class="lg slide" style="height:auto;display:block">
<div class="c-kicker">Logo · pravidla použití</div><h1 class="c-title">Bílé logo vždy leží na&nbsp;barevném poli</h1>
<h2>Logo banky na poli</h2><div class="row">
<div class="ok">{t('var(--blue)',f'<img src="{E}" style="height:104px">')}<div class="cap"><b>Erste Group na modré</b>Výchozí pole: titul, závěr, e-mail, banner.</div></div>
<div class="ok">{t('var(--teal)',f'<img src="{E}" style="height:104px">')}<div class="cap"><b>Erste Group na teal</b>Výuka, kurzy, předěly.</div></div>
<div class="ok">{t('var(--navy)',f'<img src="{E}" style="height:104px">')}<div class="cap"><b>Erste Group na navy</b>Vedení, reporty, data.</div></div>
<div class="ok">{t('var(--blue)',f'<img src="{CS}" style="height:110px">')}<div class="cap"><b>ČESKÁ spořitelna na modré</b>Materiály bez značky programu.</div></div>
</div>
<h2>Lockupy: program a banka</h2><div class="row" style="grid-template-columns:2fr 1fr 1fr">
<div class="ok">{t('var(--blue)',f'<div class="c-lockup"><img src="{MW}" style="height:120px"><span class="div" style="height:120px"></span><img src="{E}" style="height:96px"></div>')}<div class="cap"><b>Horizontální lockup</b>Mark síť + dělicí linka 2 px (50 % bílé) + logo banky. Mezera = ⅓ výšky marku.</div></div>
<div class="ok">{t('#fff',f'<img src="{MT}" style="height:150px">','','border:1px solid var(--line)')}<div class="cap"><b>Mark síť na bílé</b>Jen teal nebo bílá, min. 48 px.</div></div>
<div class="ok">{t('#fff',f'<div style="position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr"><div style="display:grid;place-items:center"><img src="{MT}" style="height:110px"></div><div style="background:var(--blue);display:grid;place-items:center"><img src="{E}" style="height:60px"></div></div>','','border:1px solid var(--line)')}<div class="cap"><b>Dělený lockup</b>Titulní slide: mark na bílé, logo na poli.</div></div>
</div>
<h2>Ochranná zóna a minimální velikost</h2><div class="row" style="grid-template-columns:2fr 1fr 1fr">
<div>{t('var(--blue)',f'<div style="position:relative;padding:52px 52px;outline:2px dashed rgba(255,255,255,.7)"><img src="{E}" style="height:104px"></div><span style="position:absolute;left:50%;top:38px;transform:translateX(-50%);font:600 22px var(--font);color:#fff">½ výšky loga</span>')}<div class="cap"><b>Ochranná zóna = ½ výšky loga</b>Do zóny nezasahuje text, tvar ani 3D objekt.</div></div>
<div><div class="t" style="background:var(--paper);display:flex;align-items:flex-end;justify-content:center;gap:28px;padding-bottom:48px"><div style="background:var(--blue);padding:8px 16px;border-radius:4px"><img src="{E}" style="height:48px"></div><div style="background:var(--blue);padding:8px 8px;border-radius:4px"><img src="{E}" style="height:32px"></div></div><div class="cap"><b>Min. výška</b>48 px na slidu, 32 px na webu, 8 mm v&nbsp;tisku.</div></div>
<div><div class="t" style="background:var(--paper);display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:16px;padding:32px;font:600 24px/1.3 var(--font)"><span>Titul · vpravo nahoře na poli</span><span>Závěr · vlevo dole na poli</span><span>Banner · vlevo dole</span><span style="color:var(--ink-3)">Obsahový slide · bez loga</span></div><div class="cap"><b>Kde logo je</b>Jedno logo na plochu.</div></div>
</div>
<h2>Nepoužívat</h2><div class="row">
<div class="no">{t('#fff',f'<span style="background:var(--ink);padding:16px 24px;border-radius:6px"><img src="{E}" style="height:64px"></span>','x','border:1px solid var(--line)')}<div class="cap"><b>Černá destička na bílé</b>Působí jako nálepka.</div></div>
<div class="no">{t('radial-gradient(circle at 30% 40%,#ff8a5c,transparent 60%),radial-gradient(circle at 70% 60%,#4a8ef0,transparent 60%),#fff',f'<img src="{E}" style="height:104px">','x')}<div class="cap"><b>Přes přechod nebo fotku</b>Logo ztrácí kontrast.</div></div>
<div class="no">{t('var(--blue)',f'<img src="{E}" style="height:104px;filter:drop-shadow(0 0 18px rgba(2,163,164,.9))">','x')}<div class="cap"><b>Efekty</b>Žádná záře, stín ani přebarvení.</div></div>
<div class="no">{t('var(--blue)',f'<div class="c-lockup"><img src="{E}" style="height:80px"><img src="{CS}" style="height:84px"></div>','x')}<div class="cap"><b>Dvě loga banky vedle sebe</b>Buď Erste Group, nebo ČS.</div></div>
</div></div>'''
write('loga','lockupy.html',page(body,'Logo',CSS))
print('ok')
