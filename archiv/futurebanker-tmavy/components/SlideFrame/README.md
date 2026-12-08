# SlideFrame

Kostra každého obsahového slidu 1920 × 1080: krátká linka akcentu, kicker, titulek, volitelný status tag, obsahová zóna, akční lišta, zdroj a patička.

## Struktura (shora dolů)

| Prvek | Třída | Pravidlo |
|---|---|---|
| Linka akcentu | `.fb-topline` | 120 × 6 px v `accent` nad kickerem (y 40); není na titulu, předělu, citátu a závěru |
| Kicker | `.fb-kicker` | `KATEGORIE / TÉMA`, verzálky, `blue-tint`; slide bez kickeru použije `.fb-title--plain` |
| Titulek | `.fb-title` | `slide-title` 80/700, celá věta **bez tečky**, max. 2 řádky, max. 1100 px |
| Status tag | `.fb-status`, `.fb-status--agreed` | jen když slide čeká na rozhodnutí nebo nese dohodu |
| Obsah | `.fb-content` | 3–5 jednotek, začíná `space-8` pod titulkem |
| Akční lišta | ActionBar | poslední prvek uvnitř `.fb-content`, ukotvená u spodní hrany pásma obsahu (y 823–916) |
| Zdroj | `.fb-source` | „Zdroje: systém, období, n“, `slide-source` |
| Patička | `.fb-footer` | název projektu vlevo, číslo slidu vpravo, `ink-faint` |

Náhled používá `.fb-slide--zoned`: titulek y 106–279, obsah y 343–916, lišta y 823–916, zdroj y 946, patička y 1006 (změřeno ve vykresleném náhledu). Okraje `space-12` (96 px), 12 sloupců s gutterem `space-4`. Logo jen na titulu a BRAND slidu, na obsahových slidech není.

## Kompozice obsahové zóny

Viz tabulka Kompozice slidů v README (L2–L13, L16). Odrážkové, SWOT, timeline a procesní slidy s kartami mohou být bez lišty.

## Nedělat

Titulek jako téma („Česlav – statistiky“) nebo s tečkou, lišta plovoucí uprostřed, víc než 90 slov, karty s barevným okrajem, stín nebo záře, dekor za čísly.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-slide`, `.fb-topline`, `.fb-kicker`, `.fb-title`, `.fb-title--plain`, `.fb-status`, `.fb-status--agreed`, `.fb-content`, `.fb-source`, `.fb-footer`, `.fb-component-label`, `.fb-slide--zoned`, `.fb-content--center`.
