# Design systémy – Retail Learning & Development

Design systémy pro prezentace, one-pagery, thumbnaily, bannery a další vizuály retailového vzdělávání České spořitelny (síť / ČS Future Lab). Repo obsahuje **tři samostatné systémy** a všechny jejich assety: ikony, loga, 3D objekty George, postavy, mockupy, bubliny, rámečky a pozadí slidů.

Stav k 20. 12. 2026.

## Nejdřív se zeptej, ve kterém designu

Než AI (nebo kdokoli z týmu) začne tvořit prezentaci, one-pager, vizuál nebo jiný materiál, zeptá se:

> **Ve kterém designu to chceš: George (výchozí), FutureBanker Tmavý, nebo FutureBanker Světlý?**

- Když to zadání už říká, neptá se znovu.
- Když odpověď nepřijde, použije **George** a ve výstupu napíše, že ho použil.
- Jeden materiál = jeden design. Systémy se v jednom materiálu nemíchají.
- Materiály pro klienty a média se dělají v oficiální šabloně ČS, ne v těchto systémech.

## Tři systémy

| Složka | Systém | Jak vypadá | Kdy |
|---|---|---|---|
| [`george/`](george/) | **George design systém** (výchozí) | bílá plocha, barva podle sekce (modrá / teal / navy), 3D objekty a tvary George, Inter | vše nové, pokud zadání neřekne jinak |
| [`futurebanker-tmavy/`](futurebanker-tmavy/) | **FutureBanker Tmavý** | tmavé plátno navy, modrá / teal / oranžová podle významu, Inter | když chceš tmavý FutureBanker (plátno v tmavém sále, BRAND slidy síť, starší tmavé materiály) |
| [`futurebanker-svetly/`](futurebanker-svetly/) | **FutureBanker Světlý** | bílé plátno, stejné komponenty jako tmavý, glow linky a bubliny | když chceš světlý FutureBanker (úpravy starších světlých materiálů) |

Všechny tři systémy jsou živé a rovnocenné; výchozí je George. Stejné systémy jsou v Claude jako design systémy „George design systém“, „FutureBanker Tmavý“ a „FutureBanker Světlý“.

## Rychlý start

**George:**
1. Přečti [`george/GUIDE.md`](george/GUIDE.md) (pravidla) a [`george/README.md`](george/README.md) (přehled souborů).
2. Zkopíruj HTML vzor z `george/layouty/` (slidy 1920 × 1080), `george/onepagery/` (A4) nebo `george/formaty/`.
3. Připoj Inter, `tokens-v2.css` a `components-v2.css`; nové styly jen z tokenů.
4. Kontrola: `python3 george/_generator/kontrola/kontrola.py` (Playwright) musí projít 14/14.

HTML soubory otevírej přímo v Chrome; odkazují relativně na `../assets/` a `../assets-v2/`, proto drž strukturu složek.

**FutureBanker Tmavý a Světlý:** pravidla jsou v `README.md` dané složky, tokeny v `tokens.json`, komponenty v `components/<Komponenta>/` (návod `README.md`, náhled `preview.html`, styly `components/bundle.css`). Tmavý systém obsahuje i světlý režim (`data-theme`); v systému FutureBanker Tmavý se tvoří v režimu dark. Původ a mapa assetů: [`futurebanker-assety/PUVOD.md`](futurebanker-assety/PUVOD.md).

## One-pagery George

| Soubor | Typ | Kdy |
|---|---|---|
| `OP1-briefing.html` | briefing | zadání a kontext projektu |
| `OP2-tahak.html` | tahák | postup pro bankéře / lektora |
| `OP3-report.html` | report | výsledky a další kroky |
| `OP4-rozhodnuti.html` | rozhodovací podklad | dvě varianty, doporučení, dopad v Kč, zaškrtávací zadání pro rozhodovatele |
| `OP5-pruvodce.html` | průvodce s mapou kroků | tahák pro zadavatele: mapa 4 zastávek, checklist, tok, vidlička, schody měření |

OP4 a OP5 vznikly 7. 12. 2026 ze dvou interních one-pagerů (rozhodovací podklad pro core team a tahák pro business partnery). Šablony mají místo interních čísel ukázková data (štítek **Ukázková data**) a hranaté závorky `[…]` na místech k doplnění. Náhledy: [`george/onepagery/nahledy/`](george/onepagery/nahledy/). Interní originály v tomto veřejném repu nejsou. Pravidla stylu: GUIDE.md, oddíl 15.

## Assety

| Složka | Obsah | Počet |
|---|---|---|
| `george/assets/Ikony/` | ikony SVG + `ikony.json` | 50 |
| `george/assets/Loga/` | loga ČS, Erste Group, mark sítě | 5 |
| `george/assets/3D-objekty/` | 3D objekty George (hlavní ilustrace) | 121 |
| `george/assets/Postavy/` | bankéř a Česlav | 11 |
| `george/assets/Mockupy/` | George v telefonu a notebooku | 3 |
| `george/assets-v2/` | tvary George, vzory pozadí, Česlav vyříznutý do průhledného PNG | 8 + 9 + 3 |
| `futurebanker-assety/Bubliny/` | rozostřené bubliny a glow linky ze šablony Síť (FutureBanker Tmavý v režimu dark a Světlý) | 37 |
| `futurebanker-assety/Ramecky/` | rámečky obrázků (FutureBanker Tmavý a Světlý) | 21 |
| `podklady/pozadi-slidu-ceslav/` | pozadí slidů s Česlavem (modrá, fialová, tmavě modrá, tmavě zelená), 1920 × 1080 | 4 |

Popis každé sady je v `README.md` dané složky. FutureBanker Tmavý a Světlý používají stejné ikony, loga, 3D objekty, postavy a mockupy jako George (ověřeno shodou souborů); v repu jsou proto jen jednou, v `george/assets/`.

## Původ obsahu

| Část | Zdroj |
|---|---|
| `george/` | second-brain, `_meta/skills/george-design-system/` (skill `george-design-system`) |
| `futurebanker-tmavy/` | design systém „FutureBanker“ na claude.ai (verze 3.2, 28. 11. 2026), od 20. 12. 2026 „FutureBanker Tmavý“ |
| `futurebanker-svetly/` | design systém „FutureBanker Light“ na claude.ai (verze 1.13, 25. 11. 2026), od 20. 12. 2026 „FutureBanker Světlý“ |
| `futurebanker-assety/` | assety design systému „FutureBanker“ (Bubliny, Ramecky) |
| `podklady/pozadi-slidu-ceslav/` | Google Drive, 04_CSAS / 08_Design systémy / FutureBanker / Pozadí slidů Česlav |
| `george/onepagery/OP4–OP5` | one-pagery na claude.ai (25. 11.–7. 12. 2026) |

## Přejmenování 20. 12. 2026

Jen názvy a složky, design se nezměnil.

| Dřív | Teď |
|---|---|
| `futurebanker-cs/` (FutureBanker ČS, v2) | `george/` (George design systém) |
| `archiv/futurebanker-tmavy/` (FutureBanker 3.2) | `futurebanker-tmavy/` (FutureBanker Tmavý) |
| `archiv/futurebanker-svetly/` (FutureBanker Light 1.13) | `futurebanker-svetly/` (FutureBanker Světlý) |
| `archiv/assets/` | `futurebanker-assety/` |
| `archiv/README.md` | `futurebanker-assety/PUVOD.md` |

Názvy CSS tříd a souborů (`tokens-v2.css`, `components-v2.css`, prefixy `c-`, `s-`, `fb-`) zůstaly, aby fungovaly hotové materiály. Rozhodnutí D1 z 28. 11. 2026 („platí jen jeden systém“) nahradilo rozhodnutí z 20. 12. 2026: tři samostatné systémy, výchozí George, před tvorbou se AI zeptá.

## Pravidla použití

- Logo ČS, Erste Group, 3D objekty George a postavy jsou brandové assety České spořitelny. Používají se jen pro materiály ČS podle pravidel daného systému.
- Vymyšlená čísla vždy se štítkem „Ukázková data“.
- Úpravy George dělej v generátoru `george/_generator/`, ne ručně v HTML (kromě OP4 a OP5, které generátor zatím nemá).
