# George design systém — pravidla použití

**Stav:** George design systém (do 20. 12. 2026 „FutureBanker v2“ nebo „FutureBanker ČS“) je **výchozí** ze tří samostatných design systémů pro prezentace, one-pagery, thumbnaily, záhlaví a bannery Retail Education (síť / ČS Future Lab). Další dva jsou **FutureBanker Tmavý** a **FutureBanker Světlý**. **Než se začne tvořit, AI se zeptá, ve kterém designu** materiál chceš (George, FutureBanker Tmavý, nebo FutureBanker Světlý); když odpověď nepřijde, použije George a napíše to. Tenhle průvodce platí pro George. Obsahuje vylepšení a rozhodnutí D1–D8.

Historie změn a měření: `AUDIT-LOG.md`. Přehled souborů: `README.md`.

## 1. Rychlý start (5 kroků)
1. Vyber layout z tabulky v sekci 7 a zkopíruj jeho HTML z `layouty/` (nebo uprav generátor `_generator/layouts.py`).
2. Připoj Inter, `tokens-v2.css` a `components-v2.css`. Nové styly piš jen z tokenů (`var(--…)`).
3. Titulek = celá věta se závěrem, max. 2 řádky (~45–60 znaků na celou šířku, ~35 v půlovém panelu).
4. Vymyšlená čísla označ v patičce štítkem **Ukázková data** (`foot(..., ex=True)`).
5. Před předáním spusť `python3 _generator/kontrola/kontrola.py` — musí projít 14/14 (sekce 13).

## 2. Rozhodnutí (28. 11. a 20. 12. 2026)
Daniel: „Nech to vše jako jeden MAIN návrh. Jednej sám, pokud máš na mě otázku, doporuč nejlepší variantu a tu rovnou udělej.“ Otevřené otázky z kola 2 jsou proto rozhodnuté takto:

| # | Otázka | Rozhodnutí | Proč |
|---|---|---|---|
| D1 | v2 jako paralelní návrh, nebo hlavní systém? | **v2 = MAIN.** FutureBanker Light je archiv. Skill `futurebanker-design-system` ukazuje na v2. | Dva živé systémy by vedly ke smíšeným materiálům. v2 prošel 10 koly měření, Light ne. *Překonáno 20. 12. 2026 rozhodnutím D8.* |
| D2 | Barva podle sekce, nebo podle významu? | **Podle sekce:** modrá úvod a fakta, teal výuka a praxe, navy vedení a data. Význam nese slovo a jediný signál (oranžová = výhrada). | Na slidu zůstane jeden akcent, posluchač ví, kde v materiálu je. Významová trojice barev dělala „duhu“ (audit kolo 1). |
| D3 | Odvozené barvy a Inter 600 bez schválení brandu? | **Platí.** Teal, navy a tvarové odstíny jsou odvozené z brandových barev a změřené proti WCAG (sekce 4). | Všechny textové páry ≥ 4,5 : 1, datové prvky ≥ 3 : 1. Doporučení: poslat `K1-zaklady` brand týmu ČS na vědomí (neblokuje použití); případná změna odstínu = změna 1 tokenu. |
| D4 | Jak používat postavy? | **3D objekty George jsou hlavní ilustrace.** Česlav (realistický) jen v obsahu o Česlavovi. Na jedné ploše nikdy postava a 3D objekt zároveň. Stylizovaný bankéř jen jako průvodce adaptací, nikdy vedle Česlava. | Míchání fotorealistické postavy se stylizovaným 3D je nejsilnější „AI“ signál, který zbýval. |
| D5 | Česlav na černém pozadí? | **Vyříznuto** do průhledného PNG (`assets-v2/postavy/*-pruhledne.png`), originály beze změny. Póza = funkce: portrét citát a úvod, tablet zadání nácviku, zkřížené ruce shrnutí, otevřené dlaně otázka. | Vyříznutí bez lemu ověřené na bílé, paper i teal. Bez nich by šla použít jen jedna póza. |
| D6 | Logo Future Lab chybí | **Logo Erste Group** zastupuje Future Lab (Daniel 28. 11.). Mark sítě jen v lockupu nebo na thumbnailu. | Až bude logo Future Lab, vymění se soubor, pravidla zůstávají. |
| D7 | Ukázková data | **Štítek „Ukázková data“** v patičce všude, kde čísla nejsou skutečná. | Vzorové slidy se kopírují; vymyšlené číslo nesmí odejít jako fakt. |
| D8 | Jeden systém, nebo tři? (20. 12. 2026) | **Tři samostatné systémy:** George (výchozí, tento průvodce), FutureBanker Tmavý a FutureBanker Světlý. Než se začne tvořit, AI se zeptá, ve kterém designu. Přejmenování a úklid, design beze změny; názvy souborů a tříd zůstávají. | Daniel 20. 12. 2026: „Udělej je samostatně. Všechny 3.“, „Výchozí bude George“, „než se začne něco tvořit, tak se má AI zeptat, ve kterém designu to chce udělat“. |

## 3. Principy
1. **Jedna myšlenka na plochu.** Titulek je celá věta se závěrem.
2. **Jeden akcent na plochu.** Barva sekce zvýrazní jednu věc. Oranžová jen pro výhradu.
3. **Bez karet a stínů.** Obsah stojí na linkách; plocha `paper` jen pro lištu závěru, kartu situace a doporučenou variantu.
4. **Dekorace = pole + jeden tvar George + jeden 3D objekt.** Žádné přechody, záře ani ikonové kruhy.
5. **Výuka má vlastní komponenty** (kvíz, rozhovor, cvičení, ano/ne, obrazovka, varianty).

## 4. Barvy a kontrast
| Sekce | Pole | Tvar na poli | Text na bílé | Světlá plocha | Použití |
|---|---|---|---|---|---|
| Modrá | #2870ED | #4A8EF0 | #135EE2 | #E9F1FE | úvod, fakta |
| Teal | #017273 | #02A3A4 | #017273 | #E3F2F2 | výuka, praxe |
| Navy | #1C425C | #245375 | #1C425C | #E6EDF3 | vedení, data |

| Pár | Kontrast | Smí |
|---|---|---|
| ink #0D1B2A na bílé | 17,4 : 1 | vše |
| ink-2 #44576A / ink-3 #5F6F80 na bílé | 7,5 / 5,3 : 1 | text, ink-3 min. 24 px |
| ink-3 na paper | 4,76 : 1 | meta na liště |
| bílá na modré / teal / navy | 4,53 / 5,74 / 10,6 : 1 | text na poli; na modré nikdy ztlumeně |
| signál #B14321 na bílé / signal-soft | 5,68 / 4,83 : 1 | výhrada, štítek |
| graf: chart-1 / chart-2 / chart-rest | 4,53 / 5,74 / 3,32 : 1 | sloupce, pruhy, osa (≥ 3 : 1) |
| tvarové odstíny (#4A8EF0, #02A3A4) | 3,3 / 3,1 : 1 | jen tvar, nikdy text |

## 5. Písmo
Inter (optická velikost, `cv11`, `ss03`; čísla `tnum`).

**Slide (px, pt = px/2) — 16 stupňů, nic mezi nimi:** hero 280/600 · display 144/700 · section 128/700 · kpi 120/600 · cover 116/700 · title 72/700 · kpi-s 72/600 · quote 64/500 · title-s 56/700 · h3 40/700 · lead 34/400 · h4 32/700 · body 32/400 · label 30/600 · small 28/400 · meta 24/600. Minimum 24 px.

**Tisk A4 (1240 × 1754 px, 150 dpi, 1 px = 0,48 pt):** p-title 60/700 · p-kpi 60/600 · p-h2 28/700 · p-lead 23 · p-body 21 (10 pt) · p-label 20/600 · p-small 19 · p-meta 18/600 (8,6 pt, minimum).

## 6. Mřížka a pevná pásma
Slide 1920 × 1080, okraje 96 px, 12 sloupců, mezera 32 px. Pevná pásma obsahového slidu:

| Prvek | y (px) |
|---|---|
| kicker | 64 |
| titulek (2 řádky, i když je jen 1) | 118–274 |
| tělo | od 330 |
| lišta závěru | 876 |
| patička | 1006 |

Mezery jen z tokenů `--s1…--s12` (8px krok), uvnitř komponent krok 4 px. Rádius 4 px (štítek, písmeno) a 8 px (panel, foto). Dělené slidy: `.s-stack` + `.s-pad`.

## 7. Výběr layoutu
| Kód | Layout | Kdy |
|---|---|---|
| L01 | Titul split | Úvod školení: název, podtitul, lektor, datum. 3D objekt vpravo na poli. |
| L02 | Titul pole | Prezentace dat nebo vedení: celé pole + objekt. |
| L03 | Agenda | Číslovaný program s časy a celkovou délkou. |
| L04 | Předěl | Začátek kapitoly; barva pole = barva sekce. |
| L05 | Tři sloupce | Model/postup ve 3 krocích s větou pro klienta. |
| L06 | KPI | 3 čísla na lince + boční seznam + rozhodnutí. |
| L07 | Hero číslo | Jedno silné číslo a jeho výklad. |
| L08 | Graf | Sloupcový graf + jedna klíčová změna. |
| L09 | Tabulka | Srovnání položek, jeden zvýrazněný řádek. |
| L10 | Srovnání A/B | Dvě varianty, plusy/minusy, rozhodnutí. |
| L11 | Proces | 4–5 kroků se stavem (hotovo / teď / čeká). |
| L12 | Harmonogram | Časová osa milníků a co potřebujeme. |
| L13 | Citát | Hlas bankéře/klienta + portrét. |
| L14 | Statement | Jedna myšlenka přes celou plochu (max. 1× za prezentaci). |
| L15 | Obrazovka | Mockup George s očíslovanými místy. |
| L16 | Ano / Ne | Správná a špatná formulace s vysvětlením. |
| L17 | Cvičení | Zadání, karta situace, čas, forma, výstup. |
| L18 | Kvíz | Otázka se 4 odpověďmi; řešení na dalším slidu (.is-reveal). |
| L19 | Rozhovor | Modelový dialog s poznámkami lektora. |
| L20 | Foto + text | Fotka z praxe a tři body. |
| L21 | Závěr | Poděkování, další kroky, kontakt, logo. |
| L22 | Trychtýř | Úbytek přes kroky (Funnel) + hero číslo s výhradou + další krok. |
| L23 | Rozhodnutí | Varianty A/B/C (DecisionOptions), doporučená varianta, stav návrhu, žádost. |

Typické školení: L01 → L03 → (L04 → L05 / L16 / L19 → L17 / L18) × kapitoly → L21. Datová prezentace: L02 → L06 / L07 → L08 / L09 / L22 → L10 / L23 → L21.

## 8. Komponenty (`components-v2.css`)
- **Kostra:** `.slide`, `.sec-teal` / `.sec-navy`, `.s-body`, `.s-foot`, `.s-stack`, `.s-pad`, `.s-status`, `.field-*`, utility `.mt-1…mt-12`, `.ta-r`.
- **Text:** `c-kicker`, `c-title` (`--s`), `c-cover`, `c-section`, `c-display`, `c-hero-n`, `c-lead`, `c-body`, `c-small`, `c-meta`.
- **Čísla:** `c-kpis` / `c-kpi` (`--focus`, `--s`), **`c-hero`** (HeroMetric, `--caution`, `__goal`).
- **Data:** `c-table` (`is-focus`), graf `columns_svg()` + `c-legend`, **`c-funnel`** (`is-focus`, `is-caution`, převod v `<em>`).
- **Závěr:** `c-action` (`--caution`). Max. 1 na slide, vždy na y 876.
- **Seznamy a proces:** `c-nlist`, `c-bullets`, `c-list`, `c-steps` (`is-done`, `is-now`), `c-tl`.
- **Výuka:** `c-compare`, **`c-options` / `c-opt`** (DecisionOptions, `is-rec`), `c-dodont`, `c-quiz` (`is-reveal`), `c-dialog` (`is-key`), `c-task`, `c-props`, `c-quote`, `c-card` (jen karta situace).
- **Štítky a ikony:** `c-chip --info/--ok/--warn/--solid` (jen stav), `c-ico` (inline SVG, 56/40 px), `c-ico-tile` jen v seznamu.

## 9. Assety a postavy
- **Tvary George** (`assets-v2/tvary`, 8 SVG) a **vzory** (`assets-v2/vzory`, 9 pozadí). Tvar ve světlejším odstínu téže barvy, vždy přesahuje okraj.
- **3D objekty:** jeden na plochu, stojí na tvaru, nikdy u čísel.
- **Postavy:** viz D4 a D5. Česlav: `assets/Postavy/ceslav-portret.png`, `ceslav-neutralni.png` a nové `assets-v2/postavy/ceslav-{tablet,zkrizene-ruce,otevrene-dlane}-pruhledne.png`.
- **Foto:** rámeček 8 px, čtvrtkruh v barvě sekce v rohu. **Mockup George** na ploše paper s čísly 56 px.

## 10. Logo
- Bílé logo **vždy na barevném poli**. Lockup: mark sítě + linka 2 px (50 % bílé) + logo banky.
- Ochranná zóna = ½ výšky loga. Minimum: **48 px na slidu, 32 px zobrazené velikosti na webu a v e-mailu, 8 mm (48 px) v tisku A4.**
- Umístění: titul vpravo nahoře na poli, závěr vlevo dole, banner vlevo dole; obsahové slidy bez loga.
- Nikdy: černá destička na bílé, logo přes fotku nebo přechod, efekty, dvě loga banky vedle sebe.

## 11. Formáty a one-pagery
| Kód | Formát | Rozměr | Zobrazeno | Min. písmo |
|---|---|---|---|---|
| F01a–c | Thumbnail videa | 1280 × 720 | ~1/3 | 36 px |
| F02 | Kurz 1 : 1 | 1080 × 1080 | ~1/3 | 36 px |
| F03 | Pozvánka 4 : 5 | 1080 × 1350 | ~1/3 | 36 px |
| F04 | Hlavička e-mailu | 1200 × 400 | 1/2 | 24 px |
| F05 | Banner intranetu | 1920 × 600 | 1/2 | 24 px |
| F06 | Záhlaví dokumentu | 1240 × 200 | tisk | 18 px |
| F07 | Příspěvek Teams | 1200 × 675 | 1/2 | 24 px |

One-pagery: **OP1 Briefing** (modrá), **OP2 Tahák** (teal), **OP3 Report** (navy), A4 1240 × 1754 px, tisková škála `--p-*`.

Od 7. 12. 2026 přibyly **OP4 Rozhodnutí** a **OP5 Průvodce** (styl one-pagerů s mapou kroků, oddíl 15).

## 12. Pravidla z auditu (R1–R10)
Každé pravidlo vzniklo z měření v jednom kole auditu (`AUDIT-LOG.md`) a platí pro všechna další.

- **R1 Pevná pásma.** Kicker 64, titulek 118 (vždy rezervované 2 řádky), tělo 330, lišta 876, patička 1006. Titulek se nezmenšuje ručně: když se nevejde, zkrať větu nebo použij `.c-title--s` v panelu do 6 sloupců.
- **R2 Jen stupně škály.** Žádné `font-size` mimo 16 slidových a 8 tiskových tokenů. Mezistupně (26, 27, 29 px) nejsou hierarchie, ale šum.
- **R3 Krok 8, uvnitř komponent 4.** Mezery jen z `--s*`. Geometrie, která se odvozuje (osa časové osy), se počítá z rozměrů, ne odhadem.
- **R4 Kontrast se měří, ne odhaduje.** Text ≥ 4,5 : 1, datové prvky (sloupec, pruh, osa) ≥ 3 : 1 proti své ploše. Tvarové odstíny nikdy nenesou text.
- **R5 Graf = tokeny + přímé popisky.** Barvy grafu jen přes `var(--chart-*)`, minulost šedě, aktuální v barvě sekce, výhrada v signálu. Hodnota u sloupce, bez mřížky a legendy navíc.
- **R6 Stav nesmí posunout obsah.** Zvýraznění (doporučeno, aktuální, správně) mění barvu nebo plochu, ne rozměr v toku (`box-shadow` místo silnější linky). Řešení kvízu až na dalším slidu.
- **R7 Velikost podle zobrazení.** Písmo formátu se počítá na velikost, ve které ho člověk uvidí: min. 11 px po zmenšení, v tisku min. 8,6 pt.
- **R8 Jeden ilustrační styl na plochu.** Buď 3D objekt, nebo postava. Asset s neprůhledným pozadím se nepoužije, dokud není vyříznutý. Logo nikdy pod minimem zobrazené velikosti.
- **R9 Nic, co už je token nebo třída.** Žádné HEX, literální písmo ani ruční okraj, pokud existuje token nebo utilita. Mrtvý kód se maže hned.
- **R10 Před předáním `kontrola.py`.** Automatická kontrola musí projít 14/14; PNG se navíc projdou okem (zarovnání, přetečení, „AI“ dekor).

## 13. Kontrolní seznam před předáním
- [ ] `python3 _generator/kontrola/kontrola.py` → 14/14 OK
- [ ] Titulky čtené za sebou dávají příběh
- [ ] Na každém slidu jeden akcent a nejvýš jedna lišta závěru
- [ ] Čísla česky (`23 %`, `141 z 613`), procenta sedí s počty
- [ ] Ukázková data označená, skutečná data mají zdroj v patičce
- [ ] Žádný slide nemíchá postavu a 3D objekt
- [ ] Logo jen na titulu a závěru, na poli, nad minimem

## 14. Ukázková data
Vymyšlená čísla vždy se štítkem **Ukázková data** v patičce (`foot(..., ex=True)` → `.ex`). Před publikací štítek odstraňte a doplňte zdroj.

## 15. One-pagery s mapou kroků (OP4, OP5, od 7. 12. 2026)
Styl vznikl na dvou interních one-pagerech: rozhodovacím podkladu pro core team a taháku pro business partnery. Šablony `onepagery/OP4-rozhodnuti.html` a `onepagery/OP5-pruvodce.html`, náhledy v `onepagery/nahledy/`.

**Kostra (A4 1240 × 1754 px, okraje 72 px):**
1. **Záhlaví na tmavém poli** (`--navy` #0b2545, kruh `--navy-2` #13315c přesahuje vpravo nahoře): štítek publika vlevo (modrá pilulka), útvar a autor vpravo, titulek jako otázka nebo závěr (52–62 px / 800), lead se zvýrazněnou klíčovou otázkou.
2. **Mapa 4 zastávek** v záhlaví: čísla v bílých kruzích 48 px na lince, pod každým název bloku a podtitulek. Mapa je obsah stránky, čtenář ví, kde je.
3. **Čtyři číslované bloky** shodné s mapou: tmavý kruh 40 px + nadpis bloku jako celá věta (28 px / 700).
4. **Závěr**: tmavá karta se zadáním k rozhodnutí a zaškrtávacími volbami (OP4), nebo světlá výzva „Na první schůzku“ (OP5).
5. **Patička**: zdroje dat vlevo, štítek „Interní“ vpravo; u vymyšlených čísel „Ukázková data“.

**Barvy:** noční modrá pro záhlaví a čísla bloků, brandová modrá #2870ED / #135EE2 pro variantu A a aktivní krok, zelená #09786a pro doporučenou variantu B a „minimum“ (stejná vizuální váha jako A, doporučení nese štítek a věta „Proč doporučujeme“). Text ink #0D1B2A, ink-2 #44576A, ink-3 #5F6F80, linky #D9E1EA, plocha paper #F4F7FB, stejně jako v tokenech v2.

**Pravidla:**
- Jedna strana se přečte za 2 minuty. Každý blok má jednu myšlenku a jeden typ vizualizace (srovnávací tabulka, osa skupin se závorkami, tabulka přínosu, checklist, tok, vidlička, schody).
- Varianty se popisují férově: stejné řádky (hlavní cíl, koho, jak, co sledujeme, silná a slabší stránka), doporučení až pod tabulkou s jedním důvodem.
- Poučení / kontext je „tiché“ (rámeček s linkou, šedý text), varianty a rozhodnutí dominují.
- Každé číslo musí jít zopakovat ze zdrojů v patičce; postup výpočtu je pod tabulkou („Jak jsme počítali“).
- Obsah se vejde na A4 bez přetečení (kontrola: `.body` nesmí mít scroll, žádný prvek pod spodní hranou `.a4`).
- Nejmenší písmo 18 px (pravidlo R7 kontroly) a kontrast textu aspoň 4,5:1 (R4). Na modrých a zelených plochách je i doplňkový text bílý, ne zeslabený.

**Odchylka od tokenů v2:** noční modrá #0b2545 a zelená #09786a zatím nejsou tokeny v `tokens-v2.css` (v2 má navy #1C425C a teal #017273). OP4 a OP5 je mají ve vlastním `:root`. Otevřený bod: rozhodnout, zda je převzít jako tokeny (`--night`, `--green`), nebo one-pagery převést na navy a teal z v2.

