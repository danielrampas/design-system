from common import *
L={}
LOGO_E=f'{A}/Loga/erste-group-bila.png'; MARK_T=f'{A}/Loga/sit-mark-teal.png'; MARK_W=f'{A}/Loga/sit-mark-bila.png'

L['L01-titul-split']=f'''<div class="slide" style="padding:0;display:grid;grid-template-columns:1120px 800px">
 <div style="padding:64px 96px 72px;display:flex;flex-direction:column">
  <img src="{MARK_T}" style="width:64px;height:64px">
  <div style="margin-top:auto">
   <div class="c-kicker">Síť · Retail Learning &amp; Development</div>
   <h1 class="c-cover mt-4" style="max-width:900px">Námitky klienta bez&nbsp;stresu</h1>
   <p class="c-lead" style="margin-top:36px;max-width:800px">Školení pro bankéře poboček: jak námitku poznat, pojmenovat a&nbsp;proměnit v&nbsp;další krok.</p>
  </div>
  <div style="display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:64px;margin-top:72px;padding-top:24px;border-top:1px solid var(--line)">
   <div><div class="c-meta">Pro koho</div><div class="c-h4 mt-1">Bankéři G11</div></div>
   <div><div class="c-meta">Kdy</div><div class="c-h4 mt-1">9. 12. 2026</div></div>
   <div><div class="c-meta">Lektor</div><div class="c-h4 mt-1">Daniel Rampas</div></div>
  </div>
 </div>
 <div class="c-illu c-illu--bleed field-blue">
  <div class="sh sh-q-tl" style="right:0;bottom:0;width:640px;height:640px"></div>
  <img class="obj" src="{obj('chat-otazka')}" style="left:150px;top:300px;width:560px">
  <img src="{LOGO_E}" style="position:absolute;right:96px;top:64px;height:72px">
 </div>
</div>'''

L['L02-titul-pole']=f'''<div class="slide field field-blue" style="padding:64px 96px 72px">
 <div class="sh sh-half-l" style="right:-0px;top:140px;width:560px;height:800px"></div>
 <img src="{obj('graf-sloupce')}" style="position:absolute;right:150px;top:300px;width:560px;z-index:2">
 <div class="c-kicker">Výsledky sítě · 4. čtvrtletí 2026</div>
 <h1 class="c-cover" style="margin-top:auto;max-width:1050px">Co nám řekla data za&nbsp;podzim</h1>
 <p class="c-lead" style="margin-top:36px;max-width:900px">Přehled pro regionální ředitele. 18 slidů, 25 minut.</p>
 <img src="{LOGO_E}" style="height:72px;margin-top:96px;align-self:flex-start">
</div>'''

agenda=[('Proč klient namítá','Tři nejčastější důvody z&nbsp;praxe','10 min'),('Model POTVRĎ – ZEPTEJ SE – NAVRHNI','Struktura odpovědi na&nbsp;každou námitku','20 min'),('Nácvik ve dvojicích','Pět situací z&nbsp;pobočky, střídání rolí','35 min'),('Nácvik s&nbsp;Česlavem','Individuálně, s&nbsp;okamžitou zpětnou vazbou','20 min'),('Co si odnesu','Jedna věc, kterou zítra udělám jinak','5 min')]
li=''.join(f'<li style="grid-template-columns:88px 1fr 160px"><div><h4>{a}</h4><p>{b}</p></div><span class="c-meta ta-r">{c}</span></li>' for a,b,c in agenda)
L['L03-agenda']=f'''<div class="slide sec-teal">
 <div class="grid12" style="flex:1">
  <div style="grid-column:1/span 4;display:flex;flex-direction:column">
   <div class="c-kicker">Program</div>
   <h1 class="c-title">Co nás dnes čeká</h1>
   <div style="margin-top:auto;margin-bottom:8px"><div class="c-kpi__v num tx-sec">90<small>min</small></div><div class="c-small" style="margin-top:12px">včetně 10min přestávky</div></div>
  </div>
  <ol class="c-nlist" style="grid-column:6/span 7;align-self:center">{li}</ol>
 </div>
 {foot('Námitky klienta · školení G11','2')}
</div>'''

L['L04-predel']=f'''<div class="slide field field-teal" style="padding:64px 96px 72px">
 <div class="sh sh-pill" style="right:-160px;bottom:140px;width:980px;height:380px;transform:rotate(-30deg)"></div>
 <img src="{obj('chat-napad')}" style="position:absolute;right:200px;bottom:170px;width:540px;z-index:2">
 <div class="c-kicker">Část 2 ze 4</div>
 <h1 class="c-section" style="margin-top:auto;max-width:1000px">Model odpovědi na&nbsp;námitku</h1>
 <p class="c-lead" style="margin-top:36px;max-width:820px">Tři kroky, které fungují u&nbsp;hypotéky, pojištění i&nbsp;investic.</p>
</div>'''

cols=[('chat','Potvrď','Klientovi dáme najevo, že jeho obavu slyšíme. Nehodnotíme ji a&nbsp;neopravujeme.','„Rozumím, že splátka je pro vás důležitá.“'),('otazka','Zeptej se','Jednou otázkou zjistíme, co je za námitkou skutečně. Většinou to není cena.','„Co přesně vás na tom znepokojuje?“'),('cil','Navrhni','Nabídneme jeden konkrétní další krok, ne celý produkt.','„Spočítáme spolu dvě varianty splátky?“')]
c=''.join(f'<div class="c-col">{ICO(ic,'tx-sec','margin-bottom:28px;display:block')}<h3>{h}</h3><p style="min-height:124px">{p}</p><div style="margin-top:44px;padding-top:20px;border-top:1px solid var(--line)"><div class="c-meta">Věta pro klienta</div><p class="c-body" style="margin-top:12px;font-weight:500;color:var(--ink)">{q}</p></div></div>' for ic,h,p,q in cols)
L['L05-tri-sloupce']=f'''<div class="slide sec-teal">
 <div class="c-kicker">Model odpovědi</div>
 <h1 class="c-title">Na každou námitku odpovídáme ve&nbsp;stejných třech krocích</h1>
 <div class="s-body"><div class="c-cols" style="--n:3">{c}</div>
 <div class="c-action mt-auto"><b>Další krok</b><span>Model si vyzkoušíme ve&nbsp;dvojicích na&nbsp;pěti situacích z&nbsp;pobočky.</span></div></div>
 {foot('Námitky klienta · školení G11','6')}
</div>'''

L['L06-kpi']=f'''<div class="slide">
 <div class="c-kicker">Česlav · pilot G11</div>
 <h1 class="c-title">Česlav už slouží k&nbsp;nácviku, další krok je pravidelnost</h1>
 <div class="s-body">
  <div style="display:grid;grid-template-columns:3fr 1.1fr;gap:64px">
   <div class="c-kpis">
    <div class="c-kpi"><div class="c-kpi__v">745</div><div class="c-kpi__l">bankéřů vyzkoušelo</div><div class="c-kpi__n">30. 9.–15. 10. 2026</div></div>
    <div class="c-kpi"><div class="c-kpi__v">613</div><div class="c-kpi__l">vedlo delší rozhovor</div><div class="c-kpi__n">alespoň 5 výměn</div></div>
    <div class="c-kpi c-kpi--focus"><div class="c-kpi__v">23<small>%</small></div><div class="c-kpi__l">se vrátilo i&nbsp;jiný den</div><div class="c-kpi__n">141 z&nbsp;613 bankéřů</div></div>
   </div>
   <div><div class="c-meta" style="padding-bottom:16px;border-bottom:2px solid var(--ink)">Nejčastější témata</div><ul class="c-list c-list--s"><li style="border-top:0">Level Up a&nbsp;námitky</li><li>Navolávání schůzek</li><li>Majetkové pojištění</li></ul></div>
  </div>
  <div class="c-action mt-auto"><b>Rozhodnutí</b><span>Od ledna běží nácvik s&nbsp;Česlavem v&nbsp;každém regionu jednou týdně.</span></div>
 </div>
 {foot('Zdroj: PromethistAI Studio, n = 613','Česlav · 4')}
</div>'''

L['L07-hero-cislo']=f'''<div class="slide sec-navy">
 <div class="c-kicker">Námitky v&nbsp;praxi</div>
 <div class="s-body" style="margin-top:0;display:grid;grid-template-columns:1fr 1fr;gap:96px;align-items:center">
  <div><div class="c-hero-n">3&nbsp;z&nbsp;5</div><div class="c-h3 mt-4">námitek se netýká ceny</div></div>
  <div style="border-top:2px solid var(--ink);padding-top:32px">
   <p class="c-body">Za&nbsp;námitkou „je to drahé“ je nejčastěji nejistota: klient nerozumí, co platí, nebo neví, jestli to potřebuje teď.</p>
   <p class="c-small" style="margin-top:28px">Proto se nejdřív ptáme, až potom počítáme.</p>
  </div>
 </div>
 {foot('Zdroj: rozbor 120 nahrávek nácviku, říjen 2026','Námitky · 3',ex=True)}
</div>'''

svg=columns_svg(['Q1','Q2','Q3','Q4'],[('2025','var(--chart-rest)',[42,48,51,53]),('2026','var(--chart-1)',[47,56,63,71])],w=1100,h=520)
L['L08-graf']=f'''<div class="slide">
 <div class="c-kicker">Výsledky · Hypotéky</div>
 <h1 class="c-title">Ve&nbsp;4. čtvrtletí rostou sjednané hypotéky nejrychleji za&nbsp;dva roky</h1>
 <div class="s-body" style="display:grid;grid-template-columns:1100px 1fr;gap:96px;align-items:start">
  <div><div class="c-legend"><span><i style="background:var(--chart-rest)"></i>2025</span><span><i style="background:var(--chart-1)"></i>2026</span><span style="margin-left:auto;color:var(--ink-3)">tis. smluv</span></div>{svg}</div>
  <div class="c-kpis" style="grid-auto-flow:row"><div class="c-kpi c-kpi--focus" style="padding-right:0"><div class="c-kpi__v">+34<small>%</small></div><div class="c-kpi__l">meziročně ve&nbsp;Q4</div><p class="c-small mt-3">Růst táhne refinancování a&nbsp;první bydlení do&nbsp;35 let. Ve&nbsp;Q1 čekáme zpomalení.</p></div></div>
 </div>
 {foot('Zdroj: reporting sítě 2025–2026','Hypotéky · 7',ex=True)}
</div>'''

rows=[('Hypotéka','Splátka je moc vysoká','Ukázat dvě varianty fixace','4,2'),('Pojištění','Nic se mi nestane','Příběh klienta z&nbsp;regionu','3,1'),('Investice','Bojím se ztráty','Graf kolísání v&nbsp;čase','3,8'),('Spoření','Teď na to nemám','Začít od 500 Kč','2,6')]
tr=''.join(f'<tr{" class=\"is-focus\"" if i==1 else ""}><td>{a}</td><td>{b}</td><td>{c}</td><td class="r">{d}</td></tr>' for i,(a,b,c,d) in enumerate(rows))
L['L09-tabulka']=f'''<div class="slide">
 <div class="c-kicker">Námitky podle produktu</div>
 <h1 class="c-title">U&nbsp;pojištění zvládáme námitky nejhůř, tam začneme</h1>
 <div class="s-body"><table class="c-table"><thead><tr><th style="width:18%">Produkt</th><th style="width:30%">Nejčastější námitka</th><th>Co funguje</th><th class="r" style="width:14%">Hodnocení 1–5</th></tr></thead><tbody>{tr}</tbody></table>
 <div class="c-action mt-auto"><b>Další krok</b><span>V&nbsp;lednu přidáme do&nbsp;Česlava scénář pro majetkové pojištění.</span></div></div>
 {foot('Zdroj: hodnocení lektorů po nácviku, n = 214','Námitky · 9',ex=True)}
</div>'''

L['L10-srovnani']=f'''<div class="slide">
 <div class="c-kicker">Formát nácviku</div>
 <h1 class="c-title">Krátký týdenní nácvik vychází lépe než jeden dlouhý workshop</h1>
 <div class="s-body"><div class="c-compare">
  <div><div class="c-compare__h"><span class="c-letter">A</span><h3>Workshop 1× za&nbsp;čtvrtletí</h3></div><ul><li class="p">Celý tým najednou, společné téma</li><li class="m">Půl dne mimo pobočku</li><li class="m">Za měsíc si pamatujeme málo</li></ul></div>
  <div><div class="c-compare__h"><span class="c-letter c-letter--on">B</span><h3>15 minut každý týden</h3></div><ul><li class="p">Bez výpadku na pobočce</li><li class="p">Návyk, ne jednorázová akce</li><li class="m">Potřebuje pevný čas v&nbsp;kalendáři</li></ul></div>
 </div>
 <div class="c-action mt-auto"><b>Rozhodnutí</b><span>Od ledna zavádíme variantu B ve&nbsp;všech regionech.</span></div></div>
 {foot('Námitky klienta · návrh pro G11','10')}
</div>'''

st=[('01','Nominace','Zájem, rozhovor s&nbsp;manažerem','září','is-done'),('02','Společný základ','Silné stránky a&nbsp;aspirace','říjen','is-done'),('03 · teď','Volba cesty','Leadership, nebo byznys','listopad','is-now'),('04','Individuální plán','Priorita a&nbsp;měřitelný cíl','prosinec',''),('05','Rozvoj v&nbsp;praxi','6 měsíců s&nbsp;mentorem','2027','')]
s=''.join(f'<div class="c-step {c}"><div class="c-step__n">{n}</div><h4>{h}</h4><p>{p}</p><div class="c-step__m">{m}</div></div>' for n,h,p,m,c in st)
L['L11-proces']=f'''<div class="slide">
 <div class="c-kicker">Talenty sítě</div>
 <h1 class="c-title">Cesta talentu má pět kroků, teď jsme ve&nbsp;třetím</h1>
 <div class="s-body"><div class="c-steps" style="--n:5;margin-top:24px">{s}</div>
 <div class="c-action mt-auto"><b>Další krok</b><span>Do 12. 12. potvrdí každý talent zvolenou cestu se&nbsp;svým mentorem.</span></div></div>
 {foot('Zdroj: HR, program Talenty sítě 2026/27','11',ex=True)}
</div>'''

tl=[('listopad','Pilot G11','745 bankéřů, 6 týdnů','is-done'),('15. 12.','Pevný čas na&nbsp;pobočce','Vedoucí potvrdí slot','is-now'),('5. 1.','Start ve&nbsp;všech regionech','15 minut týdně',''),('leden','Scénář pojištění','Nový obsah v&nbsp;Česlavovi',''),('únor','Vyhodnocení','Návratnost na&nbsp;G11','')]
t=''.join(f'<div class="c-tl__i {c}"><div class="c-tl__d">{d}</div><div class="c-tl__dot"></div><h4>{h}</h4><p>{p}</p></div>' for d,h,p,c in tl)
L['L12-harmonogram']=f'''<div class="slide sec-teal">
 <div class="c-kicker">Harmonogram</div>
 <h1 class="c-title">Do&nbsp;všech regionů se dostaneme 5. ledna</h1>
 <div class="s-body"><div class="c-tl" style="--n:5;margin-top:var(--s8)">{t}</div>
 <div class="c-action mt-auto"><b>Co potřebujeme</b><span>Do&nbsp;15.&nbsp;12. potvrdit pevný čas nácviku na&nbsp;každé pobočce.</span></div></div>
 {foot('Česlav · plán zavedení 2026/27','12',ex=True)}
</div>'''

L['L13-citat']=f'''<div class="slide sec-teal">
 <div class="c-kicker">Hlas z&nbsp;pobočky</div>
 <div class="s-body" style="margin-top:0;display:grid;grid-template-columns:1fr 600px;gap:112px;align-items:center">
  <figure class="c-quote"><blockquote>„Nejvíc mi pomohlo, že si námitku můžu zkusit desetkrát, než ji uslyším od&nbsp;klienta“</blockquote>
  <figcaption><b>Bankéřka, pobočka v&nbsp;Brně</b>rozhovor po&nbsp;pilotu, říjen 2026</figcaption></figure>
  <div class="c-illu" style="height:760px"><div class="sh sh-circle" style="left:-140px;bottom:-140px;width:520px;height:520px"></div><img class="obj" src="{A}/Postavy/ceslav-portret.png" style="left:0;bottom:0;width:600px"></div>
 </div>
 {foot('Pilot Česlav, rozhovory s&nbsp;bankéři','13',ex=True)}
</div>'''

L['L14-statement']=f'''<div class="slide field field-navy" style="padding:64px 96px 72px">
 <div class="sh sh-q-tl" style="right:0;bottom:0;width:420px;height:420px"></div>
 <div class="c-kicker">Hlavní myšlenka</div>
 <h1 class="c-display" style="margin-top:auto;margin-bottom:24px;max-width:1380px;position:relative;z-index:2">Klient si nepamatuje produkt, ale jak&nbsp;se u&nbsp;nás cítil</h1>
</div>'''

notes=[('Zůstatek','První údaj na kartě účtu, klient ho hledá jako první.'),('Rychlá platba','Hlavní akce je vždy dole, palcem dosažitelná.'),('Navigace','Spodní lišta se nemění; v&nbsp;nácviku na ni odkazujeme názvem.')]
nl=''.join(f'<li><div><h4>{a}</h4><p>{b}</p></div></li>' for a,b in notes)
hs=''.join(f'<span style="position:absolute;left:{x}px;top:{y}px;width:56px;height:56px;border-radius:50%;background:var(--blue);color:#fff;font:var(--t-label);font-weight:700;line-height:56px;text-align:center;z-index:3">{i}</span>' for i,(x,y) in enumerate([(560,250),(560,520),(560,850)],1))
L['L15-obrazovka']=f'''<div class="slide">
 <div class="grid12" style="flex:1">
  <div style="grid-column:1/span 6;position:relative;margin-top:-64px;margin-bottom:-44px;background:var(--paper)">
   <img src="{A}/Mockupy/george-telefon.png" style="position:absolute;left:190px;top:80px;height:930px">{hs}
  </div>
  <div class="s-stack" style="grid-column:8/span 5">
   <div class="c-kicker">George · přehled účtu</div>
   <h1 class="c-title c-title--s">Na&nbsp;přehledu ukazujeme tři místa</h1>
   <ol class="c-nlist" style="margin-top:56px">{nl}</ol>
   {foot('Snímek: George, testovací účet','15',auto=True)}
  </div>
 </div>
</div>'''

L['L16-ano-ne']=f'''<div class="slide sec-teal">
 <div class="c-kicker">Formulace</div>
 <h1 class="c-title">Námitku nejdřív potvrdíme, nevyvracíme ji</h1>
 <div class="s-body"><div class="c-dodont">
  <div class="c-dd--yes"><div class="c-dd__h">{ICO('hotovo','c-ico--s')}Takhle ano</div><div class="c-dd__ex">„Rozumím, že vás výše splátky znepokojuje. Co by pro vás byla ještě v&nbsp;pohodě?“</div><p class="c-dd__why">Klient cítí, že ho posloucháme, a&nbsp;sám nám řekne hranici.</p></div>
  <div class="c-dd--no"><div class="c-dd__h">{ICO('varovani','c-ico--s')}Takhle ne</div><div class="c-dd__ex">„To není drahé, to je u&nbsp;nás standard.“</div><p class="c-dd__why">Klient slyší, že se mýlí. Rozhovor se uzavírá.</p></div>
 </div></div>
 {foot('Námitky klienta · školení G11','16')}
</div>'''

L['L17-cviceni']=f'''<div class="slide sec-teal">
 <div class="c-kicker">Cvičení 2 · ve dvojicích</div>
 <div class="s-body mt-3"><div class="c-task">
  <div><h1 class="c-title" style="margin-top:0">Odpovězte na&nbsp;námitku „Teď na to nemám“</h1>
   <ul class="c-bullets" style="margin-top:56px"><li>Jeden je klient, druhý bankéř. Po&nbsp;5 minutách role prohoďte.</li><li>Bankéř použije všechny tři kroky: potvrď, zeptej se, navrhni.</li><li>Klient si zapíše, která věta ho posunula dál.</li></ul>
   <div class="c-card mt-6"><div class="c-meta">Karta situace č. 2</div><p class="c-body" style="margin-top:12px">Klientka, 34 let, nájem v&nbsp;Praze. Zajímá ji stavební spoření pro syna, ale „teď na to nemá“.</p></div></div>
  <dl class="c-props"><div><dt>Čas</dt><dd>15 minut</dd></div><div><dt>Forma</dt><dd>Dvojice, střídání rolí</dd></div><div><dt>Pomůcky</dt><dd>Karta situace č. 2</dd></div><div><dt>Výstup</dt><dd>Jedna věta, která fungovala</dd></div></dl>
 </div></div>
 {foot('Námitky klienta · školení G11','17')}
</div>'''

L['L18-kviz']=f'''<div class="slide">
 <div class="c-kicker">Otázka do pléna</div>
 <h1 class="c-title">Klient řekne „Musím se poradit s&nbsp;manželkou“. Co uděláte?</h1>
 <div class="s-body"><ul class="c-quiz is-reveal">
  <li><span class="c-letter">A</span><span>Nabídnu slevu, když podepíše dnes</span></li>
  <li class="is-correct"><span class="c-letter">B</span><span>Zeptám se, co bude manželka chtít vědět</span></li>
  <li><span class="c-letter">C</span><span>Pošlu mu nabídku e-mailem a&nbsp;čekám</span></li>
  <li><span class="c-letter">D</span><span>Domluvím schůzku pro oba</span></li></ul>
  <div class="c-action mt-auto"><b>Správně B</b><span>Otázka odhalí skutečnou obavu. D je dobrý druhý krok.</span></div></div>
 {foot('Námitky klienta · školení G11','18')}
</div>'''

dl=[('Klient','Hypotéku teď řešit nechci, sazby jsou pořád vysoko.','',''),('Bankéř','Rozumím, sazby teď sleduje hodně lidí.','Potvrď',''),('Bankéř','Co by se muselo stát, abyste do&nbsp;toho šel?','Zeptej se: skutečná obava','is-key'),('Klient','Asi kdyby splátka byla pod 18 tisíc.',''),('Bankéř','Spočítáme spolu dvě varianty a&nbsp;uvidíte, kde jsme.','Navrhni jeden krok','')]
d=''.join(f'<div class="{k}"><span class="who{" b" if w=="Bankéř" else ""}">{w}</span><span class="say">{s_}</span><span class="note">{n}</span></div>' for w,s_,n,*rest in dl for k in [rest[0] if rest else ''])
L['L19-rozhovor']=f'''<div class="slide sec-teal">
 <div class="c-kicker">Modelový rozhovor · hypotéka</div>
 <h1 class="c-title">Jedna otázka změní „ne“ na&nbsp;konkrétní číslo</h1>
 <div class="s-body"><div class="c-dialog">{d}</div></div>
 {foot('Scénář pro nácvik, upraveno podle nahrávek pilotu','19')}
</div>'''

L['L20-foto-text']=f'''<div class="slide sec-navy" style="padding:0;display:grid;grid-template-columns:900px 1fr">
 <div class="c-photo" style="border-radius:0">[Fotografie z&nbsp;pobočky, 900 × 1080]<div class="tab"></div></div>
 <div class="s-stack s-pad">
  <div class="c-kicker">Pobočka nového typu · Plzeň</div>
  <h1 class="c-title c-title--s">Bez přepážek je bankéř u&nbsp;klienta o&nbsp;minutu dřív</h1>
  <ul class="c-list" style="margin-top:56px"><li>Klient čeká vsedě u&nbsp;stolu, ne ve&nbsp;frontě</li><li>Bankéř přichází s&nbsp;tabletem</li><li>Hotovost řeší vkladomat</li></ul>
  {foot('Zdroj: pilot Plzeň, říjen 2026','20',ex=True,auto=True)}
 </div>
</div>'''

nx=[('Nácvik s&nbsp;Česlavem 1× týdně v&nbsp;každém regionu','od 5. 1. 2027'),('Nový scénář: námitky u&nbsp;majetkového pojištění','do 15. 12.'),('Vyhodnocení návratnosti na&nbsp;G11','únor 2027')]
n=''.join(f'<li style="grid-template-columns:88px 1fr 220px"><h4>{a}</h4><span class="c-meta ta-r">{b}</span></li>' for a,b in nx)
L['L21-zaver']=f'''<div class="slide" style="padding:0;display:grid;grid-template-columns:720px 1fr">
 <div class="c-illu c-illu--bleed field-blue" style="color:#fff;padding:64px 96px 72px;display:flex;flex-direction:column">
  <div class="sh sh-circle" style="right:-200px;bottom:-200px;width:560px;height:560px"></div>
  <div class="c-kicker" style="color:#fff">Shrnutí</div>
  <h1 class="c-title mt-5" style="position:relative;z-index:2">Děkujeme. Tohle bude dál</h1>
  <img src="{LOGO_E}" style="height:72px;margin-top:auto;align-self:flex-start;position:relative;z-index:2">
 </div>
 <div class="s-stack s-pad">
  <div class="c-kicker">Další kroky</div>
  <ol class="c-nlist mt-8">{n}</ol>
  <div style="margin-top:auto;display:grid;grid-template-columns:1fr 1fr;gap:48px;padding-top:24px;border-top:1px solid var(--line)">
   <div><div class="c-meta">Kontakt</div><div class="c-h4 mt-1">Daniel Rampas</div><div class="c-small">Head of Retail Education</div></div>
   <div><div class="c-meta">Materiály</div><div class="c-h4 mt-1">Intranet › Síť › Future Lab</div></div>
  </div>
 </div>
</div>'''


L['L22-trychtyr']=f'''<div class="slide">
 <div class="c-kicker">Česlav · výsledek pilotu</div>
 <h1 class="c-title">Česlava zkusilo 745&nbsp;bankéřů, návyk zatím chybí</h1>
 <div class="s-body"><div class="grid12" style="height:466px">
  <div class="c-funnel" style="--max:745;grid-column:1/span 7">
   <div class="c-funnel__row"><div class="c-funnel__v">745</div><div><div class="c-funnel__l">vyzkoušelo</div><div class="c-funnel__bar" style="--n:745"></div></div></div>
   <div class="c-funnel__row"><div class="c-funnel__v">613</div><div><div class="c-funnel__l">delší rozhovor (5+&nbsp;výměn)<em>82&nbsp;%</em></div><div class="c-funnel__bar" style="--n:613"></div></div></div>
   <div class="c-funnel__row is-caution"><div class="c-funnel__v">141</div><div><div class="c-funnel__l">vrátili se jiný den<em>23&nbsp;%</em></div><div class="c-funnel__bar" style="--n:141"></div></div></div>
  </div>
  <div class="c-hero c-hero--caution" style="grid-column:9/span 4">
   <div class="c-hero__v">23<small>%</small></div>
   <div class="c-hero__l">vrátili se jiný den</div>
   <div class="c-hero__n">141 z&nbsp;613 · cíl je 50&nbsp;%</div>
   <div class="c-hero__goal" style="--v:23%;--t:50%"><i></i><b></b></div>
   <span class="c-chip c-chip--warn">Hodnota s&nbsp;výhradou</span>
  </div>
 </div>
 <div class="c-action mt-auto"><b>Další krok</b><span>Od ledna 10&nbsp;minut nácviku na každé týdenní poradě pobočky.</span></div></div>
 {foot('Zdroj: PromethistAI Studio, 30.&nbsp;9.–15.&nbsp;10.&nbsp;2026','Česlav · 22')}
</div>'''

L['L23-rozhodnuti']=f'''<div class="slide">
 <div class="c-kicker">Česlav · rozhodnutí</div>
 <span class="c-chip c-chip--warn s-status">Návrh k&nbsp;ověření směru</span>
 <h1 class="c-title">Doporučujeme nejdřív pilot ve&nbsp;dvou regionech</h1>
 <div class="s-body"><div class="c-options" style="height:466px">
  <div class="c-opt"><div class="c-opt__top"><span class="c-letter">A</span></div><h3 class="c-opt__t">Celá síť hned</h3><ul><li class="p">nejrychlejší dopad</li><li class="m">chybí 6&nbsp;mentorů</li></ul><div class="c-opt__facts">8&nbsp;regionů · start leden</div></div>
  <div class="c-opt is-rec"><div class="c-opt__top"><span class="c-letter">B</span><span class="c-chip c-chip--info">Doporučeno</span></div><h3 class="c-opt__t">Pilot ve&nbsp;2&nbsp;regionech</h3><ul><li class="p">mentoři stačí</li><li class="p">data v&nbsp;březnu</li><li class="m">celá síť o&nbsp;kvartál později</li></ul><div class="c-opt__facts">2&nbsp;regiony · start leden</div></div>
  <div class="c-opt"><div class="c-opt__top"><span class="c-letter">C</span></div><h3 class="c-opt__t">Odložit</h3><ul><li class="p">žádné náklady teď</li><li class="m">ztráta tempa</li></ul><div class="c-opt__facts">start Q2</div></div>
 </div>
 <div class="c-action mt-auto"><b>Pro G11</b><span>Schválit variantu B do 4.&nbsp;12.</span></div></div>
 {foot('Česlav · pilot','23')}
</div>'''

for k,v in L.items(): write('layouty',k+'.html',page(v,k))
print(len(L))
