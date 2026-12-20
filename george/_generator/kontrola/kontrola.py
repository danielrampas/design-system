"""Automatická kontrola George design systému (dřív FutureBanker v2). Spuštění: python3 kontrola.py
Vyrenderuje všechny HTML v layouty/onepagery/formaty/katalog/loga přes headless Chrome (Playwright)
a ověří pravidla z GUIDE.md. Vrací kód 1, když něco neprojde."""
import os,sys,re,glob,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from measure import N,run
SC={'F01':0.33,'F02':0.33,'F03':0.33,'F04':0.5,'F05':0.5,'F06':0.62,'F07':0.5}
files=[f for s in ['layouty','onepagery','formaty','katalog','loga'] for f in sorted(glob.glob(f'{N}/{s}/*.html'))]
r=run(files)
res=[]
def check(name,bad,detail=''):
    res.append((name,len(bad)==0,len(bad),detail if bad else '')); 
txt=[(f,t) for f,d in r.items() for t in d['texts']]
check('R4 kontrast textu ≥ 4,5 : 1',[(f,t['t']) for f,t in txt if t['cr']<4.5],str([(f,t['t'],t['cr']) for f,t in txt if t['cr']<4.5][:5]))
bars=[(f,x) for f,d in r.items() for x in d.get('bars',[]) if x<3]
check('R4 datové prvky ≥ 3 : 1',bars,str(bars[:5]))
small=[(f,t['t'],t['fs']) for f,t in txt if (f.startswith('layouty') and t['fs']<24) or (f.startswith('onepagery') and t['fs']<18) or (f.startswith('formaty') and t['fs']*SC[f.split('/')[1][:3]]<11)]
check('R7 nejmenší písmo (slide 24, A4 18, formát 11 po zmenšení)',small,str(small[:5]))
check('R1 titulek max. 2 řádky',[f for f,d in r.items() if (d.get('titleLines') or 0)>2])
oob=[(f,x) for f,d in r.items() for x in d.get('oob',[])]
check('Text uvnitř plátna',oob,str(oob[:5]))
for k,exp in [('c-kicker',64),('c-title',118),('s-body',330),('s-foot',1006),('c-action',876)]:
    bad=[f for f,d in r.items() if f.startswith('layouty') and k in d['anchors'] and d['anchors'][k][1] not in (exp,) and not (k=='s-body' and f.split('/')[1][:3] in ('L07','L13','L17')) and not (k=='c-kicker' and f.startswith('layouty/L01'))]
    check(f'R1 pevné pásmo {k} (y {exp})',bad,str(bad))
sizes=sorted({round(t['fs']) for f,t in txt if f.startswith('layouty')})
check('R2 velikosti písma na slidech jen ze škály',[s for s in sizes if s not in (24,28,30,32,34,40,55,56,64,72,116,120,128,144,280)],str(sizes))
c=open(N+'/components-v2.css').read()
check('R9 žádné literální písmo v CSS',re.findall(r'font:\s*\d{3}\s+\d+px',c))
check('R9 žádné HEX barvy v components-v2.css',re.findall(r'#[0-9a-fA-F]{6}\b',c))
sp=[int(n) for v in re.findall(r'(?:margin|padding|gap|top|left|right|bottom)[\w-]*:([^;}]+)',c) for n in re.findall(r'(-?\d+)px',v)]
check('R3 mezery v CSS v kroku 4 px (mimo 1–2px linky a osu 73)',[v for v in sp if v%4 and abs(v)>2 and v!=73])
w=max(len(x[0]) for x in res)
for n,ok,cnt,det in res: print(f"{'OK ' if ok else 'CHYBA'}  {n.ljust(w)}  {'' if ok else cnt} {det}")
print(f"\n{sum(1 for x in res if x[1])}/{len(res)} kontrol prošlo · {len(files)} souborů")
sys.exit(0 if all(x[1] for x in res) else 1)
