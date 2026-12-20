# FutureBanker Světlý

> **FutureBanker Světlý** je jeden ze tří samostatných design systémů (George výchozí, FutureBanker Tmavý, FutureBanker Světlý; přehled v [`../README.md`](../README.md)). Do 20. 12. 2026 se jmenoval „FutureBanker Light“ (verze 1.13). Zmínky o „tmavém FutureBankeru“ v textu níže odkazují na dnešní FutureBanker Tmavý. Než se začne tvořit, AI se zeptá, ve kterém designu. Text níže je beze změny.

Světlá varianta design systému FutureBanker pro prezentace a vizuály síť / ČS Future Lab (Retail Learning & Development, Česká spořitelna): světlé plátno, tmavý text, jeden závěr a jeden další krok na každém slidu.

**Light 1.0** (listopad 2026) vychází z tmavého FutureBanker 2.4 a je to samostatný druhý systém. Stejné zůstává: názvy tokenů, typografie, mezery, rádiusy, rozměry, komponenty, kompozice, pravidla sazby a všechny assety. Liší se barvy ploch a textu, síla glow a práce s bílými logy. Výchozí je dál tmavý FutureBanker; Light se použije, když si o světlou variantu uživatel řekne. Světlé hodnoty nejsou ze šablony Síť (ta je jen tmavá): jsou odvozené z brandových barev a změřené na kontrast.

**Light 1.1** (listopad 2026) po auditu čitelnosti: změřen kontrast všech textů v náhledech proti skutečnému pozadí. Karty a lišty jsou o stupeň tmavší, aby měly od pozadí stejný odstup jako v tmavém systému (`surface` 1,2:1) a na projektoru nezmizely; text na nich drží nejméně 4,5:1. Výjimky jen pro velký tučný text: `ink-inverse` na `teal-600` (4,2:1) a na `blue-400` (3,3:1).

**Light 1.2** (listopad 2026) po auditu dokumentace: texty strojově porovnány s tokeny, třídami a indexem assetů (bez chybného odkazu). Opraveny zastaralé údaje o velikosti písma (zdroj a patička 24 px, nic pod 24 px). Přibyl oddíl **Rozdíly proti tmavému FutureBanker** s tabulkou tokenů obou systémů a postupem převodu decku a v oddílu Slidy v Claude Slides hotový blok tokenů Light pro `deck.css`.

**Light 1.3** (listopad 2026) po auditu sazby: změřena pásma slidu, zalomení a výšky karet v náhledech a porovnáno s tmavým systémem. Vzorový slide SlideFrame nově používá pevná pásma (`fb-slide--zoned`) a sedí na souřadnice z oddílu Pravidla sazby slidu (dřív byla lišta o 9 px níž). Hodnota metriky (`.fb-metric__value`) a skleněný štítek (`.fb-glow-label`) se už nelámou na dva řádky; název prvního kroku v ProcessSteps je zkrácen na jeden řádek.

**Light 1.4** (listopad 2026) po auditu assetů na bílém: na vzorku 7 souborů (3D objekty, bubliny, glow linka, mark síť, Bankéř budoucnosti) změřen kontrast okraje proti bílému `ground`; všechny jsou čitelné (medián 2,1–8,6:1). Slabé místo je jen bílá obuv Bankéře budoucnosti, proto postava nestojí přímo na bílé. Zbylých 241 assetů měřeno nebylo.

**Light 1.5** (listopad 2026) po auditu stylů: v `components/bundle.css` bylo 12 natvrdo psaných barev (záře, horizont, přechody bublin). Všechny jsou teď tokeny (`glow-line-*`, `glow-swot-*`, `horizon-core`, `horizon-mid`, `opacity-blob`) a čtyři rozdíly chování mají vlastní token (`fill-new`, `icon-on-navy`, `hotspot-fill`, `on-hotspot`).

**Light 1.6** (listopad 2026) po auditu přepínání vzhledu: tvrzení, že deck jde přepnout výměnou tokenů, bylo ověřeno pixelově na všech 36 náhledech. Doplněk tokenů pro tmavý vzhled je v oddílu Rozdíly proti tmavému FutureBanker.

**Light 1.7** (listopad 2026) po auditu barev bez barev: změřen netextový kontrast linek a značek a rozlišitelnost barev při poruchách barvocitu a v černobílém tisku. Barvy se nemění; výsledky a pravidlo jsou v novém odstavci Tisk a barvoslepost.

**Light 1.8** (listopad 2026) po úklidu stylů: 10 tokenů nebylo ve stylech použito a 18 hodnot v px se shodovalo s hodnotou některého tokenu. Kde jde o tutéž věc, berou styly token: bubliny `blob-hero` a `blob-accent`, kruhy `radius-circle`, odsazení KPI dlaždice a karty kroku `space-6` a `space-12`, ikona záložky `icon-inline`. Vzhled se nezměnil (ověřeno pixelově v obou vzhledech).

**Light 1.9** (listopad 2026) po zkušebních slidech: devět tříd nemělo žádný náhled, proto vzniklo šest zkušebních slidů (status tag, slide bez kickeru, srovnání „před a po“, karty kroků stejné výšky, ilustrace bez panelu, štítky v tabulce). Kontrast vyšel všude, ale pevná pásma se rozpadla: se status tagem se obsah posunul o 50 px a patička vyjela ze slidu, bez kickeru o 14 px. Opraveno ve stylech; status tag teď sedí v mezeře mezi titulkem a obsahem (y 293–323).

**Light 1.10** (listopad 2026) po auditu textů v náhledech: změřeno, kde řádek končí jednopísmennou předložkou nebo spojkou (5 míst: ActionBar, ProcessSteps, Timeline). Ve všech náhledech jsou teď tato slova svázaná s dalším slovem nedělitelnou mezerou, takže pravidlo drží při každé šířce.

**Light 1.11** (listopad 2026) po auditu čitelnosti v polovičním měřítku (sdílená obrazovka, PDF v telefonu): slidy vykresleny na 50 % a změřen skutečný kontrast po vyhlazení. Text zdroje a patičky (`ink-faint`) klesal na 4,2:1 a linky `rule` na 1,3:1. `ink-faint` je proto tmavší (6,1:1 na `ground`) a `rule` výraznější (1,9:1); výsledek po zmenšení je v poznámce u tokenů.

**Light 1.12** (listopad 2026) po auditu úplnosti návodů: 7 variant a 15 základních tříd nebylo v žádném textu jmenováno, takže kdo stavěl slide podle návodu, musel je hledat ve stylech. Každý návod komponenty teď končí úplným seznamem jejích tříd, vygenerovaným z `components/bundle.css`. Titulní karta systému (Cover) byla změřena proti zadání typu a sedí (název 573 px, tagline 284 px).

**Light 1.13** (listopad 2026) po závěrečné kontrole celku: 685 kontrol limitů formátu a konzistence indexu bez nálezu. Znovu puštěna všechna měření: kontrast 299 textů (žádný pod limitem), pásma slidu, texty náhledů, odkazy v dokumentaci (204 tříd, 81 tokenů, 248 assetů) a pixelová shoda tmavého vzhledu na 36 náhledech.

Níže zůstává historie verzí tmavého systému, ze kterého Light přebírá komponenty, assety a pravidla.

**Verze 2.0** implementuje šablonu *Sit_sablona_prezentace_v3* (listopad 2026, 26 slidů) a nahrazuje Presentation Design System v1.0 (G11 status update, říjen 2026). Rozměry jsou pro slide 1920 × 1080 px; hodnoty v pt ze šablony se převádějí 1 pt = 2 px.

**Verze 2.1** (listopad 2026) doplňuje systém o to, co šlo vytěžit z oficiálních podkladů ČS: firemní šablony PowerPoint, manuálu ilustrací George a CSAS CookBooku 3.0. Přibyly originály 3D objektů, mockupy a logo ČS, komponenty pro výuku (RuleList, AnnotatedScreen, DoDont), Illustration, Statement a režim report; kicker a status jsou nově 18 px. Barvy se nemění: FutureBanker zůstává navy + modrá, teal a oranžová. Podrobnosti jsou v oddílech **UX a textace**, **Ilustrace a 3D objekty** a **Vztah k designu ČS a George**.

**Verze 2.2** (listopad 2026) doplňuje originály z Figmy a ze šablony Síť: 50 ikon vytažených z PDF šablony ve vektoru, 64 3D objektů z produktových ilustrací George ve 1080–1620 px (celkem 106), originální vektorové tvary ilustrací a katalog 69 produktů s jejich objektem a barevným párem. Komponenty s ikonami (IconCircle, ProcessSteps, StepCards, TabCards, CompareRows) používají originální ikony místo ručně kreslených.

**Verze 2.3** (listopad 2026) doplňuje originály přímo ze souboru šablony *Sit_sablona_prezentace_v3.pptx*: 21 rámečků (7 formátů ve 3 stylech), 37 bublin, pruhů, klínů, rohů a glow linek, 26 3D objektů ve 1080 px (15 nových, 11 nahradilo malé verze; celkem 121) a šestou pózu Bankéře budoucnosti s tabletem. Přechody rámečků v CSS odpovídají originálu (modrý a ocelový vodorovně, tmavý svisle) a přibyla komponenta Frame.

**Verze 2.4** (listopad 2026) zapisuje poznatky ze zkušebního decku „Rollout nové adaptace“: nejmenší text na slidu je 24 px (kicker, status, zdroj, patička), pásma slidu mají pevné souřadnice a akční lišta pevnou polohu, karty v řadě mají stejnou výšku, srovnání „před a po“ má tealovou variantu. Nový oddíl **Pravidla sazby slidu** shrnuje měřitelná pravidla a kontrolu, kterou dělá ten, kdo deck staví; oddíl **Slidy v Claude Slides** popisuje převod do formátu Slides.

**Nové komponenty jsou povolené**, ale musí vzniknout jen z tokenů tohoto systému (barvy, typografie, mezery, rádiusy, glow) a z pravidel níže. Nic se nevymýšlí mimo něj.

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

### Barva nese význam

| Význam | Text a čísla | Plochy a linky |
|---|---|---|
| Fakt, stav, zkušenost, minulé období | `blue-tint` | `blue-400`, `blue-600` |
| Změna, hotovo, dohodnuto, akce, rozhodnutí | `teal-tint` | `teal-500`, `teal-600` |
| Ladíme, výhrada, otevřené, riziko | `orange-tint` | `orange-400`, `orange-500` |
| Neutrál, srovnávací řada, hlavička | `ink`, `ink-muted` | `navy-500`, `navy-600` |

Sémantické aliasy: `signal-fact`, `signal-change`, `signal-caution`; graf: `chart-focus`, `chart-muted`, `chart-axis`.

V Light jsou `blue-tint` #135EE2, `teal-tint` #017273 a `orange-tint` #B14321 tmavší tóny pro text na světlém, ne světlé tinty. Názvy tokenů jsou stejné jako v tmavém systému, aby komponenty a decky šly mezi oběma systémy přepnout výměnou tokenů. Na oranžové výplni je text a ikona `ink`, na modré, teal a ocelové `ink-inverse`.

**Oranžová je třetí akcent, ne jen varování.** V sadách, kde barva rozlišuje položky (Varianta A/B, kroky procesu, SWOT, štítky, kruhy ikon), se používá rovnocenně s modrou a tealem v pořadí **oranžová → teal → modrá** (krok 01 oranžový, 02–03 teal, 04–05 modrý; SWOT S oranžová, W modrá, O teal, T modrá). Pro KPI číslo zůstává oranžová jen u hodnoty s výhradou („24 h“ vedle seznamu, „Q4“ nedokončené období) — nikdy pro pozitivní výsledek. Na jednom slidu max. jedna oranžová sada nebo jeden oranžový prvek.

Plochy od nejsvětlejší: `ground` #FFFFFF (~70 % slidu) → `surface` #E3EBF4 (karta) → `surface-raised` (milník) → `surface-callout` (lišta, citát) → `navy-500` (hlavička tabulky, štítek, kruh ikony; text na ní `ink-inverse`). Linky `rule`. Text `ink` #0D1B2A, popisy `ink-muted` #44576A, zdroj a patička `ink-faint`. Tmavé karty se nepoužívají: tmavá je jen hlavička tabulky, štítky, kruhy ikon, záložky karet, panel ilustrace, rámečky a destička loga.

Poměr barev: ~70 % ground, ~18 % povrchy, ~12 % akcent.

### Typografie

Jediná rodina **Inter** (Google Fonts, `--font-sans`; fallback Segoe UI, Arial). Škála ze slidu Barvy a typografie, v px na plátně 1920 × 1080:

| Styl | pt | px / řez | Použití |
|---|---|---|---|
| `slide-title` | 40 | 80 / 800 | nadpis slidu |
| `slide-title-cover`, `slide-section-title` | 48 / 44 | 96, 88 / 800 | titul, předěl |
| `slide-subhead` | 20 | 40 / 700 | nadpis sloupce, položka obsahu, SWOT |
| `slide-label` | 18 | 36 / 700 | label v kartě a kroku |
| `slide-body` | 16 | 32 / 400 | odrážky 1. úrovně, seznam, lišta, tabulka |
| `slide-body-sm` | 14 | 28 / 400 | popisy (`ink-muted`), odrážky 2. úrovně |
| `slide-caption` | 13 | 26 / 400 | komentář, lead |
| `slide-source`, `slide-footer` | 12 | 24 | zdroj, patička |
| `slide-kpi` / `slide-kpi-sm` | 48 / 40 | 96, 80 / 500 | velká čísla v tintě |
| `slide-metric` | 28 | 56 / 700 | sekundární metrika |
| `slide-kicker`, `slide-status` | 12 | 24 / 700, +0,14 em | verzálky |
| `slide-statement` | 95 | 190 / 800 | jedno sdělení přes slide (L17) |
| `report-body`, `report-label` | 12 | 24 / 400, 700 | režim report (L20) |

Hierarchii nese řez a velikost, ne barva. Nejmenší text na slidu je 24 px. Velká čísla vždy v tintě (modrá / teal / oranžová), nikdy v `ink`.

### Grid a spacing

Okraje `space-12` (96 px), 12 sloupců, gutter `space-4` (32 px). Pevná pásma obsahového slidu: horní linka `border-topline` (gradient `blue-400` → `teal-500` 65 % → `orange-400`, přes šířku obsahu) → kicker y 58 → titulek y 106–279 (vždy výška dvou řádků) → obsah y 343–916 → akční lišta y 823–916 (u spodní hrany pásma obsahu) → zdroj y 946 → patička y 1006 („Název projektu“ vlevo, číslo slidu vpravo).

Škála: `space-1` 8 · `space-2` 16 · `space-3` 24 · `space-4` 32 · `space-6` 48 · `space-8` 64 · `space-12` 96. Rádiusy: `radius-sm` 6 (lišta, tabulka, rámečky), `radius-md` 8 (karty), `radius-lg` 12 (skleněný štítek), `radius-pill` (štítky), `radius-circle` (kruhy ikon).

Dělení obsahu: 3 + 3 + 3 + 3 (KPI + boční seznam), 5 + 7 (popis + tabulka, graf + karty 7 + 5), 3 + 3 + 3 + 3 (tři sloupce + zvýrazněná karta), 6 + 6 (dvě varianty, dva sloupce, 2 × 3 karty), 5 × 1 (proces), 6 + 6 (SWOT text + bubliny).

### Linky, glow a bubliny

Struktura vzniká 1px linkami (`rule`) nad sloupci a pod položkami, barevnými linkami 3 px nad kartami a 4px okrajem lišt a variant. Stíny se nepoužívají; místo nich **glow** (box-shadow v barvě akcentu): `glow-glass` tříbarevný na štítku VISUAL ASSETS, `glow-orange` / `glow-teal` na štítcích Varianta A/B, `glow-blue` + `glow-teal` na kartě citátu, GlowLine jako dekorativní oddělovač. V Light má glow nižší krytí (50–60 %), aby na bílé nepůsobil jako stín.

**Bubliny (bloby):** rozostřené skvrny `blue-400` / `teal-500` / `orange-400` / `navy-500`, `blob-hero` 560 px tříbarevný vpravo na titulu, obsahu a předělu; `blob-accent` 320 px jednobarevný jako podklad SWOT písmen nebo karty u grafu. Na obsahovém slidu max. 1 blob za kartou, nikdy za čísly ani grafem. Originály PNG (včetně pruhů, klínů, rohů a glow linek) vznikly pro tmavé pozadí a jsou v `assets/Bubliny/`: do PowerPointu se vkládají ony, v HTML je kreslí GlowBlob a GlowLine z tokenů. Horizont (`fb-horizon`) jen na slidu Děkujeme a timeline.

### Tisk a barvoslepost

Změřeno 25. 11. 2026 na tónech textu (`blue-tint`, `teal-tint`, `orange-tint`) a na linkách (`blue-400`, `teal-500`, `orange-400`); rozdíl barev jako ΔE, pod 10 se barvy špatně rozlišují.

- **Barvoslepost:** při protanopii a deuteranopii zůstávají všechny tři barvy rozlišitelné (ΔE nejméně 40). Při vzácné tritanopii se k sobě blíží modrá a teal (ΔE 12–17).
- **Černobílý tisk:** tři tóny textu vyjdou jako stejná šedá (ΔE pod 1) a modrá linka splyne s tealovou (ΔE 1,6). Řady v grafu se rozliší, zvýrazněná je tmavší (ΔE 25).
- **Pravidlo:** význam nikdy nenese jen barva. KPI s výhradou říká výhradu v popisu, lišta má label, varianty mají štítek, Ano / Ne má ikonu a slovo. Materiál pro černobílý tisk se před odesláním zkontroluje ve stupních šedi.
- **Linky nejsou nositel informace:** oranžová linka má na bílé 2,3:1 a na kartě 1,9:1, tealový okraj lišty 2,5:1. Brandové akcenty se kvůli tomu netmaví; co má být čitelné, je text vedle nich.

## Kompozice slidů

| Kód | Kompozice | Komponenty | Lišta |
|---|---|---|---|
| L1 | Titul | TitleSlide, GlowBlob hero | — |
| L1a | Obsah | Agenda (4 položky), GlowBlob / obrázek vpravo | — |
| L1b | Předěl sekce | SectionDivider, GlowBlob | — |
| L2 | KPI řada + boční seznam + metrika | KpiTile ×3, SideList, MetricStack | Rozhodnutí |
| L3 | Tři sloupce + zvýrazněná karta | Column (zjistili / ladíme / měníme), NumberedList, HighlightCard | Rozhodnutí |
| L4 | Popis + metriky + tabulka | DataTable, MetricStack ×2 | Další krok |
| L5 | Graf + dvě karty | ChartCard (bar), KpiTile sm (fakt + výhrada) | — / Jak výsledek čteme |
| L6 | Odrážky | Bullets (1 + 2 úroveň) | — |
| L7 | Dva sloupce odrážek | Bullets ×2 pod Column head | — |
| L8 | Pět kroků + dvě varianty | ProcessSteps s IconCircle, VariantCards | Rozhodnutí |
| L9 | Proces s kartami (schody) | StepCards 5 (barvy oranžová → teal → modrá) | — |
| L10 | 2 × 3 záložkové karty | TabCards | — |
| L11 | Varianta A vs. B; Dnes vs. Nově | GlowLabel A/B, CompareRows (u „před a po“ je nový stav teal) | — |
| L12 | SWOT | Swot (4 kvadranty) + GlowBlob s písmeny | — |
| L13 | Timeline | Timeline (4 zastávky) | — |
| L14 | Klíčová myšlenka | QuoteCard | — |
| L15 | Děkujeme | ThankYou + horizont | — |
| L16 | Hero číslo + metriky (rozšíření z v1) | slide-kpi-hero, KpiTile | Jak výsledek čteme |
| L17 | Statement | Statement, GlowBlob hero | — |
| L18 | Obrazovka + pravidla (výuka) | AnnotatedScreen 3 sloupce + RuleList 9 sloupců | — / Další krok |
| L19 | Ano / Ne | DoDont (max. 2 dvojice) | — |
| L20 | Report | ReportText (2 sloupce) | Rozhodnutí / Další krok |
| L21 | Text + ilustrace | Bullets nebo Column 7 sloupců + Illustration 5 sloupců | — |

Anatomie obsahového slidu: Kicker → Tvrzení (titulek) → Důkaz (3–5 jednotek) → Implikace (lišta) → Zdroj → Patička.

## Ikonografie a obraz

- **Ikony:** jedna sada 50 originálních ikon ze šablony (vektory v `assets/Ikony/`, mřížka 24 px, barva `blue-600` na ground; pro HTML cesty v `ikony.json` a třída `fb-icon`). V kruhu `IconCircle` 112 px (navy / teal / modrá / oranžová) u kroků, rozcestníků a timeline; `icon-inline` 48 px v záložce karty a v řádku srovnání. Datové a statusové slidy bez ikon.
- **3D objekty** (121 originálů ve stylu George v `assets/3D-objekty/`, třídy L / M / S podle rozlišení; objekt k produktu určuje Katalog produktových ilustrací George): titul, předěl, tréninkový obsah; max. 2 na slide, bez podkladu, nikdy vedle čísel. Objekt se nezvětšuje nad zdroj (`object-3d-l` 560, `object-3d-m` 280, `object-3d-s` 120 px) a nemíchá se s emoji ani jinou 3D sadou.
- **Ilustrace** (komponenta Illustration): 3D objekt + jeden vektorový tvar + 2 doplňky na chladném panelu (`navy-500` + `teal-600`, `navy-600` + `blue-600`, `blue-600` + `blue-400`). Tvar nesmí působit jako stín objektu; pravidla jsou v oddílu Ilustrace a 3D objekty.
- **Mockupy** (`assets/Mockupy/`: telefon, ruka s telefonem, notebook s George): podklad pro AnnotatedScreen; do hotového materiálu patří aktuální český screenshot s demo daty.
- **Postava Bankéř budoucnosti** (6 póz): průvodce adaptací. Póza = funkce: tablet úvod, zkřížené ruce shrnutí, neutrální stoj, otevřené dlaně otázka, ruka nahoru další krok, ukazuje na diváka úkol.
- **Česlav** (realistický avatar, celá postava a portrét): jen pro obsah o Česlavovi, vpravo, na `ground` bez blobu. V Light jen portrét a neutrální póza (průhledné pozadí); tři pózy na černém pozadí se nepoužívají.
- **Loga:** mark síť v teal přímo na `ground` (titul a BRAND slide, vpravo nahoře). Ostatní loga jsou jen bílá (síť bílá, síť s glow, ČESKÁ spořitelna | Future Lab, oficiální logo ČESKÁ spořitelna): na titulu a závěru leží na tmavé destičce `.fb-logo-plate` (`logo-plate`), nikdy přímo na bílé. Na obsahových slidech bez loga.
- **Rámečky** (komponenta Frame, originály v `assets/Ramecky/`): 7 formátů (1 : 1, 4 : 3, 16 : 9, 2 : 1, 3 : 1, 4 : 1, 6 : 1) ve třech stylech (modrý, ocelový, tmavý) jako podklad obrázků, screenshotů a grafů; `radius-sm`. Modrý nese hlavní obsah a je jeden na slide; na slidu max. dva styly.
- **Grafy:** jen když tvar dat nese sdělení. Sloupec nebo čára, zvýrazněná řada `chart-focus`, srovnávací `chart-muted`, osa `chart-axis`, přímé popisky nad sloupci, legenda jen u dvou období. Titulek slidu = závěr, který graf dokládá. Vedle grafu max. 2 karty (fakt modrá, výhrada oranžová). Poznámka „Zdroj: …“ pod grafem.
- **Fotografie:** žádné fotobanky. Výjimka: reálná pobočka nebo tým v duotónu navy, v rámečku.

**V systému jsou originály:** `assets/Loga/` (síť bílá, síť teal, síť glow, ČS · Future Lab) a `assets/Postavy/` (Bankéř budoucnosti 6 póz, Česlav portrét + 4 postavy). Dále `assets/3D-objekty/` (121 objektů), `assets/Ikony/` (50 ikon + `ikony.json`), `assets/Mockupy/` (3), `assets/Bubliny/` (37), `assets/Ramecky/` (21) a oficiální logo ČS v `assets/Loga/`. V náhledech a dokumentech se assety vkládají přes `/_blob/<id>` z indexu, nikdy překreslené.

## Anti-patterns

Míchání písem (Verdana, Tahoma, Arial vedle Interu) · tmavé karty na světlém · bílé logo bez destičky · `ink` na modré, teal nebo ocelové výplni · bílý text na oranžové výplni · slepené mezery v PDF exportu · jméno ve dvou podobách · překlep v popisu hero čísla · číslo odtržené od jednotky · písmeno nesedí k popisku (SWOT: S oranžová, W modrá, O teal, T modrá) · lorem ipsum a anglické vzory · titulek jako téma · titulek s tečkou · titul bez hierarchie · plovoucí lišta · glow, bloby a ikony jako dekorace · více než 5 odrážek · oranžová u pozitivního čísla · stín místo linky · emoji vedle 3D objektů · míchání 3D sad · vektorový tvar jako stín objektu · objekt zvětšený nad rozlišení zdroje · aubergine, levandulová, růžová a indigo ve struktuře slidu · bod na obrazovce bez pravidla · jednopísmenná předložka na konci řádku · bankovština („nyní“, „dle“, „lze“) · ručně kreslená nebo cizí ikona místo sady ze šablony · text menší než 24 px · karty v řadě s různou výškou · předěl jen u jedné sekce · postava nebo objekt mimo osu bubliny · akční lišta s obsahem, který není z podkladů.

**Kontrola před odesláním:** projít PDF slide po slidu: mezery, jména, jednotky, zdroj, číslování patičky, smazané pomocné slidy, žádný `[DOPLNIT]`.

## Pravidla sazby slidu

Měřitelná pravidla ze zkušebního decku. Kdo je dodrží už při stavbě, nemusí slidy dodatečně rovnat.

- **Pásma jsou pevná.** Kicker y 58, titulek y 106–279, status tag y 293–323 (v mezeře pod titulkem, obsah neposouvá), obsah y 343–916, akční lišta y 823–916, zdroj y 946, patička y 1006. Titulek má vždy výšku dvou řádků, takže obsah začíná na všech slidech stejně. Lišta sedí u spodní hrany pásma obsahu; když je obsah krátký, zůstane nad ní volné místo a lišta se neposouvá. V HTML třída `fb-slide--zoned`.
- **Titulek:** nejvýš 2 řádky po zhruba 25 znacích. Zalomení se určuje ručně, řádky jsou podobně dlouhé a žádný nekončí jednopísmennou předložkou ani spojkou.
- **Nejmenší text je 24 px** (kicker, status, zdroj, patička, popisek komponenty). Tělo 28–32 px.
- **Karty v jedné řadě mají stejnou výšku a stejnou stavbu.** Číslo kroku nebo hodnota sedí u spodní hrany karty (`fb-stepcards--even`). Název kroku je na jeden řádek (v pěti sloupcích do 12 znaků), popis má nejvýš 3 řádky po zhruba 17 znacích.
- **Sousední bloky v řadě mají podobnou výšku.** Bloky, které si ve sloupcích odpovídají, mají stejný počet řádků, aby popisky pod nimi držely společnou linku. Boční seznam vedle řady KPI má nejvýš 2 položky po 2 řádcích; delší seznam patří na vlastní slide.
- **Osa obrazu vpravo.** Bublina, postava a 3D objekt na titulu a předělech mají společný střed x 1425 px a objekt je vycentrovaný na bublinu. Postava stojí spodní hranou na y 1020, ne na hraně slidu.
- **Předěly.** Buď má předěl každá sekce a čísla jdou po sobě (01, 02 …), nebo žádná. Každý předěl má jiný 3D objekt.
- **Barva u „před a po“.** Dnešní stav oranžová, nový stav teal (`fb-compare--change`). Modrá zůstává pro fakt a pro srovnání dvou rovnocenných variant.
- **Akční lišta** jen u kompozic, které ji mají v tabulce kompozic, a jen s obsahem z podkladů. Návrh autora se označí jako návrh.
- **Tvar za objektem v ilustraci.** Z tvaru musí být vidět oblá hrana, ne jen rovné strany. Za široký objekt patří kruh, čtvrtkruh jen za úzký objekt.
- **Rozsah tvrzení.** Slova jako „každý“, „všichni“ nebo „celá síť“ jsou v titulku jen tehdy, když je podklady potvrzují. Plán se píše v budoucím čase a označí se jako plán.
- **Formulace drží zdroj.** Shrnutí nesmí přidat nic, co ve zdroji není; každé tvrzení se před předáním porovná s podkladem.
- **Zkratky** (N2, baseline) se při prvním použití vysvětlí, pokud publikum není z distribuce.
- **Měřená kontrola na závěr.** Po sestavení se slidy vykreslí a změří: stejná poloha kickeru, titulku, obsahu, lišty a patičky na všech slidech; shodná výška karet v řadě; společný střed vycentrovaných prvků; žádný přetékající text a žádné nechtěné zalomení. Kontrolu dělá ten, kdo deck staví, bez vyzvání a před předáním.

## Další oddíly

- **UX a textace** (`ux-a-textace.md`): desatero materiálů, pravidla textace a limity délky, vzor pravidla + anotovaná obrazovka.
- **Ilustrace a 3D objekty** (`ilustrace.md`): anatomie, rozměry, zarovnání a barevné páry ilustrace.
- **Katalog produktových ilustrací George** (`katalog-ilustraci.md`): 69 produktů a k nim objekt, doplňky a barevný pár.
- **Vztah k designu ČS a George** (`vztah-k-cs-a-george.md`): co je společné, čím se FutureBanker liší, referenční paleta George, kdy použít oficiální šablonu.
- **Slidy v Claude Slides** (`slidy-v-claude-slides.md`): co formát Slides neumí, čím se to nahrazuje, kostra stylů decku a blok tokenů Light pro `deck.css`.
- **Rozdíly proti tmavému FutureBanker** (`rozdily-proti-tmavemu.md`): tabulka tokenů obou systémů, rozdíly ve stylech a assetech, postup převodu decku.

Nejdůležitější z nich: jedna akce na slide · všechno k rozhodnutí je na slidu · žádná bankovština, aktivně a na člověka · nadpis 4–5 slov bez tečky, číslo patří do nadpisu · směrem ke klientům vždy „Česká spořitelna“ · materiál pro klienty a média se dělá v oficiální šabloně, ne ve FutureBanker.

## Komponenty

Kostra: SlideFrame · TitleSlide · Agenda · SectionDivider · ThankYou. Sdělení: ActionBar · QuoteCard · Chip · GlowLabel · Statement. Data: KpiTile · MetricStack · HighlightCard · DataTable · ChartCard. Struktura: Column · NumberedList · SideList · Bullets · TabCards · VariantCards · ReportText. Proces: ProcessSteps · StepCards · Timeline · CompareRows · Swot. Dekor: IconCircle · GlowBlob · GlowLine · Frame · Illustration. Výuka: RuleList · AnnotatedScreen · DoDont. Styly v `components/bundle.css` (třídy `fb-*`), všechny hodnoty přes tokeny.
