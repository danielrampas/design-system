# Ilustrace a 3D objekty

Pravidla z oficiálního manuálu ilustrací George (Barevnost, Elementy ilustrace, Sestavení ilustrace, Hero ilustrace, Product page, Web) převedená na plátno 1920 × 1080 a do barev FutureBanker. Rozměry z Figmy jsou ×2. Komponenta: **Illustration**; soubory: `assets/3D-objekty/`.

## Anatomie

1. **Hlavní 3D objekt.** Jeden. Umisťuje se pocitově podle hmoty objektu, ne podle okrajů obrázku.
2. **Vektorový tvar.** Jeden z osmi schválených (čtverec, kruh + pilulka, kruh, přesýpací hodiny, dva kruhy, šikmá pilulka, oblouk, čtvrtkruh), strana max. 360 px (`illustration-shape`). Doplňuje objekt; **nesmí působit jako jeho stín**.
3. **Doplňky.** Dva, výjimečně tři: nejčastěji mince a hvězdičky (`mince-zlata*`, `hvezdicka-*` v `assets/3D-objekty/`), případně jiný předmět, který dává v ilustraci smysl. Různé velikosti, zhruba 1 : 1,6.

## Rozměry

| Co | Figma (zdroj) | Na slidu | Token |
|---|---|---|---|
| Celá ilustrace (product page) | 343 × 246 | 686 × 492 px | `illustration-w`, `illustration-h` |
| Vnitřní bezpečná zóna | 251 × 182 | 502 × 364 px | `illustration-inner-w`, `illustration-inner-h` |
| Vektorový tvar, strana max. | 180 | 360 px | `illustration-shape` |
| Hero (onboarding, tour) | 375 × 260 nativní · 608 × 260 web | 750 × 520 · 1216 × 520 px | — |

Bezpečná zóna je zhruba 73 % šířky a 74 % výšky: objekt, tvar i doplňky leží uvnitř, okraj zůstává volný.

## Zarovnání a ořez

- Na střed zóny jde **buď tvar, nebo celý objem** (tvar + objekt dohromady). Nikdy jen objekt s tvarem vyoseným do rohu.
- Objekt smí tvar citlivě přesahovat nebo jím být oříznutý (peněženka vystupující z kruhu).
- Doplňky leží proti těžišti objektu, ne v řadě.

## Barva

Zdroj říká: ilustrace je monochromatická nebo z analogických barev, pozadí + tvar tvoří schválený pár, tvar může mít 50 % krytí. Vždy se bere v potaz i barva samotného objektu (modrý foťák na modré ano, červený štít na zelené ne).

FutureBanker používá jen páry, které leží v jeho paletě:

| Pár FutureBanker (panel + tvar) | Odpovídá oficiálnímu páru | Třída |
|---|---|---|
| `navy-500` + `teal-600` | Stone + Teal | `.fb-illu` |
| `navy-600` + `blue-600` | EPB blue nebo Indigo + Fallback | `.fb-illu--navy` |
| `blue-600` + `blue-400` | Fallback + #199CF9 | `.fb-illu--blue` |
| bez panelu na `ground`, tvar `blue-600` | — | `.fb-illu--bare` |

Krytí tvaru 50 %: `opacity-shape-soft` (`.fb-illu__shape--soft`). Páry Lila + Lavender, Indigo, Forest + Lime, Berry + Rose a Carrot se ve FutureBanker **nepoužívají**: jsou vyhrazené George a oficiální šabloně. Objekty George nesou fialovou a růžovou samy; proto stojí na chladném panelu a nepřidává se k nim další teplá barva.

## Kde ilustrace je a kde ne

- Ano: titul, předěl, úvod modulu, karta tréninkového obsahu, prázdný stav.
- Ne: datové a statusové slidy, vedle KPI, grafu a tabulky. Jedna ilustrace na slide.
- S fotografií: 3D objekt může stát vedle fotky v rámečku (styl „kombinace s fotkou“), nikdy vložený do scény fotografie.
- S prvky rozhraní: objekt + zjednodušená karta nebo ikonové dlaždice je povolený typ („3D object + UI elements“) pro obsah o George.

## Velikost objektu

Objekt se nezvětšuje nad zdroj: třídy L / M / S a tokeny `object-3d-l` (560 px), `object-3d-m` (280 px), `object-3d-s` (120 px); seznam souborů je v `assets/3D-objekty/README.md`.

## Tvary jsou originály z Figmy

Osm tvarů v komponentě Illustration vychází z vektorů v exportu produktových ilustrací (viewBox 180 × 180): pilulka 180 × 88, oblouk 180 × 90, čtvrtkruh, šikmá pilulka a půlkruh jsou převzaté cesty; kruh, dva kruhy a čtverec (roh 12 při straně 156) jsou základní tvary se stejnými rozměry. Ilustrace George z nich skládají i volnější kombinace (půlpilulka nastojato, mrak u jednorázové karty); ty se ve FutureBanker nepoužívají.

## Katalog

Který objekt, doplňky a barevný pár patří ke kterému produktu, je v oddílu **Katalog produktových ilustrací George** (69 ilustrací).
