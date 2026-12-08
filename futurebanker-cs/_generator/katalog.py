from common import *
CSS='''.kat{width:1920px;padding:72px 96px 96px;background:#fff}
.kat h2{font:700 44px/1.15 var(--font);letter-spacing:-.02em;margin-top:88px;padding-top:24px;border-top:2px solid var(--ink)}
.kat .d{font:400 26px/1.4 var(--font);color:var(--ink-2);margin-top:8px;max-width:1300px}
.kat .lab{font:600 22px/1.3 var(--font);color:var(--ink-3);margin-bottom:16px}
.sw{height:180px;border-radius:8px;padding:20px;display:flex;flex-direction:column;justify-content:flex-end;font:600 22px/1.3 var(--font)}
.demo{margin-top:36px}
.kat .slide{width:auto;overflow:visible}
.kat.slide{width:1920px}
'''
def kat(body,kick,title): return f'<div class="kat slide" style="height:auto;display:block"><div class="c-kicker">{kick}</div><h1 class="c-title">{title}</h1>{body}</div>'
# 01 základy
sw=lambda bg,fg,n,h: f'<div class="sw" style="background:{bg};color:{fg};{"border:1px solid var(--line);" if bg in ("#ffffff","#f3f6fa") else ""}">{n}<span style="font-weight:400">{h}</span></div>'
colors=f'''<h2>Barvy</h2><p class="d">Tři pole s&nbsp;bílým textem a&nbsp;tvarem ve&nbsp;světlejším odstínu. Barva značí sekci (úvod a fakta, výuka a praxe, vedení a data), ne význam čísla. Oranžová je jen signál výhrady.</p>
<div class="demo" style="display:grid;grid-template-columns:repeat(6,1fr);gap:16px">
{sw('var(--chart-1)','#fff','Pole modrá','#2870ED')}{sw('#4a8ef0','#0d1b2a','Tvar modrá','#4A8EF0')}{sw('#017273','#fff','Pole teal','#017273')}{sw('#02a3a4','#0d1b2a','Tvar teal','#02A3A4')}{sw('var(--navy)','#fff','Pole navy','#1C425C')}{sw('#245375','#fff','Tvar navy','#245375')}
{sw('#0d1b2a','#fff','Ink','#0D1B2A')}{sw('#44576a','#fff','Ink 2','#44576A')}{sw('#5f6f80','#fff','Ink 3','#5F6F80')}{sw('#d6dfe8','#0d1b2a','Linka','#D6DFE8')}{sw('#f3f6fa','#0d1b2a','Paper','#F3F6FA')}{sw('#b14321','#fff','Signál','#B14321')}
</div>'''
types=[('Display','var(--t-display)','Jedna věta','168 / 700'),('Titul','var(--t-cover)','Námitky bez stresu','116 / 700'),('Předěl','var(--t-section)','Kde jsme teď','128 / 700'),('Nadpis slidu','var(--t-title)','Titulek je celá věta se závěrem','72 / 700'),('H3','var(--t-h3)','Nadpis sloupce','40 / 700'),('H4','var(--t-h4)','Nadpis položky','32 / 700'),('Lead','var(--t-lead)','Jedna až dvě věty pod titulkem.','34 / 400'),('Body','var(--t-body)','Text odrážky a lišty na slidu.','32 / 400'),('Small','var(--t-small)','Popis pod nadpisem položky.','27 / 400'),('Meta','var(--t-meta)','Kicker, zdroj, štítek','24 / 600'),('KPI','var(--t-kpi)','23 %','120 / 600 tnum')]
ty=''.join(f'<div style="display:grid;grid-template-columns:220px 1fr 220px;gap:32px;align-items:baseline;padding:16px 0;border-bottom:1px solid var(--line)"><span class="c-meta">{a}</span><span style="font:{b};letter-spacing:-.02em;white-space:nowrap;overflow:hidden">{c}</span><span class="c-meta ta-r">{d}</span></div>' for a,b,c,d in types)
typo=f'<h2>Typografie</h2><p class="d">Inter s&nbsp;optickou velikostí (ve velkých stupních se sám zúží jako Inter Display), řez 700 pro nadpisy, 600 pro čísla a metadata, tabulková čísla. Kicker je věta, ne verzálky.</p><div class="demo">{ty}</div>'
grid=f'''<h2>Mřížka a mezery</h2><p class="d">Plátno 1920 × 1080, okraje 96 px, 12 sloupců po&nbsp;114,67 px, mezera 32 px. Horní pásmo 64 px, spodní 44 px. Mezery v&nbsp;násobcích 8. Rádius jen 4 px (dlaždice) a&nbsp;8 px (karta, panel).</p>
<div class="demo" style="position:relative;width:1728px;height:540px;border:1px solid var(--line);overflow:hidden"><div style="transform:scale(.9);transform-origin:0 0;width:1920px;height:600px;position:relative">
<div class="dbg-grid" style="inset:0 96px"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
<div style="position:absolute;left:96px;top:64px;right:96px"><div class="c-kicker">Kicker · y 64</div><div class="c-title" style="font-size:72px">Titulek zabírá 1–10 sloupců</div></div>
<div style="position:absolute;left:96px;top:330px;width:1080px;height:200px;background:rgba(40,112,237,.12);border-radius:4px;font:600 24px var(--font);color:var(--blue-text);padding:20px">Obsah · sloupce 1–7</div>
<div style="position:absolute;left:1325px;top:330px;width:499px;height:200px;background:rgba(1,114,115,.12);border-radius:4px;font:600 24px var(--font);color:var(--teal-text);padding:20px">Doplněk · 9–12</div>
</div></div>'''
write('katalog','K1-zaklady.html',page(kat(colors+typo+grid,'Katalog · 1/4','Základy: barva, písmo, mřížka'),'K1',CSS))

# 02 komponenty dat a textu
svg=columns_svg(['Q1','Q2','Q3','Q4'],[('2025','var(--chart-rest)',[42,48,51,53]),('2026','var(--chart-1)',[47,56,63,71])],w=900,h=420)
k2=f'''<h2>Kicker a titulek</h2><p class="d">Kicker nese sekci barvou dlaždice. Titulek je celá věta se závěrem, max. 2 řádky, řádky se vyrovnávají automaticky.</p>
<div class="demo"><div class="c-kicker">Česlav · pilot G11</div><div class="c-title">Česlav už slouží k&nbsp;nácviku, další krok je pravidelnost</div>
<div style="display:flex;gap:48px;margin-top:32px"><div class="c-kicker">Úvod a fakta</div><div class="c-kicker sec-teal" style="--sec:var(--teal)">Výuka a praxe</div><div class="c-kicker" style="--sec:var(--navy)">Vedení a data</div></div></div>
<h2>Čísla</h2><p class="d">Bez karet: čísla stojí na lince 2 px a dělí je vlasová linka. Barevně jen jedno hlavní číslo.</p>
<div class="demo slide" style="height:auto;padding:0;display:block"><div class="c-kpis"><div class="c-kpi"><div class="c-kpi__v">745</div><div class="c-kpi__l">bankéřů vyzkoušelo</div><div class="c-kpi__n">30. 9.–15. 10.</div></div><div class="c-kpi"><div class="c-kpi__v">613</div><div class="c-kpi__l">vedlo delší rozhovor</div><div class="c-kpi__n">alespoň 5 výměn</div></div><div class="c-kpi c-kpi--focus"><div class="c-kpi__v">23<small>%</small></div><div class="c-kpi__l">se vrátilo</div><div class="c-kpi__n">141 z&nbsp;613</div></div><div class="c-kpi c-kpi--s"><div class="c-kpi__v">24<small>h</small></div><div class="c-kpi__l">sekundární metrika</div><div class="c-kpi__n">varianta 72 px</div></div></div></div>
<h2>Lišta závěru</h2><p class="d">Jedna věta, jeden další krok. Neutrální plocha, barva jen u&nbsp;labelu. Varianta s&nbsp;výhradou v&nbsp;signální barvě.</p>
<div class="demo" style="display:grid;gap:20px"><div class="c-action"><b>Rozhodnutí</b><span>Od ledna běží nácvik s&nbsp;Česlavem v&nbsp;každém regionu jednou týdně.</span></div><div class="c-action c-action--caution"><b>Jak výsledek čteme</b><span>Růst mohl ovlivnit i&nbsp;souběžný výběr talentů.</span></div></div>
<h2>Seznamy a štítky</h2>
<div class="demo slide" style="height:auto;padding:0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:64px">
<div><div class="lab">Číslovaný seznam</div><ol class="c-nlist"><li><div><h4>Proč klient namítá</h4><p>Tři nejčastější důvody</p></div></li><li><div><h4>Model odpovědi</h4><p>Potvrď, zeptej se, navrhni</p></div></li><li><div><h4>Nácvik</h4><p>Ve dvojicích</p></div></li></ol></div>
<div><div class="lab">Odrážky</div><ul class="c-bullets"><li>Hlavní myšlenka na řádek</li><li>Max. 4–5 odrážek na slide</li><li>Čísla patří do KPI</li></ul><div class="lab mt-5">Seznam s&nbsp;linkou</div><ul class="c-list c-list--s"><li>Level Up a&nbsp;námitky</li><li>Navolávání schůzek</li></ul></div>
<div><div class="lab">Štítky (jen status)</div><div style="display:flex;flex-wrap:wrap;gap:12px"><span class="c-chip">Plánováno</span><span class="c-chip c-chip--info">Probíhá</span><span class="c-chip c-chip--ok">Hotovo</span><span class="c-chip c-chip--warn">Riziko</span><span class="c-chip c-chip--solid">Nové</span></div></div></div>
<h2>Graf a tabulka</h2><p class="d">Minulost šedě, aktuální období v&nbsp;barvě sekce, popisky přímo u&nbsp;sloupců, bez mřížky. Tabulka bez výplní: hlavička linkou 2 px, čísla vpravo.</p>
<div class="demo slide" style="height:auto;padding:0;display:grid;grid-template-columns:900px 1fr;gap:80px"><div><div class="c-legend"><span><i style="background:var(--chart-rest)"></i>2025</span><span><i style="background:var(--chart-1)"></i>2026</span></div>{svg}</div>
<table class="c-table"><thead><tr><th>Region</th><th class="r">Q4</th><th class="r">Změna</th></tr></thead><tbody><tr><td>Praha</td><td class="r">24</td><td class="r">+33 %</td></tr><tr class="is-focus"><td>Střed</td><td class="r">26</td><td class="r">+24 %</td></tr><tr><td>Sever</td><td class="r">17</td><td class="r">+13 %</td></tr></tbody></table></div>
<h2>Trychtýř a hero metrika</h2><p class="d">Trychtýř: číslo vlevo, pruh úměrný hodnotě, volitelně převod z&nbsp;předchozího kroku. Pruhy min. 3 : 1 proti bílé. Hero metrika nese závěr slidu; stav s&nbsp;výhradou = signál + štítek + pruh hodnota vs. cíl.</p>
<div class="demo slide" style="height:auto;padding:0;display:grid;grid-template-columns:7fr 5fr;gap:64px">
<div class="c-funnel" style="--max:745;height:420px"><div class="c-funnel__row"><div class="c-funnel__v">745</div><div><div class="c-funnel__l">vyzkoušelo</div><div class="c-funnel__bar" style="--n:745"></div></div></div><div class="c-funnel__row is-focus"><div class="c-funnel__v">613</div><div><div class="c-funnel__l">delší rozhovor<em>82&nbsp;%</em></div><div class="c-funnel__bar" style="--n:613"></div></div></div><div class="c-funnel__row is-caution"><div class="c-funnel__v">141</div><div><div class="c-funnel__l">vrátili se<em>23&nbsp;%</em></div><div class="c-funnel__bar" style="--n:141"></div></div></div></div>
<div class="c-hero c-hero--caution"><div class="c-hero__v">23<small>%</small></div><div class="c-hero__l">vrátili se jiný den</div><div class="c-hero__n">141 z&nbsp;613 · cíl je 50&nbsp;%</div><div class="c-hero__goal" style="--v:23%;--t:50%"><i></i><b></b></div><span class="c-chip c-chip--warn mt-4">Hodnota s&nbsp;výhradou</span></div>
</div>
<h2>Proces a časová osa</h2>
<div class="demo slide" style="height:auto;padding:0;display:block"><div class="c-steps" style="--n:5"><div class="c-step is-done"><div class="c-step__n">01</div><h4>Hotovo</h4><p>linka ink</p></div><div class="c-step is-done"><div class="c-step__n">02</div><h4>Hotovo</h4><p>linka ink</p></div><div class="c-step is-now"><div class="c-step__n">03 · teď</div><h4>Aktuální</h4><p>linka v barvě sekce</p></div><div class="c-step"><div class="c-step__n">04</div><h4>Čeká</h4><p>světlá linka</p></div><div class="c-step"><div class="c-step__n">05</div><h4>Čeká</h4><p>světlá linka</p></div></div>
<div class="c-tl" style="--n:5;margin-top:80px"><div class="c-tl__i is-done"><div class="c-tl__d">listopad</div><div class="c-tl__dot"></div><h4>Pilot</h4></div><div class="c-tl__i is-now"><div class="c-tl__d">15. 12.</div><div class="c-tl__dot"></div><h4>Teď</h4></div><div class="c-tl__i"><div class="c-tl__d">5. 1.</div><div class="c-tl__dot"></div><h4>Start</h4></div><div class="c-tl__i"><div class="c-tl__d">leden</div><div class="c-tl__dot"></div><h4>Scénář</h4></div><div class="c-tl__i"><div class="c-tl__d">únor</div><div class="c-tl__dot"></div><h4>Vyhodnocení</h4></div></div></div>'''
write('katalog','K2-komponenty.html',page(kat(k2,'Katalog · 2/4','Komponenty: text, čísla, data'),'K2',CSS))

# 03 výuka
k3=f'''<div class="slide sec-teal" style="height:auto;padding:0;display:block;margin-top:0">
<h2>Srovnání A / B</h2><div class="demo c-compare"><div><div class="c-compare__h"><span class="c-letter">A</span><h3>Workshop</h3></div><ul><li class="p">Celý tým najednou</li><li class="m">Půl dne mimo pobočku</li></ul></div><div><div class="c-compare__h"><span class="c-letter c-letter--on">B</span><h3>15 minut týdně</h3></div><ul><li class="p">Bez výpadku</li><li class="m">Potřebuje pevný čas</li></ul></div></div>
<h2>Ano / Ne</h2><div class="demo c-dodont"><div class="c-dd--yes"><div class="c-dd__h">{ICO('hotovo','c-ico--s')}Takhle ano</div><div class="c-dd__ex" style="min-height:0">„Rozumím. Co by pro vás bylo v&nbsp;pohodě?“</div></div><div class="c-dd--no"><div class="c-dd__h">{ICO('varovani','c-ico--s')}Takhle ne</div><div class="c-dd__ex" style="min-height:0">„To je u&nbsp;nás standard.“</div></div></div>
<h2>Kvíz: otázka a řešení</h2><p class="d">Dva slidy za sebou. Otázka bez zvýraznění, řešení s&nbsp;třídou is-reveal: správná odpověď plné písmeno, ostatní ztlumené.</p>
<div class="demo" style="display:grid;grid-template-columns:1fr 1fr;gap:64px"><div><div class="lab">Otázka</div><ul class="c-quiz" style="grid-template-columns:1fr"><li><span class="c-letter">A</span><span>Nabídnu slevu</span></li><li class="is-correct"><span class="c-letter">B</span><span>Zeptám se, co bude chtít vědět</span></li></ul></div>
<div><div class="lab">Řešení (.is-reveal)</div><ul class="c-quiz is-reveal" style="grid-template-columns:1fr"><li><span class="c-letter">A</span><span>Nabídnu slevu</span></li><li class="is-correct"><span class="c-letter">B</span><span>Zeptám se, co bude chtít vědět</span></li></ul></div></div>
<h2>Varianty rozhodnutí</h2><p class="d">2–3 varianty, doporučená má plné písmeno, štítek „Doporučeno“ a plochu paper. Stav návrhu je štítek v&nbsp;pásmu kickeru (.s-status), ne pod titulkem.</p>
<div class="demo c-options" style="height:420px"><div class="c-opt"><div class="c-opt__top"><span class="c-letter">A</span></div><h3 class="c-opt__t">Celá síť hned</h3><ul><li class="p">nejrychlejší dopad</li><li class="m">chybí 6&nbsp;mentorů</li></ul><div class="c-opt__facts">8&nbsp;regionů</div></div><div class="c-opt is-rec"><div class="c-opt__top"><span class="c-letter">B</span><span class="c-chip c-chip--info">Doporučeno</span></div><h3 class="c-opt__t">Pilot ve&nbsp;2&nbsp;regionech</h3><ul><li class="p">mentoři stačí</li><li class="m">o&nbsp;kvartál později</li></ul><div class="c-opt__facts">2&nbsp;regiony</div></div><div class="c-opt"><div class="c-opt__top"><span class="c-letter">C</span></div><h3 class="c-opt__t">Odložit</h3><ul><li class="p">žádné náklady</li><li class="m">ztráta tempa</li></ul><div class="c-opt__facts">start Q2</div></div></div>
<h2>Modelový rozhovor</h2><div class="demo c-dialog"><div><span class="who">Klient</span><span class="say">Teď na to nemám.</span><span class="note"></span></div><div class="is-key"><span class="who b">Bankéř</span><span class="say">Kolik by bylo v&nbsp;pohodě?</span><span class="note">Zeptej se: skutečná obava</span></div></div>
<h2>Úkol a citát</h2><div class="demo" style="display:grid;grid-template-columns:1fr 1fr;gap:96px;align-items:start"><dl class="c-props"><div><dt>Čas</dt><dd>15 minut</dd></div><div><dt>Forma</dt><dd>Dvojice</dd></div><div><dt>Výstup</dt><dd>Jedna věta, která fungovala</dd></div></dl>
<figure class="c-quote"><blockquote>„Námitku si můžu zkusit desetkrát.“</blockquote><figcaption><b>Bankéřka, Brno</b>říjen 2026</figcaption></figure></div>
<h2>Ikony</h2><p class="d">Jen sada assets/Ikony, přebarvená na&nbsp;barvu sekce nebo ink. Bez barevných kruhů. Velikost 40 / 56 px; dlaždice 96 px jen v&nbsp;seznamu s&nbsp;ikonami.</p>
<div class="demo" style="display:flex;gap:40px;align-items:center;color:var(--teal-text)">{''.join(ICO(n) for n in ['lide','skoleni','chat','otazka','cil','kalendar','graf-rust','stit','kniha','telefon','hotovo','tok'])}</div>
<div class="demo" style="display:grid;grid-template-columns:1fr 1fr;gap:64px"><div class="c-ico-row"><span class="c-ico-tile">{ICO('skoleni')}</span><div><h4 class="c-h4">Ikona v&nbsp;seznamu</h4><p class="c-small">Dlaždice 96 px v&nbsp;tónu sekce.</p></div></div><div class="c-ico-row"><span class="c-ico-tile">{ICO('chat')}</span><div><h4 class="c-h4">Max. 4 položky</h4><p class="c-small">Datové slidy bez ikon.</p></div></div></div>
</div>'''
write('katalog','K3-vyuka.html',page(kat(k3,'Katalog · 3/4','Komponenty pro výuku'),'K3',CSS))

# 04 assety
V='../assets-v2'
tv=''.join(f'<div style="text-align:center"><div style="height:200px;display:grid;place-items:center;color:var(--blue)">{open(N+'/assets-v2/tvary/'+n+'.svg').read().replace('<svg ','<svg style="height:160px;width:160px" ')}</div><div class="c-meta">{n}</div></div>' for n in ['kruh','ctvrtkruh','pulkruh','pilulka','sikma-pilulka','ctverec','dva-kruhy','oblouk'])
vz=''.join(f'<div><img src="{V}/vzory/{c}-{f}.svg" style="width:100%;border-radius:8px"><div class="c-meta mt-1">{c}-{f}</div></div>' for c in ['roh','pilulka','oblouk'] for f in ['modra','teal','navy'])
il=lambda sec,shape,o,ow,ox,oy: f'<div class="c-illu sec-{sec}" style="height:420px"><div class="sh {shape}"></div><img class="obj" src="{obj(o)}" style="left:{ox}px;top:{oy}px;width:{ow}px"></div>'
k4=f'''<div class="slide" style="height:auto;padding:0;display:block">
<h2>Tvary George</h2><p class="d">Osm tvarů jako SVG s&nbsp;currentColor (assets-v2/tvary). Na poli vždy ve&nbsp;světlejším odstínu téže barvy, nikdy dva tvary různých barev.</p>
<div class="demo" style="display:grid;grid-template-columns:repeat(8,1fr);gap:16px">{tv.replace('<img','<img onload="" ')}</div>
<h2>Vzory pozadí</h2><p class="d">Tři kompozice × tři pole (assets-v2/vzory). Tvar drží pravou třetinu, levé dvě třetiny jsou pro text. Pro bannery bez 3D objektu.</p>
<div class="demo" style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">{vz}</div>
<h2>Panel ilustrace</h2><p class="d">Pole + jeden tvar + jeden 3D objekt George. Objekt stojí na hmotě tvaru, ne v&nbsp;rohu. Max. jeden panel na plochu.</p>
<div class="demo" style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">
<div class="c-illu sec-blue" style="height:420px;--sec:var(--blue);--sec-shape:var(--blue-shape)"><div class="sh sh-q-tl" style="right:0;bottom:0;width:340px;height:340px"></div><img class="obj" src="{obj('lupa')}" style="left:150px;top:60px;width:340px"></div>
<div class="c-illu" style="height:420px;--sec:var(--teal);--sec-shape:var(--teal-shape)"><div class="sh sh-circle" style="left:150px;top:70px;width:280px;height:280px"></div><img class="obj" src="{obj('kalendar-hotovo')}" style="left:150px;top:60px;width:300px"></div>
<div class="c-illu" style="height:420px;--sec:var(--navy);--sec-shape:var(--navy-shape)"><div class="sh sh-pill" style="left:40px;top:150px;width:520px;height:200px;transform:rotate(-30deg)"></div><img class="obj" src="{obj('stit-hotovo')}" style="left:170px;top:50px;width:300px"></div></div>
<h2>Postavy</h2><p class="d">Na jedné ploše jen jeden ilustrační styl: buď 3D objekt George, nebo postava. Česlav (realistický) jen v&nbsp;obsahu o&nbsp;Česlavovi; tři pózy jsou nově vyříznuté do průhledného PNG (assets-v2/postavy). Stylizovaný bankéř jen jako průvodce adaptací, nikdy vedle Česlava.</p>
<div class="demo" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px">
<div class="c-illu" style="height:560px;--sec:var(--teal);--sec-shape:var(--teal-shape)"><div class="sh sh-circle" style="left:-80px;bottom:-120px;width:420px;height:420px"></div><img class="obj" src="{A}/Postavy/ceslav-portret.png" style="left:20px;bottom:0;width:380px"></div>
<div class="c-illu" style="height:560px;background:var(--paper)"><img class="obj" src="../assets-v2/postavy/ceslav-tablet-pruhledne.png" style="left:50%;transform:translateX(-50%);top:40px;height:620px"></div>
<div class="c-illu" style="height:560px;background:var(--paper)"><img class="obj" src="../assets-v2/postavy/ceslav-zkrizene-ruce-pruhledne.png" style="left:50%;transform:translateX(-50%);top:40px;height:620px"></div>
<div class="c-illu" style="height:560px;--sec:var(--navy);--sec-shape:var(--navy-shape)"><div class="sh sh-q-tl" style="right:0;bottom:0;width:300px;height:300px"></div><img class="obj" src="../assets-v2/postavy/ceslav-otevrene-dlane-pruhledne.png" style="left:50%;transform:translateX(-50%);top:40px;height:620px"></div>
</div>
<div class="demo" style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px" class="c-meta"><div class="c-meta">Portrét · citát, úvod</div><div class="c-meta">S&nbsp;tabletem · zadání nácviku</div><div class="c-meta">Zkřížené ruce · shrnutí</div><div class="c-meta">Otevřené dlaně · otázka</div></div>
<h2>Foto a mockup</h2><p class="d">Fotka v&nbsp;rámečku 8 px s&nbsp;čtvrtkruhem v&nbsp;barvě sekce v&nbsp;rohu. Mockup George na světlé ploše paper, nikdy na barevném poli s&nbsp;dalším tvarem.</p>
<div class="demo" style="display:grid;grid-template-columns:2fr 1fr;gap:24px">
<div class="c-photo" style="height:520px">[Fotografie 16:9]<div class="tab" style="width:140px;height:140px"></div></div>
<div style="height:520px;background:var(--paper);border-radius:8px;position:relative;overflow:hidden"><img src="{A}/Mockupy/george-telefon.png" style="position:absolute;left:50%;transform:translateX(-50%);top:40px;height:560px"></div></div>
</div>'''
write('katalog','K4-assety.html',page(kat(k4,'Katalog · 4/4','Assety: tvary, vzory, ilustrace, foto'),'K4',CSS))
print('ok')
