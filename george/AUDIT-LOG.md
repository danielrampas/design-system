# FutureBanker v2 — sebeučící audit (10 kol)

> Od 20. 12. 2026 se FutureBanker v2 jmenuje **George design systém**. Audit níže je historický záznam pod původním názvem; „jediný hlavní systém“ nahradilo rozhodnutí D8 (tři samostatné systémy, výchozí George).

28. 11. 2026 · v2 je od tohoto dne **jediný hlavní (MAIN) design systém** pro materiály Retail Education. Původní FutureBanker Light zůstává beze změny jako archiv a reference.

Postup každého kola: zvolit fokus → změřit vyrenderované výstupy (Playwright + headless Chrome, skript `_generator/kontrola/`) a projít PNG okem → opravit → znovu vyrenderovat a ověřit → zapsat pravidlo do `GUIDE.md` (sekce 12, R1–R10). Každé další kolo už pracuje se všemi předchozími pravidly; kontrolní skript je kumuluje, takže se opravené chyby nemůžou vrátit.

## Souhrn

| Kolo | Fokus | Hlavní metrika před → po | Nové pravidlo |
|---|---|---|---|
| 1 | Konzistence | titulky > 2 řádky 2 → 0; různé začátky těla slidu 3 → 1 | R1 Pevná pásma |
| 2 | Typografie | velikosti písma na slidech 20 → 15; literální `font:` v CSS 23 → 0 | R2 Jen stupně škály |
| 3 | Mřížka a mezery | mezery v CSS mimo 4px krok 12 → 0 (+ 33 v generátorech) | R3 Krok 8, uvnitř komponent 4 |
| 4 | Barva a kontrast (WCAG) | text < 4,5 : 1 6 → 0; datové prvky < 3 : 1 14 → 0 | R4 Kontrast se měří |
| 5 | Datová vizualizace | chybějící komponenty 2 → 0 (Funnel, HeroMetric); HEX v grafech 6 → 0 | R5 Graf = tokeny + přímé popisky |
| 6 | Výukové komponenty | posun obsahu doporučené varianty 2 px → 0; kvíz 1 stav → 2 | R6 Stav nesmí posunout obsah |
| 7 | One-pagery a formáty | text pod prahem čitelnosti 46 → 0 | R7 Velikost podle zobrazení |
| 8 | Assety a logo | Česlav na černém pozadí 3 → 0; loga pod minimem 4 → 0 | R8 Jeden ilustrační styl na plochu |
| 9 | Kód a CSS | mrtvá pravidla 8 → 0; duplicitní bloky 2 → 0; inline `font-size` v generátorech 145 → 36 | R9 Nic, co už je token nebo třída |
| 10 | Dokumentace | automatické kontroly 0 → 14; rozhodnutí v GUIDE 0 → 7 | R10 Před předáním `kontrola.py` |

## Kolo 1 · Konzistence

**Nálezy.** Na 2 layoutech (L15, L20) měl titulek 3 řádky kvůli ručně zmenšenému písmu 64 px v půlovém panelu. Tělo slidu začínalo na třech různých místech (y 252, 330, 381) podle délky titulku, takže při listování obsah „skáče“. L03 měl titulek 80 px místo 72. Citát L13 neměl kicker ani patičku, jako jediný obsahový slide.

**Opravy.** Titulek dostal pevné pásmo 2 řádků (`min-height:2.16em`), tělo začíná vždy na y 330. Nový token `--t-title-s` (56 px) a třída `.c-title--s` pro panely do 6 sloupců. Zkrácené titulky L15 a L20. Nová kostra `.s-stack` / `.s-pad` a `foot(auto=True)` místo ručních `margin-top:auto`. L13 má kicker a patičku.

**Metrika.** Titulky > 2 řádky 2 → 0 · začátek těla 3 polohy → 1 (y 330) · kicker 64, titulek 118, lišta 876, patička 1006 na všech obsahových slidech.

**Pravidlo R1.**

## Kolo 2 · Typografie

**Nálezy.** Na slidech 20 různých velikostí písma (26, 27, 28 a 29 px vedle sebe), v `components-v2.css` 23 deklarací `font:` s čísly mimo tokeny. Hero číslo 300 px, statement 136 px a závěr 96 px byly ruční přepisy.

**Opravy.** Škála slidu 16 stupňů v tokenech (nové `--t-label` 30/600, `--t-quote` 64/500, `--t-hero` 280/600, display 168 → 144). Popisy 26–29 px sjednocené na `--t-small` 28 px, osy grafu na 24 px. Všechny komponenty čtou písmo z tokenů.

**Metrika.** Velikosti písma na slidech 20 → 15 (z toho 55 px je jednotka % v KPI, `.46em`) · literální písmo v CSS 23 → 0 · inline velikosti v layoutech 5 → 0.

**Pravidlo R2.**

## Kolo 3 · Mřížka a mezery

**Nálezy.** 12 hodnot mezer v CSS mimo 4px krok (6, 10, 14, 18, 22, 26, 30 px) a 33 dalších v generátorech. Kicker čtvereček 18 px, osa časové osy na y 76 px bez vazby na geometrii teček.

**Opravy.** Mezery přes tokeny `--s1…--s12`; uvnitř komponent povolen krok 4 px. Generátory srovnané na 8px krok (33 hodnot). Časová osa: výška data 48 + mezera 16 + půl tečky 10 → osa na 73 px přesně středem teček. Kicker čtvereček 16 px.

**Metrika.** Mezery v CSS mimo 4px krok 12 → 0 (zbývá jen vypočtená osa 73 px) · mimo 8px krok 33 → 18 (všechny zbývající jsou násobky 4 uvnitř komponent) · generátory 33 hodnot → 8px krok.

**Pravidlo R3.**

## Kolo 4 · Barva a kontrast (WCAG 2.2)

**Nálezy.** 6 textů pod 4,5 : 1 (bílé popisky na tvarových odstínech v katalogu 3,1–3,3 : 1, placeholder fotky 4,38 : 1). Sloupce „minulost“ `#c5d2df` jen 1,54 : 1 proti bílé, osa 1,95 : 1, `--signal-fill` 2,32 : 1. Grafy měly barvy natvrdo v SVG.

**Opravy.** `--chart-rest` a `--chart-axis` → `#7d8fa3` (3,32 : 1), `--chart-2` → teal `#017273`, `--signal-fill` zrušen. Popisky tvarových odstínů v ink, placeholder v ink-2. Grafy berou barvy z tokenů přes `style="fill:var(--…)"`.

**Metrika.** Text < 4,5 : 1 6 → 0 · datové prvky < 3 : 1 14 → 0 (min. 1,54 → 3,32) · HEX v SVG grafech → 0. Bílý text na modrém poli má 4,53 : 1, proto se na poli nesmí ztlumit.

**Pravidlo R4.**

## Kolo 5 · Datová vizualizace

**Nálezy.** Při stavbě slidů o Česlavovi chyběly trychtýř a velké číslo s výhradou, takže vznikly jako lokální CSS mimo systém. Pruhy trychtýře měly 1,5 : 1 a oranžový sledovaný krok 2,3 : 1.

**Opravy.** Komponenta `c-funnel` (šířka pruhu = `--n / --max`, ostatní kroky `--chart-rest`, sledovaný krok `.is-focus` v barvě sekce, s výhradou `.is-caution` v signálu, volitelný převod `<em>`). Komponenta `c-hero` (HeroMetric) se stavem `--caution`, štítkem a pruhem hodnota vs. cíl. Layout L22-trychtyr. Česlav slide 2 přestavěn na knihovní komponenty.

**Metrika.** Pruhy trychtýře 1,54 / 2,32 : 1 → 3,32 / 5,68 : 1 · lokální CSS komponent ve slidech o Česlavovi 23 pravidel → 0.

**Pravidlo R5.**

## Kolo 6 · Výukové komponenty

**Nálezy.** Varianty rozhodnutí existovaly jen lokálně; doporučená varianta měla horní linku 4 px místo 2 px, takže její obsah ležel o 2 px níž než A a C. Kvíz ukazoval správnou odpověď už na slidu s otázkou. Stavový štítek „Návrh k ověření směru“ neměl pevné místo.

**Opravy.** `c-options` / `c-opt` (DecisionOptions) s `.is-rec`: zvýraznění 4 px přes `box-shadow`, v toku jen 2 px. `.s-status` = štítek v pásmu kickeru vpravo. Kvíz ve dvou stavech: otázka a řešení `.is-reveal` (ostatní odpovědi ztlumené). Plus/minus seznam sdílí Srovnání a Varianty. Layout L23-rozhodnuti, Česlav slide 3 přestavěn.

**Metrika.** Posun obsahu doporučené varianty 2 px → 0 (nadpisy A/B/C všechny na y 444) · slidy 2 a 3 o Česlavovi: kicker 64, titulek 118, lišta 829, patička 1006 na obou.

**Pravidlo R6.**

## Kolo 7 · One-pagery a formáty

**Nálezy.** One-pagery měly text 15–17 px (7–8 pt v tisku), záhlaví dokumentu 17 px. Thumbnaily měly kicker a štítek 24–26 px, které se ve zmenšení na 1/3 rozpadnou na 8 px.

**Opravy.** Tisková škála `--p-*` (8 stupňů, minimum 18 px = 8,6 pt, tělo 21 px = 10 pt). Formáty počítají písmo na zobrazenou velikost: thumbnaily mají meta 36 px (12 px při 1/3), proměnná `--fx-meta`. Banner intranetu: titulek na 2 řádky.

**Metrika.** Text pod prahem čitelnosti 46 → 0 · literální písmo v one-pagerech 18 → 0 · titulky formátů > 2 řádky 1 → 0.

**Pravidlo R7.**

## Kolo 8 · Assety a logo

**Nálezy.** Tři pózy Česlava (otevřené dlaně, tablet, zkřížené ruce) měly černé neprůhledné pozadí. Logo bylo pod vlastním minimem na 4 místech: one-pagery 36 a 44 px (méně než 8 mm), hlavička e-mailu 44 px (22 px při 2×), pozvánka 64 px (21 px při 1/3). Realistický Česlav a stylizované 3D objekty neměly pravidlo, kdy se smí potkat.

**Opravy.** Vyříznutí: plocha černé spojená s okrajem (práh 8), eroze 2 px proti tmavému lemu, prolnutí 1,2 px, ořez na obrys → `assets-v2/postavy/*-pruhledne.png` (originály beze změny). Loga 48 / 64 / 96 px. Sekce Postavy v katalogu K4.

**Metrika.** Nepoužitelné pózy Česlava 3 → 0 · loga pod minimem 4 → 0.

**Pravidlo R8.**

## Kolo 9 · Kód a CSS

**Nálezy.** Mrtvý kód: maskovací ikony (nahrazené inline SVG) a jejich přepis, `.c-rule`, `.c-hair`, `.c-logo`, `.split`, `.sh-soft`, `.tx-2`, `.tx-3`. Dva téměř shodné bloky plus/minus seznamu. V generátorech 145 inline velikostí písma a desítky ručních `margin-top`.

**Opravy.** Odstraněno 8 mrtvých pravidel, ikony jedno pravidlo `.c-ico` (fill: currentColor). Sdílený plus/minus seznam. Utility `.mt-1…mt-12` z tokenů a `.ta-r`. 18 ručních okrajů převedeno na utility.

**Metrika.** Mrtvá pravidla 8 → 0 (zbývají jen záměrné tvary sady George) · duplicitní bloky 2 → 0 · inline `font-size`/`font:` px v HTML 145 → 36 (zbytek jsou formáty s vlastní škálou a katalog) · literální písmo a HEX v `components-v2.css` 0. Velikost CSS 14,1 → 18,4 kB, nárůst tvoří jen 3 nové komponenty (Funnel, HeroMetric, DecisionOptions, ~4,6 kB); bez nich je CSS o 0,3 kB menší.

**Pravidlo R9.**

## Kolo 10 · Dokumentace a použitelnost

**Nálezy.** GUIDE popisoval v2 jako paralelní návrh, chyběl rychlý start, rozhodnutí a kontrolní seznam. Ověření záviselo na ručním prohlížení PNG.

**Opravy.** `GUIDE.md` přepsaný pro MAIN: rychlý start, 7 rozhodnutí s důvody, pravidla R1–R10, tabulka 23 layoutů, kontrolní seznam. `_generator/kontrola/kontrola.py` spustí 14 automatických kontrol na všech 40 souborech. README s přehledem a postupem úprav. Skill `futurebanker-design-system` ukazuje na v2.

**Metrika.** Automatické kontroly 0 → 14 (14/14 prošlo) · zapsaná rozhodnutí 0 → 7.

**Pravidlo R10.**

## Rozhodnutí (Daniel, 28. 11.: „Jednej sám, doporuč nejlepší variantu a tu rovnou udělej“)

Viz `GUIDE.md`, sekce 2. Shrnutí: v2 = MAIN, barva podle sekce zůstává, odvozené barvy a Inter 600 platí (ověřeno měřením WCAG), Česlav jen v obsahu o Česlavovi a nikdy na jedné ploše s 3D objektem, tři pózy vyříznuté a povolené, logo Erste Group zastupuje Future Lab, ukázková data se značí v patičce.
