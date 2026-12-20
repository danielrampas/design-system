from common import *
LOGO=f'{A}/Loga/erste-group-bila.png'
CSS='''.a4{width:1240px;height:1754px;position:relative;background:#fff;overflow:hidden;display:flex;flex-direction:column}
.a4 .pad{padding:0 88px}
.a4 .k{font:var(--p-label);display:flex;gap:8px;align-items:center}
.a4 .k::before{content:"";width:14px;height:14px;border-radius:3px;background:currentColor}
.a4 h1{font:var(--p-title);letter-spacing:-.032em;text-wrap:balance}
.a4 h2{font:var(--p-h2);letter-spacing:-.01em}
.a4 p,.a4 li{font:var(--p-body)}
.a4 .meta{font:var(--p-meta);color:var(--ink-3)}
.a4 .kp{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;border-top:2px solid var(--ink)}
.a4 .kp>div{padding:20px 20px 0 0}.a4 .kp>div+div{padding-left:20px;border-left:1px solid var(--line)}
.a4 .kp .v{font:var(--p-kpi);letter-spacing:-.04em;font-feature-settings:"tnum"}
.a4 .kp .l{font:var(--p-label);margin-top:8px}.a4 .kp .x{font:var(--p-small);color:var(--ink-2);margin-top:2px}
.a4 .ft{margin-top:auto;margin-bottom:44px;border-top:1px solid var(--line);padding-top:16px;display:flex;justify-content:space-between;font:var(--p-meta);font-weight:400;color:var(--ink-3)}
.a4 table{width:100%;border-collapse:collapse}
.a4 th{font:var(--p-meta);color:var(--ink-2);text-align:left;padding:0 16px 8px 0;border-bottom:2px solid var(--ink)}
.a4 td{font:var(--p-small);padding:12px 16px 12px 0;border-bottom:1px solid var(--line);vertical-align:top}
.a4 td:first-child{font-weight:600}
.a4 .bl li{padding-left:24px;position:relative;margin-bottom:8px}.a4 .bl li::before{content:"";position:absolute;left:2px;top:.62em;width:9px;height:9px;border-radius:2px;background:var(--sec)}
'''
# OP1 briefing
op1=f'''<div class="a4 slide" style="width:1240px;height:1754px;padding:0">
<div class="field field-blue" style="position:relative;overflow:hidden;padding:56px 88px 64px">
 <div class="sh sh-circle" style="right:-100px;top:-100px;width:440px;height:440px"></div>
 <img src="{obj('kalendar-hotovo')}" style="position:absolute;right:70px;top:70px;width:300px;z-index:2">
 <img src="{LOGO}" style="height:48px">
 <div class="k" style="margin-top:88px">One pager · Síť · listopad 2026</div>
 <h1 style="margin-top:16px;max-width:780px">Nácvik s&nbsp;Česlavem zavádíme do&nbsp;všech regionů</h1>
 <p style="margin-top:20px;max-width:720px;font:var(--p-lead)">Pro vedoucí poboček: co pilot ukázal, co se mění od&nbsp;ledna a&nbsp;co od&nbsp;vás potřebujeme.</p>
</div>
<div class="pad" style="margin-top:56px;display:flex;flex-direction:column;flex:1">
 <div class="kp"><div><div class="v">745</div><div class="l">bankéřů vyzkoušelo</div><div class="x">30. 9.–15. 10. 2026</div></div><div><div class="v">613</div><div class="l">vedlo delší rozhovor</div><div class="x">alespoň 5 výměn</div></div><div><div class="v tx-sec">23&#8239;%</div><div class="l">se vrátilo i&nbsp;jiný den</div><div class="x">141 z&nbsp;613</div></div></div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:56px;margin-top:52px">
  <div><h2>Co jsme zjistili</h2><p style="margin-top:12px">Bankéři nejčastěji trénují námitky u&nbsp;Level Up a&nbsp;navolávání schůzek. Krátký nácvik s&nbsp;okamžitou zpětnou vazbou funguje lépe než dlouhé moduly.</p><p style="margin-top:12px">Bez připomenutí od&nbsp;manažera se vrací jen každý čtvrtý.</p></div>
  <div><h2>Co se mění od&nbsp;ledna</h2><ul class="bl mt-2"><li>15 minut nácviku jednou týdně v&nbsp;každém regionu</li><li>Nový scénář pro majetkové pojištění</li><li>Manažer dostává týdenní přehled svého týmu</li></ul></div>
 </div>
 <div class="c-action" style="margin-top:44px;padding:24px 28px;gap:24px"><b style="font:var(--p-label);font-weight:700">Co od vás</b><span style="font:var(--p-body)">Do 15. 12. určete na pobočce jeden pevný čas v&nbsp;týdnu pro nácvik a&nbsp;pošlete ho regionálnímu koordinátorovi.</span></div>
 <h2 style="margin-top:52px">Harmonogram</h2>
 <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:16px">
  <div style="border-top:3px solid var(--ink);padding-top:12px"><div class="meta">listopad</div><div style="font:var(--p-label);margin-top:4px">Pilot G11</div></div>
  <div style="border-top:3px solid var(--blue);padding-top:12px"><div class="meta tx-sec">do 15. 12.</div><div style="font:var(--p-label);margin-top:4px">Pevný čas na&nbsp;pobočce</div></div>
  <div style="border-top:3px solid var(--line);padding-top:12px"><div class="meta">5. 1. 2027</div><div style="font:var(--p-label);margin-top:4px">Start ve&nbsp;všech regionech</div></div>
  <div style="border-top:3px solid var(--line);padding-top:12px"><div class="meta">únor</div><div style="font:var(--p-label);margin-top:4px">Vyhodnocení na&nbsp;G11</div></div>
 </div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:56px;margin-top:52px;padding-top:20px;border-top:1px solid var(--line)"><div><div class="meta">Kontakt</div><div style="font:var(--p-label)">Daniel Rampas, Head of Retail Education</div></div><div><div class="meta">Více</div><div style="font:var(--p-label)">Intranet › Síť › Future Lab › Česlav</div></div></div>
 <div class="ft"><span>Zdroj: PromethistAI Studio, n = 613 · Retail Learning &amp; Development</span><span>Interní · 1/1</span></div>
</div></div>'''

obj_rows=[('„Je to moc drahé.“','Co přesně vám na ceně vadí, měsíční splátka, nebo celková částka?'),('„Musím se poradit doma.“','Co bude doma chtít vědět? Připravím vám to na jednu stránku.'),('„U jiné banky to mám levněji.“','Porovnáme to spolu, ať víte, co za cenu dostáváte.'),('„Teď na to nemám.“','Kolik by bylo v&nbsp;pohodě? Začít jde i od&nbsp;500 Kč.'),('„Nic se mi nestane.“','Co by se stalo, kdyby auto týden nejezdilo?')]
tr=''.join(f'<tr><td style="width:34%">{a}</td><td>{b}</td></tr>' for a,b in obj_rows)
steps=[('1','Potvrď','Dej najevo, že obavu slyšíš.','„Rozumím, že…“'),('2','Zeptej se','Jednou otázkou najdi skutečný důvod.','„Co přesně…?“'),('3','Navrhni','Nabídni jeden konkrétní krok.','„Spočítáme spolu…?“')]
st=''.join(f'<div style="border-top:3px solid var(--teal);padding-top:16px"><div class="meta tx-sec">Krok {n}</div><h2 style="margin-top:8px;font:var(--p-h2)">{h}</h2><p style="margin-top:8px;color:var(--ink-2)">{p}</p><p style="margin-top:8px;font-weight:600">{q}</p></div>' for n,h,p,q in steps)
op2=f'''<div class="a4 slide sec-teal" style="width:1240px;height:1754px;padding:0">
<div class="pad" style="padding-top:64px;display:grid;grid-template-columns:1fr 260px;gap:40px;align-items:end">
 <div><div class="k tx-sec">Tahák · Námitky klienta</div><h1 style="margin-top:16px">Tři kroky, které fungují u&nbsp;každé námitky</h1></div>
 <div class="c-illu field-teal" style="height:260px"><div class="sh sh-q-tl" style="right:0;bottom:0;width:220px;height:220px"></div><img class="obj" src="{obj('chat-napad')}" style="left:20px;top:20px;width:220px"></div>
</div>
<div class="pad mt-6" style="display:flex;flex-direction:column;flex:1">
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:28px">{st}</div>
 <h2 style="margin-top:56px">Pět nejčastějších námitek a&nbsp;první věta</h2>
 <table style="margin-top:16px"><thead><tr><th>Klient říká</th><th>Bankéř odpoví</th></tr></thead><tbody>{tr}</tbody></table>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:52px">
  <div style="border:2px solid var(--teal);border-radius:8px;padding:24px 28px"><div style="font:var(--p-label);font-weight:700;color:var(--teal-text)">Takhle ano</div><p style="margin-top:12px;font-weight:500">„Rozumím. Co by pro vás byla ještě v&nbsp;pohodě?“</p></div>
  <div style="border:1px solid var(--line);border-radius:8px;padding:24px 28px"><div style="font:var(--p-label);font-weight:700;color:var(--signal)">Takhle ne</div><p style="margin-top:12px;font-weight:500">„To není drahé, to je u&nbsp;nás standard.“</p></div>
 </div>
 <h2 style="margin-top:52px">Tři otázky, které otevírají rozhovor</h2>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:16px">
  <div style="border-top:1px solid var(--line);padding-top:16px"><div class="meta tx-sec">01</div><p style="margin-top:8px;font-weight:500">Co je pro vás teď nejdůležitější?</p></div>
  <div style="border-top:1px solid var(--line);padding-top:16px"><div class="meta tx-sec">02</div><p style="margin-top:8px;font-weight:500">Co by se muselo stát, abyste do&nbsp;toho šel?</p></div>
  <div style="border-top:1px solid var(--line);padding-top:16px"><div class="meta tx-sec">03</div><p style="margin-top:8px;font-weight:500">Kdo další bude rozhodovat?</p></div>
 </div>
 <div class="c-card" style="margin-top:44px;padding:24px 28px;display:grid;grid-template-columns:200px 1fr;gap:20px"><div class="meta" style="color:var(--teal-text)">Než půjdete za klientem</div><p>Vyzkoušejte si námitku třikrát s&nbsp;Česlavem. Zabere to 10 minut a&nbsp;zpětnou vazbu dostanete hned.</p></div>
 <div class="ft"><span>Námitky klienta · školení G11 · Retail Learning &amp; Development</span><span>Interní</span></div>
</div></div>'''

svg=columns_svg(['Praha','Střed','Sever','Jih','Východ','Morava'],[('Q3','var(--chart-rest)',[18,21,15,17,14,19]),('Q4','var(--navy)',[24,26,17,22,15,25])],w=1400,h=440)
reg=[('Praha','24','+33 %','4,1'),('Střed','26','+24 %','4,3'),('Sever','17','+13 %','3,6'),('Jih','22','+29 %','3,9'),('Východ','15','+7 %','3,4'),('Morava','25','+32 %','4,0')]
tr3=''.join(f'<tr><td>{a}</td><td style="text-align:right">{b}</td><td style="text-align:right">{c}</td><td style="text-align:right">{d}</td></tr>' for a,b,c,d in reg)
op3=f'''<div class="a4 slide sec-navy" style="width:1240px;height:1754px;padding:0">
<div class="field field-navy" style="padding:40px 88px;display:flex;justify-content:space-between;align-items:center"><div class="k">Měsíční report · Nácvik v&nbsp;síti · prosinec 2026</div><img src="{LOGO}" style="height:48px"></div>
<div class="pad" style="margin-top:56px;display:flex;flex-direction:column;flex:1">
 <h1 style="max-width:980px">Nácvik roste ve&nbsp;všech regionech, Východ zaostává</h1>
 <p style="margin-top:16px;color:var(--ink-2);font:var(--p-lead);max-width:900px">Přehled pro regionální ředitele. Čísla za&nbsp;Q4 2026 proti Q3.</p>
 <div class="kp" style="margin-top:44px"><div><div class="v">129</div><div class="l">nácviků týdně</div><div class="x">průměr Q4</div></div><div><div class="v">+25&#8239;%</div><div class="l">proti Q3</div><div class="x">všechny regiony</div></div><div><div class="v">3,9</div><div class="l">hodnocení lektorů</div><div class="x">škála 1–5</div></div><div><div class="v" style="color:var(--signal)">7&#8239;%</div><div class="l">růst na Východě</div><div class="x">nejméně v&nbsp;síti</div></div></div>
 <h2 style="margin-top:56px">Nácviky týdně podle regionu</h2>
 <div class="c-legend" style="font:var(--p-small);margin-top:16px;margin-bottom:8px"><span><i style="background:var(--chart-rest);width:14px;height:14px"></i>Q3</span><span><i style="background:var(--navy);width:14px;height:14px"></i>Q4</span></div>
 {svg}
 <div style="display:grid;grid-template-columns:1.2fr 1fr;gap:48px;margin-top:40px">
  <table><thead><tr><th>Region</th><th style="text-align:right">Q4</th><th style="text-align:right">Změna</th><th style="text-align:right">Hodnocení</th></tr></thead><tbody>{tr3}</tbody></table>
  <div><h2>Co z&nbsp;toho plyne</h2><ul class="bl mt-2"><li>Pevný týdenní čas funguje: regiony, které ho zavedly v&nbsp;říjnu, rostou nejrychleji.</li><li>Na Východě chybí koordinátor, od&nbsp;ledna ho doplníme.</li></ul></div>
 </div>
 <div class="ft"><span>Zdroj: PromethistAI Studio, reporting sítě · <b style="color:var(--signal)">Ukázková data</b></span><span>Interní · 1/1</span></div>
</div></div>'''
for k,v in {'OP1-briefing':op1,'OP2-tahak':op2,'OP3-report':op3}.items():
    write('onepagery',k+'.html',page(v,k,CSS,1240))
print('ok')
