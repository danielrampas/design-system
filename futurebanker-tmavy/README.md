# FutureBanker Tmavý

> **FutureBanker Tmavý** je jeden ze tří samostatných design systémů (George výchozí, FutureBanker Tmavý, FutureBanker Světlý; přehled v [`../README.md`](../README.md)). Do 20. 12. 2026 se jmenoval „FutureBanker“ (verze 3.2). Materiály v tomto systému se dělají v režimu **dark** (`data-theme="dark"`); světlý režim popsaný níže zůstává jen kvůli úpravám starších materiálů, nové světlé věci patří do George nebo do FutureBanker Světlý. Než se začne tvořit, AI se zeptá, ve kterém designu. Text níže je beze změny.

Design systém Retail Learning & Development České spořitelny (síť / ČS Future Lab) pro prezentace, one-pagery, záhlaví, thumbnaily a značky projektů. **Jeden systém, dva režimy:** light (výchozí) a dark, se stejnými tokeny, třídami `fb-*` a pravidly. Každý výstup má jeden závěr a jeden další krok.

**Verze 3.0** (listopad 2026) slučuje FutureBanker 2.4 (tmavý) a FutureBanker Light 1.13 do jednoho systému a po UX auditu zjednodušuje vizuální vrstvu: bez záře a rozmazaných bublin, bez karet s barevným okrajem, modrá jako hlavní akcent, teal pro změnu, oranžová jen pro výhradu. Přibyly formáty mimo slide (OnePager, Banner, Thumbnail, ProjectMark) a plochý brandový tvar (BrandShape). Třídy starších verzí dál fungují.

**Verze 3.1** (listopad 2026): výchozí režim je light, po druhém auditu přibylo 12 nových komponent (HeroMetric, BarList, ProgressMeter, Funnel, Matrix, Roadmap, StatusBoard, DecisionOptions, PersonaCard, Takeaways, Checklist, TeamGrid) a tři vzorové slidy. 

**Verze 3.2** (listopad 2026): deset kol auditu s měřením ve vykreslených náhledech. Všechny texty mají kontrast aspoň 4,5 : 1 v obou režimech, přibyly tokeny `fill-strong` a `fill-change` pro plné plochy s textem a z kontrol vznikl oddíl **Kontrola kvality**. Co a proč se změnilo, je v oddílu **Audit**; historie verzí je na konci.

**Nové komponenty jsou povolené**, ale musí vzniknout jen z tokenů tohoto systému a z pravidel níže. Nic se nevymýšlí mimo něj.

## Režimy

| | Light (výchozí) | Dark |
|---|---|---|
| Kdy | všechno, pokud není důvod jinak: prezentace, one-pagery, PDF a tisk, Confluence, e-maily, materiály pro vedení | plátno v tmavém sále, BRAND slidy síť, thumbnaily, které mají v přehledu vyniknout |
| Pozadí / text | `ground` #FFFFFF / `ink` #0D1B2A | `ground` #0D1B2A / `ink` #F3F6FA |
| Tóny textu | tmavé (`blue-tint` #135EE2) | světlé (`blue-tint` #8DBBF8) |

Přepnutí = jiný blok tokenů (`data-theme="light"` nebo `"dark"`; bez atributu platí light), značkování se nemění. Jeden materiál = jeden režim. Podrobnosti v oddílu **Režimy dark a light**.

## Obsahové základy

**Titulek je závěr, ne téma.** Celá věta bez tečky na konci, max. 2 řádky, max. 1100 px (na řádek se vejde asi 25 znaků, celý titulek má nejvýš zhruba 45): „Nadpis se závěrem, který graf dokládá“. Ne „Česlav – výsledky“. Kdo čte jen titulky, zná celý příběh.

**Kicker říká, kde jsme.** `KATEGORIE / TÉMA` verzálkami v `blue-tint` nad titulkem obsahového slidu (`G11 / ČESLAV`). Na titulním slidu `SÍŤ · ŘÍJEN 2026` (oddělovač tečka). V pomocných slidech `KOMPONENTY`, `BRAND`.

**Status tag** (volitelně, pod titulkem): `NÁVRH K OVĚŘENÍ SMĚRU`, `OTEVŘENÝ BOD S P&C` (`orange-tint`), `RÁMEC DOHODNUTÝ S P&C` (`teal-tint`). Bez tagu = informace.

**Každý obsahový slide končí akční lištou** (ActionBar) s labelem **Rozhodnutí** nebo **Další krok** (šablona), případně **Pro G11 / Pro regiony / Cíl diskuze / Role TL** (status update) nebo **Jak výsledek čteme** (výhrada, oranžová). Výjimka: slidy s odrážkami, dva sloupce, proces s kartami, SWOT a timeline lištu mít nemusí, pokud sdělení nese titulek.

**Hlas:** česky, věcně, v 1. osobě množného čísla („ladíme“, „už měníme“). Bez superlativů. Výhrady k datům otevřeně. Text se zarovnává vlevo (citát a Děkujeme na střed).

**Čísla:** `22,2 mil. Kč` · `+16,6 p. b.` · `23 %` · `8 z 9` · `1. 1. 2027` · `4. 12.` · `30. 9.–15. 10. 2026`. Podíl vždy s absolutním n („141 z 613“). Číslo a jednotka v jednom bloku, nikdy ve dvou sloupcích.

**Hustota na slide:** 40–90 slov, 3–5 obsahových jednotek, max. 4 velká čísla, max. 3 řádky popisu, max. 4–5 odrážek (jinak slide rozdělit), 1 slide na téma. Čísla a závěry patří do KPI karet nebo akční lišty, ne do odrážek. Dokument ke čtení bez výkladu má vlastní **režim report** (ReportText: 24 px, 150–250 slov, dva sloupce); režimy se v jednom decku nemíchají.

**Oblouk decku (šablona):** Titul → Obsah (01 Kde jsme teď · 02 Co funguje · 03 Co ladíme · 04 Další kroky) → předěl sekce → obsahové slidy → Klíčová myšlenka (citát) → Děkujeme. Od jistého k otevřenému. Pomocné slidy (komponenty, brand, assety) se před odesláním smažou.

**Placeholder:** chybějící údaj = `[DOPLNIT]`, chybějící obrázek = `[Místo pro tématický obrázek]`, nikdy lorem ipsum ani anglické vzory.

## Vizuální základy

**Princip: klid, řád, jedna věc na očích.** Vizuál České spořitelny má působit jistě a věcně. Strukturu nese typografie a linka, ne efekty. Na každém formátu je nejvýš jeden dekorativní prvek (brandový tvar nebo 3D objekt) a jedna barva, která volá „pozornost sem“ (`accent`).

### Barva nese význam

| Význam | Text a čísla | Plochy, linky, podklady |
|---|---|---|
| Pozornost, aktuální stav, hlavní řada grafu | `accent` (modrá) | `accent`, `shape-primary` |
| Fakt, stav, minulé období | `blue-tint` | `tint-fact`, `blue-400`, `blue-600` |
| Změna, hotovo, dohodnuto, rozhodnutí | `teal-tint` | `tint-change`, `teal-500`, `surface-callout` |
| Ladíme, výhrada, otevřené, riziko | `orange-tint` | `tint-caution`, `surface-caution` |
| Neutrál, srovnávací řada | `ink`, `ink-muted` | `surface`, `surface-raised`, `rule`, `navy-500`, `navy-600` |

Sémantické aliasy: `signal-fact`, `signal-change`, `signal-caution`; graf: `chart-focus`, `chart-muted`, `chart-axis`.

**Oranžová je jen výhrada.** Dřívější pravidlo „oranžová → teal → modrá“ pro sady (kroky, SWOT, kruhy ikon) skončilo: tři syté barvy v jedné řadě dělaly z každého slidu infografiku. Sady jsou jednobarevné; barva se mění jen tam, kde nese význam (hotový krok teal, výhrada oranžová). Pro KPI zůstává oranžová jen u hodnoty s výhradou, nikdy u pozitivního výsledku.

Plochy od pozadí: `ground` (~70 % plochy) → `surface` (karta) → `surface-raised` (zvýrazněná karta) → `surface-callout` / `surface-caution` (akční lišta) → tónované podklady `tint-*` (štítky, kruhy ikon, písmena SWOT) → syté plochy `shape-primary`, `navy-600` (brandový tvar, inverzní banner, rám screenshotu). Text na syté ploše `ink-inverse`.

Poměr barev: ~70 % ground, ~20 % povrchy, ~10 % akcent.

### Linka místo efektu

Struktura vzniká linkami: 2 px `rule` nad KPI, sloupcem a krokem, 1 px mezi řádky, silná linka `ink` pod hlavičkou tabulky. **Žádné stíny, záře ani přechody.** Karty jsou tónovaná plocha bez barevného okraje; zvýraznění nese plocha (`surface-raised`) nebo rámeček 2 px `accent` u aktuálního kroku.

### Brandový tvar

Jediný dekor titulu, předělu, závěru, banneru, thumbnailu a one-pageru je plochý tvar z geometrie George (komponenta BrandShape): klidný kruh `shape-secondary` za 3D objektem a modrý čtvrtkruh `shape-primary` v rohu, na kterém leží bílé logo ČS. Na obsahových slidech tvar není. Rozmazané bubliny ze šablony Síť zůstávají jen jako alternativa pro režim dark (oddíl Ilustrace a 3D objekty, `assets/Bubliny/`).

### Typografie

Jediná rodina **Inter** (Google Fonts, `--font-sans`; fallback Segoe UI, Arial). Škála ze slidu Barvy a typografie, v px na plátně 1920 × 1080:

| Styl | pt | px / řez | Použití |
|---|---|---|---|
| `slide-title` | 40 | 80 / 700 | nadpis slidu |
| `slide-title-cover`, `slide-section-title` | 48 / 44 | 96, 88 / 700 | titul, předěl |
| `slide-subhead` | 20 | 40 / 700 | nadpis sloupce, položka obsahu, SWOT |
| `slide-label` | 18 | 36 / 700 | label v kartě a kroku |
| `slide-body` | 16 | 32 / 400 | odrážky 1. úrovně, seznam, lišta, tabulka |
| `slide-body-sm` | 14 | 28 / 400 | popisy (`ink-muted`), odrážky 2. úrovně |
| `slide-caption` | 13 | 26 / 400 | komentář, lead |
| `slide-source`, `slide-footer` | 12 | 24 | zdroj, patička |
| `slide-kpi` / `slide-kpi-sm` | 48 / 40 | 96, 80 / 500 | velká čísla v tintě |
| `slide-metric` | 28 | 56 / 700 | sekundární metrika |
| `slide-kicker`, `slide-status` | 12 | 24 / 700, +0,1 em | verzálky |
| `slide-statement` | 95 | 190 / 700 | jedno sdělení přes slide (L17) |
| `report-body`, `report-label` | 12 | 24 / 400, 700 | režim report (L20) |
| `doc-title`, `doc-body`, `doc-caption` | — | 30 / 700, 13 / 400, 11 | one-pager A4 |
| `banner-title`, `thumb-title` | — | 64 / 700, 84 / 700 | banner 1600 × 400, thumbnail 1280 × 720 |

Hierarchii nese řez a velikost, ne barva. Titulky 700 s prostrkáním −0,02 em: plná váha 800 působila jako startupová landing page. Nejmenší text na slidu je 24 px. Velká čísla vždy v tintě (modrá / teal / oranžová) a s tabulkovými číslicemi.

### Grid a spacing

Okraje `space-12` (96 px), 12 sloupců, gutter `space-4` (32 px). Pevná pásma obsahového slidu: krátká linka akcentu 120 × 6 px (y 40) → kicker y 58 → titulek y 106–279 (vždy výška dvou řádků) → obsah y 343–916 → akční lišta y 823–916 (u spodní hrany pásma obsahu) → zdroj y 946 → patička y 1006 („Název projektu“ vlevo, číslo slidu vpravo).

Škála: `space-1` 8 · `space-2` 16 · `space-3` 24 · `space-4` 32 · `space-6` 48 · `space-8` 64 · `space-12` 96. Rádiusy: `radius-sm` 6 (Label, rámečky), `radius-md` 8 (karty, lišta), `radius-lg` 12 (panel ilustrace, znak projektu), `radius-pill` (štítky), `radius-circle` (kruhy).

Dělení obsahu: 3 + 3 + 3 + 3 (KPI + boční seznam), 5 + 7 (popis + tabulka, graf + karty 7 + 5), 3 + 3 + 3 + 3 (tři sloupce + zvýrazněná karta), 6 + 6 (dvě varianty, dva sloupce, 2 × 3 karty), 5 × 1 (proces), 6 + 6 (SWOT text + bubliny).

### Tisk a barvoslepost

Změřeno 25. 11. 2026 v režimu light na tónech textu (`blue-tint`, `teal-tint`, `orange-tint`) a na linkách (`blue-400`, `teal-500`, `orange-400`); rozdíl barev jako ΔE, pod 10 se barvy špatně rozlišují.

- **Barvoslepost:** při protanopii a deuteranopii zůstávají všechny tři barvy rozlišitelné (ΔE nejméně 40). Při vzácné tritanopii se k sobě blíží modrá a teal (ΔE 12–17).
- **Černobílý tisk:** tři tóny textu vyjdou jako stejná šedá (ΔE pod 1) a modrá linka splyne s tealovou (ΔE 1,6). Řady v grafu se rozliší, zvýrazněná je tmavší (ΔE 25).
- **Pravidlo:** význam nikdy nenese jen barva. KPI s výhradou říká výhradu v popisu, lišta má label, varianty mají štítek, Ano / Ne má ikonu a slovo. Materiál pro černobílý tisk se před odesláním zkontroluje ve stupních šedi.
- **Linky nejsou nositel informace:** barevná linka (hotový krok, timeline) má na bílé 2,3–2,5 : 1. Brandové akcenty se kvůli tomu netmaví; co má být čitelné, je text vedle nich.

## Kompozice slidů

| Kód | Kompozice | Komponenty | Lišta |
|---|---|---|---|
| L1 | Titul | TitleSlide, BrandShape (kruh + čtvrtkruh s logem) | — |
| L1a | Obsah | Agenda (4 položky), obrázek v rámečku nebo kruh s 3D objektem | — |
| L1b | Předěl sekce | SectionDivider, kruh s 3D objektem | — |
| L2 | KPI řada + boční seznam + metrika | KpiTile ×3, SideList, MetricStack | Rozhodnutí |
| L3 | Tři sloupce + zvýrazněná karta | Column (zjistili / ladíme / měníme), NumberedList, HighlightCard | Rozhodnutí |
| L4 | Popis + metriky + tabulka | DataTable, MetricStack ×2 | Další krok |
| L5 | Graf + dvě metriky | ChartCard (bar), KpiTile sm (fakt + výhrada) | — / Jak výsledek čteme |
| L6 | Odrážky | Bullets (1 + 2 úroveň) | — |
| L7 | Dva sloupce odrážek | Bullets ×2 pod Column head | — |
| L8 | Pět kroků + dvě varianty | ProcessSteps, VariantCards | Rozhodnutí |
| L9 | Proces s kartami | StepCards (hotovo teal, aktuální krok s rámečkem) | — |
| L10 | 2 × 3 karty | TabCards | — |
| L11 | Varianta A vs. B; Dnes vs. Nově | Label A/B, CompareRows (u „před a po“ dnes oranžová, nově teal) | — |
| L12 | SWOT | Swot (4 karty s písmenem) | — |
| L13 | Timeline | Timeline (4 zastávky na jedné ose) | — |
| L14 | Klíčová myšlenka | QuoteCard | — |
| L15 | Děkujeme | ThankYou + čtvrtkruh s logem | — |
| L16 | Hero číslo + metriky | slide-kpi-hero, KpiTile | Jak výsledek čteme |
| L17 | Statement | Statement, AccentLine | — |
| L18 | Obrazovka + pravidla (výuka) | AnnotatedScreen 3 sloupce + RuleList 9 sloupců | — / Další krok |
| L19 | Ano / Ne | DoDont (max. 2 dvojice) | — |
| L20 | Report | ReportText (2 sloupce) | Rozhodnutí / Další krok |
| L21 | Text + ilustrace | Bullets nebo Column 7 sloupců + Illustration 5 sloupců | — |
| L22 | Shrnutí pro vedení | Takeaways (3 závěry) | — |
| L23 | Status programů | StatusBoard (vzor VzorStatus) | Pro G11 |
| L24 | Výsledek pilotu | Funnel 7 sloupců + HeroMetric 4 sloupce (vzor VzorAdopce) | Další krok |
| L25 | Podklad k rozhodnutí | DecisionOptions, status tag (vzor VzorRozhodnuti) | Pro G11 / Rozhodnutí |
| L26 | Plán | Roadmap nebo Checklist + ProgressMeter | — / Další krok |
| L27 | Priority | Matrix 2 × 2 + BarList nebo Bullets | Rozhodnutí |
| L28 | Lidé | PersonaCard ×2 nebo TeamGrid | — |

Anatomie obsahového slidu: Kicker → Tvrzení (titulek) → Důkaz (3–5 jednotek) → Implikace (lišta) → Zdroj → Patička.

## Formáty mimo slide

| Formát | Rozměr | Komponenta | Režim | Pravidla |
|---|---|---|---|---|
| One-pager | A4 na výšku, 794 × 1123 px | OnePager | light (tisk), dark jen na obrazovku | titulek-závěr, 3 čísla, 2 sloupce, další kroky, rozhodnutí |
| Záhlaví (banner) | 4 : 1, 1600 × 400 px | Banner | podle místa: light pro Confluence a e-mail | text v levých dvou třetinách, kruh s objektem vpravo |
| Thumbnail | 16 : 9, 1280 × 720 px | Thumbnail | dark i light, v sérii jeden | max. 30 znaků názvu, čitelné ve 320 px |
| Značka projektu | znak 96 px + název | ProjectMark | oba | jeden tvar George, nikdy místo loga ČS |
| Emoji / ikona projektu | 512 × 512 px | IconCircle (112 px) zvětšený | oba | jedna ikona ze sady v tónovaném kruhu, bez textu |

Každý formát prochází stejnou kontrolou jako slide: jeden závěr, kontrast 4,5 : 1 v daném režimu, žádný text pod limitem formátu, zmenšení na skutečnou velikost použití a pohled na výsledek.

## Ikonografie a obraz

- **Ikony:** jedna sada 50 originálních ikon ze šablony (vektory v `assets/Ikony/`, mřížka 24 px, pro HTML cesty v `ikony.json` a třída `fb-icon`). V tónovaném kruhu `IconCircle` 112 px u kroků, rozcestníků a karet; `icon-inline` 48 px v řádku v `accent`. V jedné sadě jedna barva. Datové a statusové slidy bez ikon.
- **3D objekty** (121 originálů ve stylu George v `assets/3D-objekty/`, třídy L / M / S podle rozlišení; objekt k produktu určuje Katalog produktových ilustrací George): titul, předěl, banner, thumbnail, tréninkový obsah; jeden na formát, na kruhu `shape-secondary` nebo v ilustraci, nikdy vedle čísel. Objekt se nezvětšuje nad zdroj (`object-3d-l` 560, `object-3d-m` 280, `object-3d-s` 120 px) a nemíchá se s emoji ani jinou 3D sadou.
- **Ilustrace** (komponenta Illustration): 3D objekt + jeden vektorový tvar + 2 doplňky na chladném panelu (`navy-500` + `teal-600`, `navy-600` + `blue-600`, `blue-600` + `blue-400`). Tvar nesmí působit jako stín objektu.
- **Mockupy** (`assets/Mockupy/`): podklad pro AnnotatedScreen; do hotového materiálu patří aktuální český screenshot s demo daty.
- **Postava Bankéř budoucnosti** (6 póz): průvodce adaptací. Póza = funkce: tablet úvod, zkřížené ruce shrnutí, neutrální stoj, otevřené dlaně otázka, ruka nahoru další krok, ukazuje na diváka úkol. V light nestojí volně na bílé (bílá obuv splývá).
- **Česlav** (realistický avatar): jen pro obsah o Česlavovi, vpravo, na `ground` bez dekoru. Portrét a neutrální póza v obou režimech; tři pózy na černém pozadí jen v dark.
- **Loga:** výchozí je oficiální bílé logo ČESKÁ spořitelna (`ceska-sporitelna-bila.svg`) na modrém čtvrtkruhu v pravém dolním rohu titulu, závěru a thumbnailu. Mark síť v teal vpravo nahoře jen u materiálů síť / Future Lab. Logo ERSTE Group (`erste-group-bila.png`) jen pro materiály skupiny Erste. Logo ČS · Future Lab zatím není k dispozici. Na obsahových slidech bez loga.
- **Rámečky** (komponenta Frame, originály v `assets/Ramecky/`): 7 formátů ve stylech modrý, ocelový, tmavý a světlý jako podklad obrázků, screenshotů a grafů. Modrý nese hlavní obsah a je jeden na slide.
- **Grafy:** jen když tvar dat nese sdělení. Sloupec nebo čára, zvýrazněná řada `chart-focus`, srovnávací `chart-muted`, osa `chart-axis`, přímé popisky nad sloupci, legenda jen u dvou období. Vedle grafu max. 2 metriky (fakt modrá, výhrada oranžová). Poznámka „Zdroj: …“ pod grafem.
- **Fotografie:** žádné fotobanky. Výjimka: reálná pobočka nebo tým v duotónu navy, v rámečku.

**V systému jsou originály:** `assets/Loga/` (5), `assets/Postavy/` (Bankéř budoucnosti 6 póz, Česlav portrét + 4 postavy), `assets/3D-objekty/` (121), `assets/Ikony/` (50 + `ikony.json`), `assets/Mockupy/` (3), `assets/Bubliny/` (37, jen dark) a `assets/Ramecky/` (21). V náhledech a dokumentech se assety vkládají přes `/_blob/<id>` z indexu, nikdy překreslené.

## Anti-patterns

**Vizuál, který působí jako vygenerovaný:** rozmazané barevné bubliny a „orby“ · záře (glow) kolem štítků, karet a linek · karty s barevným okrajem vlevo nebo nahoře · tři syté barvy v jedné řadě (duhové kroky, kruhy, štítky) · schodové karty s ikonou na hraně · přechod (gradient) v lince, rámečku nebo pozadí · verzálky s velkým prostrkáním na štítku · titulek v plné váze 800 · emoji místo ikony · symetrie a dekor bez důvodu.

**Obsah a sazba:** míchání písem · bílé logo na bílé nebo přes objekt · `ink` na syté výplni · slepené mezery v PDF exportu · jméno ve dvou podobách · číslo odtržené od jednotky · lorem ipsum a anglické vzory · titulek jako téma · titulek s tečkou · plovoucí lišta · více než 5 odrážek · oranžová u pozitivního čísla · stín místo linky · míchání 3D sad · vektorový tvar jako stín objektu · objekt zvětšený nad rozlišení zdroje · aubergine, levandulová, růžová a indigo ve struktuře · bod na obrazovce bez pravidla · jednopísmenná předložka na konci řádku · bankovština („nyní“, „dle“, „lze“) · cizí ikona místo sady ze šablony · text menší než 24 px na slidu · karty v řadě s různou výškou · předěl jen u jedné sekce · dva režimy v jednom materiálu · akční lišta s obsahem, který není z podkladů.

**Kontrola před odesláním:** projít PDF slide po slidu: mezery, jména, jednotky, zdroj, číslování patičky, smazané pomocné slidy, žádný `[DOPLNIT]`.

## Pravidla sazby slidu

Měřitelná pravidla ze zkušebního decku. Kdo je dodrží už při stavbě, nemusí slidy dodatečně rovnat.

- **Pásma jsou pevná.** Kicker y 58, titulek y 106–279, status tag y 293–323 (v mezeře pod titulkem, obsah neposouvá), obsah y 343–916, akční lišta y 823–916, zdroj y 946, patička y 1006. Titulek má vždy výšku dvou řádků, takže obsah začíná na všech slidech stejně. Lišta sedí u spodní hrany pásma obsahu; když je obsah krátký, zůstane nad ní volné místo a lišta se neposouvá. V HTML třída `fb-slide--zoned`.
- **Titulek:** nejvýš 2 řádky po zhruba 25 znacích. Zalomení se určuje ručně, řádky jsou podobně dlouhé a žádný nekončí jednopísmennou předložkou ani spojkou.
- **Nejmenší text je 24 px** (kicker, status, zdroj, patička, popisek komponenty). Tělo 28–32 px.
- **Karty v jedné řadě mají stejnou výšku a stejnou stavbu.** Číslo kroku nebo hodnota sedí u spodní hrany karty (`fb-stepcards--even`). Název kroku je na jeden řádek (v pěti sloupcích do 12 znaků), popis má nejvýš 3 řádky po zhruba 17 znacích.
- **Sousední bloky v řadě mají podobnou výšku.** Bloky, které si ve sloupcích odpovídají, mají stejný počet řádků, aby popisky pod nimi držely společnou linku. Boční seznam vedle řady KPI má nejvýš 2 položky po 2 řádcích; delší seznam patří na vlastní slide.
- **Osa obrazu vpravo.** Kruh, postava a 3D objekt na titulu a předělech mají společný střed x 1425 px a objekt je vycentrovaný na kruh. Postava stojí spodní hranou na y 1020, ne na hraně slidu.
- **Předěly.** Buď má předěl každá sekce a čísla jdou po sobě (01, 02 …), nebo žádná. Každý předěl má jiný 3D objekt.
- **Barva u „před a po“.** Dnešní stav oranžová, nový stav teal (`fb-compare--change`). Modrá zůstává pro fakt a pro srovnání dvou rovnocenných variant.
- **Akční lišta** jen u kompozic, které ji mají v tabulce kompozic, a jen s obsahem z podkladů. Návrh autora se označí jako návrh.
- **Tvar za objektem v ilustraci.** Z tvaru musí být vidět oblá hrana, ne jen rovné strany. Za široký objekt patří kruh, čtvrtkruh jen za úzký objekt.
- **Rozsah tvrzení.** Slova jako „každý“, „všichni“ nebo „celá síť“ jsou v titulku jen tehdy, když je podklady potvrzují. Plán se píše v budoucím čase a označí se jako plán.
- **Formulace drží zdroj.** Shrnutí nesmí přidat nic, co ve zdroji není; každé tvrzení se před předáním porovná s podkladem.
- **Zkratky** (N2, baseline) se při prvním použití vysvětlí, pokud publikum není z distribuce.
- **Měřená kontrola na závěr.** Po sestavení se slidy vykreslí a změří podle oddílu Kontrola kvality: stejná poloha kickeru, titulku, obsahu, lišty a patičky na všech slidech; shodná výška karet v řadě; společný střed vycentrovaných prvků; žádný přetékající text a žádné nechtěné zalomení. Kontrolu dělá ten, kdo deck staví, bez vyzvání a před předáním.

## Další oddíly

- **Režimy dark a light** (`rezimy-dark-a-light.md`): kdy který režim, jak přepnout deck, co se mezi režimy liší.
- **Audit** (`audit-2026-11.md`): co působilo jako „AI design“, co se změnilo a proč, druhý a třetí audit, otevřené body.
- **Kontrola kvality** (`kontrola-kvality.md`): deset měřitelných kontrol s limity, které projde každý výstup i každá změna systému.
- **UX a textace** (`ux-a-textace.md`): desatero materiálů, pravidla textace a limity délky, vzor pravidla + anotovaná obrazovka.
- **Ilustrace a 3D objekty** (`ilustrace.md`): anatomie, rozměry, zarovnání a barevné páry ilustrace.
- **Katalog produktových ilustrací George** (`katalog-ilustraci.md`): 69 produktů a k nim objekt, doplňky a barevný pár.
- **Vztah k designu ČS a George** (`vztah-k-cs-a-george.md`): co je společné, čím se FutureBanker liší, referenční paleta George, kdy použít oficiální šablonu.
- **Slidy v Claude Slides** (`slidy-v-claude-slides.md`): co formát Slides neumí, kostra stylů decku a bloky tokenů obou režimů pro `deck.css`.

Nejdůležitější z nich: jedna akce na slide · všechno k rozhodnutí je na slidu · žádná bankovština, aktivně a na člověka · nadpis 4–5 slov bez tečky, číslo patří do nadpisu · směrem ke klientům vždy „Česká spořitelna“ · materiál pro klienty a média se dělá v oficiální šabloně, ne ve FutureBanker.

## Komponenty

Kostra: SlideFrame · TitleSlide · Agenda · SectionDivider · ThankYou. Sdělení: ActionBar · QuoteCard · Chip · Label · Statement. Data: KpiTile · MetricStack · HighlightCard · DataTable · ChartCard. Struktura: Column · NumberedList · SideList · Bullets · TabCards · VariantCards · ReportText. Proces: ProcessSteps · StepCards · Timeline · CompareRows · Swot. Dekor: BrandShape · IconCircle · AccentLine · Frame · Illustration. Výuka: RuleList · AnnotatedScreen · DoDont. Formáty: OnePager · Banner · Thumbnail · ProjectMark. Data navíc: HeroMetric · BarList · ProgressMeter · Funnel. Plánování: Roadmap · StatusBoard · Checklist. Rozhodování: DecisionOptions · Matrix. Lidé: PersonaCard · TeamGrid. Sdělení navíc: Takeaways. Vzorové slidy: VzorStatus · VzorAdopce · VzorRozhodnuti. Styly v `components/bundle.css` (třídy `fb-*`), všechny hodnoty přes tokeny, oba režimy jedním souborem.

Přejmenováno ve 3.0: GlowLabel → Label, GlowLine → AccentLine, GlowBlob → BrandShape (bubliny zůstaly jako třídy `fb-blob*` pro dark). Staré třídy `fb-glow-label`, `fb-glow-line`, `fb-blob` dál fungují.

## Historie verzí

- **3.2** (28. 11. 2026): 10 kol auditu (1 160 textů ve 110 vykresleních): kontrast velkých textů na plných plochách zvednut nad 4,5 : 1 (tokeny `fill-strong`, `fill-change`, světlejší `ink-inverse-muted` v dark), písmo one-pageru a značky projektu nad limit, chybějící nedělitelné mezery, třídy bez návodu, zastaralé pravidlo barev, token `logo-corner` srovnán se skutečností (200 px), starší třídy v oddílu zpětné kompatibility, oddíl Kontrola kvality.
- **3.1** (28. 11. 2026): výchozí režim light, druhý audit (titulky nad 45 znaků přetékají pásmo, menší čtvrtkruh bez překryvu, karty kroků bez ikony, one-pager s variantou podle obsahu), 12 nových komponent, 3 vzorové slidy, logo ERSTE Group pod správným názvem.
- **3.0** (28. 11. 2026): sloučení dark a light do jednoho systému, UX audit, plochý brandový tvar, formáty mimo slide, tónované štítky a kruhy, KPI bez karet, tabulka bez výplně, titulky 700, logo ČS na čtvrtkruhu; nález: `cs-future-lab-bila.png` je logo ERSTE Group.
- **Light 1.0–1.13** (listopad 2026): světlá varianta; měření kontrastu (299 textů), čitelnosti v polovičním měřítku, barvosleposti a tisku, pevná pásma i se status tagem, jeden `bundle.css` pro oba vzhledy, nedělitelné mezery, seznam tříd v každém návodu.
- **2.4** (listopad 2026): pravidla ze zkušebního decku „Rollout nové adaptace“: nejmenší text 24 px, pevná pásma, karty stejné výšky, oddíly Pravidla sazby a Slidy v Claude Slides.
- **2.3**: originály ze *Sit_sablona_prezentace_v3.pptx*: 21 rámečků, 37 bublin a linek, 26 dalších 3D objektů, šestá póza Bankéře budoucnosti, komponenta Frame.
- **2.2**: 50 originálních ikon ve vektoru, 64 3D objektů z George, vektorové tvary ilustrací, katalog 69 produktů.
- **2.1**: podklady ČS (šablona PowerPoint, manuál ilustrací George, CookBook 3.0): logo ČS, mockupy, komponenty pro výuku, Illustration, Statement, režim report.
- **2.0**: implementace šablony *Sit_sablona_prezentace_v3* (26 slidů), slide 1920 × 1080, 1 pt = 2 px; nahradila Presentation Design System 1.0.
