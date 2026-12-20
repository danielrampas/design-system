---
name: george-design-system
description: Tvorba a kontrola prezentací, slidů, one-pagerů, thumbnailů, bannerů a dalších vizuálů pro retailové vzdělávání České spořitelny (síť, ČS Future Lab) ve třech design systémech - George (výchozí), FutureBanker Tmavý a FutureBanker Světlý. Než začne tvořit, zeptá se, ve kterém designu. Použij, když Daniel nebo tým chce udělat či zkontrolovat prezentaci, deck, slide, one-pager nebo vizuál pro ČS.
metadata:
  title: George design systém (a FutureBanker Tmavý a Světlý)
  tema: _meta/skills/george-design-system/SKILL
  stav: aktivni
  aktualizovano: 2026-12-20
---

# George design systém (a FutureBanker Tmavý a Světlý)

Skill pro prezentace, one-pagery, thumbnaily, záhlaví, bannery a další vizuály Retail Education (síť / ČS Future Lab, Česká spořitelna). Od 20. 12. 2026 existují **tři samostatné design systémy**: George (výchozí, dřív „FutureBanker v2“), FutureBanker Tmavý a FutureBanker Světlý. Skill použije kterýkoli agent (Enzo, Jenovéfa, Claude). Obsah a témata pro ČS dál drží Jenovéfa, tenhle skill určuje, jak materiál vypadá.

## Co platí teď

### Nejdřív se zeptej, ve kterém designu
Než začneš tvořit, zeptej se: **„Ve kterém designu to chceš: George (výchozí), FutureBanker Tmavý, nebo FutureBanker Světlý?“** (Daniel 20. 12. 2026).
- Když to zadání už říká, neptej se znovu.
- Když odpověď nepřijde (rutina, běh bez člověka), použij George a ve výstupu napiš, že jsi ho použil.
- Jeden materiál = jeden design. Systémy nemíchej.
- Materiály pro klienty a média používají oficiální šablonu ČS, ne tyto systémy.
- Kontrola hotového vizuálu se neptá: zkontroluj ho podle systému, ve kterém je udělaný.

### Tři systémy
| Systém | Jak vypadá | Kde je |
|---|---|---|
| **George** (výchozí) | bílá plocha, barva podle sekce (modrá / teal / navy), 3D objekty a tvary George, Inter | tahle složka; veřejné repo `danielrampas/design-system`, složka `george/`; design systém „George design systém“ v Claude |
| **FutureBanker Tmavý** | tmavé plátno navy, modrá / teal / oranžová podle významu | veřejné repo, složka `futurebanker-tmavy/` (verze 3.2, tvoř v režimu dark); design systém „FutureBanker Tmavý“ v Claude |
| **FutureBanker Světlý** | bílé plátno, komponenty tmavého systému, glow linky a bubliny | veřejné repo, složka `futurebanker-svetly/` (Light 1.13); design systém „FutureBanker Světlý“ v Claude |

Pravidla, postup a soubory níže platí pro **George**. U FutureBankeru Tmavého a Světlého ber pravidla z `README.md` dané složky ve veřejném repu nebo z design systému v Claude.

### Kdy se použije
Prezentace, deck, slide, one-pager, report, canvas, thumbnail, banner, pozvánka nebo jiný vizuál pro retailové vzdělávání ČS. Taky kontrola hotového vizuálu („zkontroluj mi ty slidy“).

### Postup: nový materiál
1. **Zadání.** Ujasni design (oddíl Nejdřív se zeptej), publikum, cíl a jednu hlavní myšlenku materiálu. Obsah ber od Daniela nebo z `csas/` (přes Jenovéfu nebo paměť), nic nevymýšlej.
2. **Osnova.** Navrhni osnovu slide po slidu: titulek jako celá věta se závěrem, layout z katalogu (tabulka níže), barva sekce. Osnovu ukaž Danielovi dřív, než se staví celé slidy, pokud o hotový výstup rovnou nepožádal.
3. **Stavba.** Kde máš souborový systém a kód (Claude Code, Claude s nástroji na soubory): zkopíruj HTML layoutu z `layouty/`, `onepagery/` nebo `formaty/`, připoj Inter, `tokens-v2.css` a `components-v2.css`, nové styly jen z tokenů. V PPTX drž rozměry 13,333 × 7,5 in, 1 pt = 2 px. Kde soubory nemáš (Enzo v n8n), dodej osnovu a texty slidů s určeným layoutem, barvou a ilustrací.
4. **Kontrola.** Kde jde spustit kód: `python3 _generator/kontrola/kontrola.py` musí projít 14/14. Jinak projdi pravidla níže jako checklist.
5. **Předání.** Krátce: co materiál obsahuje, jaké layouty, co je „Ukázková data“, co je potřeba ověřit.

### Postup: kontrola vizuálu
Projdi pravidla níže jako checklist. Vypiš porušení seřazená podle dopadu na publikum, u každého konkrétní opravu, nakonec jedno TOP 1.

### Layouty
Slidy 1920 × 1080 v `layouty/`: L01 titul split, L02 titul pole, L03 agenda, L04 předěl, L05 tři sloupce, L06 KPI, L07 hero číslo, L08 graf, L09 tabulka, L10 srovnání, L11 proces, L12 harmonogram, L13 citát, L14 statement, L15 obrazovka, L16 ano/ne, L17 cvičení, L18 kvíz, L19 rozhovor, L20 foto + text, L21 závěr, L22 trychtýř, L23 rozhodnutí. One-pagery A4 v `onepagery/` (OP1 briefing, OP2 tahák, OP3 report, OP4 rozhodnutí se dvěma variantami, OP5 průvodce s mapou kroků; styl OP4/OP5 v GUIDE.md, oddíl 15). Formáty v `formaty/` (thumbnaily videa, kurz 1:1, pozvánka 4:5, e-mailová hlavička, intranet banner, záhlaví dokumentu, příspěvek Teams).

### Rozhodnutí z 28. 11. a 20. 12. 2026 (D1–D8)
- D1 (překonáno D8): v2 je MAIN. Light je archiv. Dva živé systémy by vedly ke smíšeným materiálům.
- D2: barva podle sekce, ne podle významu. Modrá úvod a fakta, teal výuka a praxe, navy vedení a data. Význam nese slovo a jediný signál (oranžová = výhrada).
- D3: odvozené barvy a Inter 600 platí. Textové páry kontrast ≥ 4,5 : 1, datové prvky ≥ 3 : 1.
- D4: 3D objekty George jsou hlavní ilustrace. Česlav (realistický) jen v obsahu o Česlavovi. Na jedné ploše nikdy postava a 3D objekt zároveň.
- D5: Česlav je vyříznutý do průhledného PNG. Póza = funkce: portrét citát a úvod, tablet zadání nácviku, zkřížené ruce shrnutí, otevřené dlaně otázka.
- D6: logo Erste Group zastupuje Future Lab, dokud nebude logo Future Lab. Mark sítě jen v lockupu nebo na thumbnailu.
- D7: vymyšlená čísla vždy se štítkem „Ukázková data“ v patičce.
- D8 (20. 12. 2026): tři samostatné systémy, George (dřív v2) výchozí, FutureBanker Tmavý a Světlý rovnocenné. Před tvorbou se AI zeptá, ve kterém designu. Jen přejmenování a úklid, design beze změny.

### Pravidla, která se musí dodržet
- Plátno 1920 × 1080 px, okraje 96 px, 12 sloupců, mezera 32 px. V PPTX 13,333 × 7,5 in, 1 pt = 2 px.
- Pevná pásma obsahového slidu: kicker y 64, titulek 118–274 (vždy rezervuj 2 řádky), tělo od 330, lišta závěru 876, patička 1006.
- Písmo Inter, jen stupně škály. Slide: hero 280/600, display 144/700, section 128/700, kpi 120/600, cover 116/700, title 72/700, kpi-s 72/600, quote 64/500, title-s 56/700, h3 40/700, lead 34/400, h4 32/700, body 32/400, label 30/600, small 28/400, meta 24/600. Minimum 24 px.
- Barvy sekcí: modrá #2870ED (text #135EE2), teal #017273, navy #1C425C. Signál oranžová #B14321 jen pro výhradu. Text ink #0D1B2A, ink-2 #44576A, ink-3 #5F6F80 (min. 24 px). Plocha `paper` jen pro lištu závěru, kartu situace a doporučenou variantu.
- Jeden akcent na plochu. Bez karet, stínů, přechodů, záře a ikonových kruhů. Obsah stojí na linkách. Dekorace = pole + jeden tvar George + jeden 3D objekt.
- Titulek je závěr, ne téma. Celá věta, max. 2 řádky (asi 45–60 znaků na celou šířku, asi 35 v půlovém panelu). Jedna myšlenka na plochu.
- Grafy jen přes tokeny chart. Minulost šedě, aktuální v barvě sekce, přímé popisky, bez legendy a mřížky. Tvarové odstíny (#4A8EF0, #02A3A4) nikdy nenesou text.
- Logo: bílé jen na barevném poli. Obsahové slidy jsou bez loga.
- Stav (doporučeno, správně, aktuální) nesmí posunout obsah. Řešení kvízu patří až na další slide.
- Nové styly jen z tokenů. Před předáním musí projít kontrola layoutů.

### Hranice
- Nic nepublikuj, neposílej ani nekupuj (fonty, šablony, stock) bez Danielova výslovného souhlasu.
- Daniel je v designu náročný a spíš spouští včas a iteruje: odlišuj, co musí být hotové před použitím a co může počkat. Špatný koncept radši zahodit než donekonečna ladit (28.–29. 11. 2026 zrušil dashboard „Operační středisko“: „ten UX je stále strašný“, „Zrušte to“).

### Soubory skillu
Celý George leží v téhle složce: `GUIDE.md` (podrobná pravidla), `README.md` (přehled souborů), `AUDIT-LOG.md`, `tokens-v2.css`, `components-v2.css`, `layouty/`, `katalog/`, `formaty/`, `onepagery/`, `loga/`, `assets-v2/`, `_generator/` (generátor a kontrola `_generator/kontrola/kontrola.py`) a `assets/` (ikony, loga, 121 3D objektů George, postavy, mockupy).

## Naučené lekce
Lekce z Danielových oprav, schválené ve smyčce učení.

## Chronologie
- 2026-12-20: v2 přejmenovaný na George design systém, skill `futurebanker-design-system` na `george-design-system` (složka přesunutá, nic nesmazáno). FutureBanker Tmavý a Světlý už nejsou archiv, ale samostatné systémy. Před tvorbou se AI zeptá, ve kterém designu; výchozí George. Design beze změny (Daniel 20. 12. 2026: „Udělej je samostatně. Všechny 3.“, „Výchozí bude George“, „Úpravou zatím myslím jen přejmenování a úklid“). Do té doby platilo „jen jeden systém“ (D1).
- 2026-11-28: v2 vyhlášen jako jediný hlavní systém. Light zůstává archivem.
- 2026-12-01: zapsáno do second-brain. Správu design systému dostal Designer (Daniel, 1. 12. 2026).
- 2026-12-01: zdrojové soubory, ikony a assety zapsány do repa (Daniel schválil). Obsah pracovní složky `navrh-v2/` přesunut přímo do téhle složky.
- 2026-12-06: převedeno do standardního formátu Agent Skills (`SKILL.md` s `name` a `description`) a sloučeno s agentem Designer, který byl jen tímhle skillem (Daniel 6. 12. 2026: „designer i linkedin jsou skutečně jen skilly dělat design (prezentace, one pagery) v designu future banker“). Do té doby popis ležel v `_meta/skills/futurebanker-design-system.md` a skill spravoval agent Designer.

## Otevřené body / termíny
- Žádné.

## Zdroje
- Pokyn Daniela 20. 12. 2026 v chatu: tři samostatné design systémy, výchozí George, otázka na design před tvorbou, úprava veřejného repa i second-brainu (daniel, 2026-12-20).
- Skill `futurebanker-design-system` (SKILL.md na claude.ai), GUIDE.md FutureBanker v2, rozhodnutí D1–D7 z 28. 11. 2026 (design-system, 2026-11-28).
- Pokyn Daniela 1. 12. 2026: design systém Future Banker patří Designerovi (agent-kontext, 2026-12-01).
- Profil agenta Designer, archivován v [`_meta/agenti/archiv/designer.md`](../../agenti/archiv/designer.md) (agent-kontext, 2026-12-01).
- Daniel 6. 12. 2026 v Claude Code: Designer a LinkedIn jsou jen skilly (agent-kontext, 2026-12-06).
