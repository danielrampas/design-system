# Design systém – Retail Learning & Development

Design systémy pro prezentace, one-pagery, thumbnaily, bannery a další vizuály retailového vzdělávání České spořitelny (síť / ČS Future Lab). Repo obsahuje **aktuální systém** (FutureBanker ČS, „spořitelní“ podoba), dva **archivní** systémy (FutureBanker tmavý a FutureBanker Light) a všechny sdílené assety: ikony, loga, 3D objekty George, postavy, mockupy, bubliny, rámečky a pozadí slidů.

Stav k 8. 12. 2026.

## Který systém použít

| Složka | Systém | Stav | Kdy |
|---|---|---|---|
| [`futurebanker-cs/`](futurebanker-cs/) | **FutureBanker ČS (v2)** – bílá plocha, modrá / teal / navy podle sekce, 3D objekty George, Inter | **aktuální** (od 28. 11. 2026) | vše nové: školení, prezentace, one-pagery, formáty |
| [`archiv/futurebanker-tmavy/`](archiv/futurebanker-tmavy/) | FutureBanker 3.2 – původně tmavý FutureBanker 2.4, sloučený s Light do jednoho systému se dvěma režimy (dark / light) | archiv | jen úprava starších materiálů |
| [`archiv/futurebanker-svetly/`](archiv/futurebanker-svetly/) | FutureBanker Light 1.13 – světlá verze tmavého systému (bubliny, glow linky) | archiv | jen úprava starších materiálů |

Pravidlo z rozhodnutí D1 (28. 11. 2026): **platí jen jeden systém**, dva živé systémy by vedly ke smíšeným materiálům. Materiály pro klienty a média používají oficiální šablonu ČS, ne FutureBanker.

## Rychlý start (aktuální systém)

1. Přečti [`futurebanker-cs/GUIDE.md`](futurebanker-cs/GUIDE.md) (pravidla) a [`futurebanker-cs/README.md`](futurebanker-cs/README.md) (přehled souborů).
2. Zkopíruj HTML vzor z `futurebanker-cs/layouty/` (slidy 1920 × 1080), `onepagery/` (A4) nebo `formaty/`.
3. Připoj Inter, `tokens-v2.css` a `components-v2.css`; nové styly jen z tokenů.
4. Kontrola: `python3 futurebanker-cs/_generator/kontrola/kontrola.py` (Playwright) musí projít 14/14.

HTML soubory otevírej přímo v Chrome; odkazují relativně na `../assets/` a `../assets-v2/`, proto drž strukturu složek.

## One-pagery

| Soubor | Typ | Kdy |
|---|---|---|
| `OP1-briefing.html` | briefing | zadání a kontext projektu |
| `OP2-tahak.html` | tahák | postup pro bankéře / lektora |
| `OP3-report.html` | report | výsledky a další kroky |
| **`OP4-rozhodnuti.html`** | rozhodovací podklad (nové) | dvě varianty, doporučení, dopad v Kč, zaškrtávací zadání pro rozhodovatele |
| **`OP5-pruvodce.html`** | průvodce s mapou kroků (nové) | tahák pro zadavatele: mapa 4 zastávek, checklist, tok, vidlička, schody měření |

OP4 a OP5 vznikly 7. 12. 2026 ze dvou interních one-pagerů (rozhodovací podklad pro core team a tahák pro business partnery). Šablony mají místo interních čísel ukázková data (štítek **Ukázková data**) a hranaté závorky `[…]` na místech k doplnění. Náhledy: [`futurebanker-cs/onepagery/nahledy/`](futurebanker-cs/onepagery/nahledy/). Interní originály v tomto veřejném repu nejsou, zůstávají v soukromém second-brainu. Pravidla nového stylu: GUIDE.md, oddíl 15.

## Assety

| Složka | Obsah | Počet |
|---|---|---|
| `futurebanker-cs/assets/Ikony/` | ikony SVG + `ikony.json` | 50 |
| `futurebanker-cs/assets/Loga/` | loga ČS, Erste Group, mark sítě | 5 |
| `futurebanker-cs/assets/3D-objekty/` | 3D objekty George (hlavní ilustrace) | 121 |
| `futurebanker-cs/assets/Postavy/` | bankéř a Česlav | 11 |
| `futurebanker-cs/assets/Mockupy/` | George v telefonu a notebooku | 3 |
| `futurebanker-cs/assets-v2/` | tvary George, vzory pozadí, Česlav vyříznutý do průhledného PNG | 8 + 9 + 3 |
| `archiv/assets/Bubliny/` | rozostřené bubliny a glow linky ze šablony Síť (jen archivní režim dark) | 37 |
| `archiv/assets/Ramecky/` | rámečky obrázků (archivní systémy) | 21 |
| `podklady/pozadi-slidu-ceslav/` | pozadí slidů s Česlavem (modrá, fialová, tmavě modrá, tmavě zelená), 1920 × 1080 | 4 |

Popis každé sady je v `README.md` dané složky. Archivní systémy používají stejné ikony, loga, 3D objekty, postavy a mockupy jako aktuální systém (ověřeno shodou souborů); v repu jsou proto jen jednou, ve `futurebanker-cs/assets/`.

## Původ obsahu

| Část | Zdroj |
|---|---|
| `futurebanker-cs/` | second-brain, `_meta/skills/futurebanker-design-system/` (skill `futurebanker-design-system`), stav 8. 12. 2026 |
| `archiv/futurebanker-tmavy/` | artefakt Design System „FutureBanker“ na claude.ai (verze 3.2, 28. 11. 2026) |
| `archiv/futurebanker-svetly/` | artefakt Design System „FutureBanker Light“ na claude.ai (verze 1.13, 25. 11. 2026) |
| `archiv/assets/` | assety artefaktu „FutureBanker“ (Bubliny, Ramecky) |
| `podklady/pozadi-slidu-ceslav/` | Google Drive, 04_CSAS / 08_Design systémy / FutureBanker / Pozadí slidů Česlav |
| `futurebanker-cs/onepagery/OP4–OP5` | artefakty one-pagerů na claude.ai (25. 11.–7. 12. 2026) |

V archivních systémech se assety v náhledech původně vkládaly přes `/_blob/<id>` artefaktu; mapa názvů souborů na id je v `design-system.json` (`assetGroups`). Podrobnosti v [`archiv/README.md`](archiv/README.md).

## Pravidla použití

- Logo ČS, Erste Group, 3D objekty George a postavy jsou brandové assety České spořitelny. Používají se jen pro materiály ČS podle pravidel v GUIDE.md.
- Vymyšlená čísla vždy se štítkem „Ukázková data“ (D7).
- Úpravy aktuálního systému dělej v generátoru `futurebanker-cs/_generator/`, ne ručně v HTML (kromě OP4 a OP5, které generátor zatím nemá).
