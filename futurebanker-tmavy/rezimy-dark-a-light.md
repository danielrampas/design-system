# Režimy dark a light

FutureBanker má od verze 3.0 dva režimy ve stejném systému. Od verze 3.1 je výchozí **light**; dark je volba. Názvy tokenů, třídy `fb-*`, komponenty, kompozice a pravidla jsou stejné; liší se jen hodnoty barevných tokenů.

## Kdy který

| Výstup | Režim | Proč |
|---|---|---|
| Prezentace, sdílená obrazovka v Teams | light (výchozí) | čistší dojem, čitelné na projektoru i v PDF |
| Plátno v tmavém sále, BRAND slidy síť | dark | menší oslnění, vazba na šablonu Síť |
| One-pager, PDF, tisk | light | tisk, čtení na papíře a v telefonu |
| Confluence, e-mail, intranet | light | okolní rozhraní je světlé |
| Thumbnail videa a kurzu | dark nebo light, v jedné sérii stejně | rozlišení v přehledu obsahu |
| Materiál pro vedení a širší publikum | light | čistší dojem, snadný tisk |

Jeden materiál = jeden režim. Míchat režimy v jednom decku nebo dokumentu se nesmí.

## Jak přepnout

- **HTML a náhledy systému:** atribut `data-theme="light"` nebo `data-theme="dark"` na kořenovém prvku; bez atributu platí light. `tokens.css` má blok pro každý režim, `bundle.css` je jeden.
- **Claude Slides:** do `project/deck.css` vložit společný blok a blok jednoho režimu z oddílu Slidy v Claude Slides.
- **Deck ze starší verze (2.x nebo Light 1.x):** vyměnit tokeny a `bundle.css`, značkování nechat. Staré třídy (`fb-glow-label`, `fb-glow-line`, `fb-blob`, `fb-stepcards--stagger`) se vykreslí v novém stylu. Zkontrolovat ručně psané barvy v inline stylech a SVG grafech a slidy vykreslit.

## Co se liší

| Token | Light (výchozí) | Dark |
|---|---|---|
| `ground` | #FFFFFF | #0D1B2A |
| `surface` | #E3EBF4 | #132B41 |
| `surface-raised` | #DBE6F2 | #16324A |
| `surface-callout` | #D3E9ED | #1C3A52 |
| `surface-caution` | #FAE1D3 | #22303D |
| `rule` | #A9BCCE | #2B4157 |
| `ink` | #0D1B2A | #F3F6FA |
| `ink-muted` | #44576A | #A9B7C8 |
| `ink-faint` | #526475 | #8799AD |
| `ink-inverse` | #FFFFFF | = `ink` |
| `ink-inverse-muted` | #D3DDE8 | #C3CEDB |
| `fill-strong` | = `blue-600` | #2263D6 |
| `fill-change` | #017273 | #017273 |
| `blue-tint` | #135EE2 | #8DBBF8 |
| `teal-tint` | #017273 | #4FD0C9 |
| `orange-tint` | #B14321 | #FFAD8A |
| `accent` | = `blue-600` | = `blue-400` |
| `tint-fact` | #E3ECFD | #17355A |
| `tint-change` | #D9EFEE | #0D3A40 |
| `tint-caution` | #FBE4D8 | #3B2A24 |
| `shape-secondary` | #E3EBF4 | = `navy-600` |
| `chart-focus` | = `blue-600` | = `blue-400` |
| `chart-muted` | #A9B9C9 | = `navy-500` |

Brandové plochy (`blue-400`, `blue-600`, `teal-500`, `teal-600`, `orange-400`, `orange-500`, `navy-500`, `navy-600`) a `shape-primary` (= `blue-600`) jsou v obou režimech stejné. `ink-faint` v dark je od 3.0 o stupeň světlejší (#8799AD místo #7A8FA5), aby měl na kartě 5,0 : 1.

## Kontrast (změřeno 28. 11. 2026 z tokenů)

| Dvojice | Light | Dark |
|---|---|---|
| `ink` na `ground` | 17,4 : 1 | 16,1 : 1 |
| `ink-muted` na `surface` | 6,2 : 1 | 7,1 : 1 |
| `ink-faint` na `surface` | 5,1 : 1 | 5,0 : 1 |
| `blue-tint` na `ground` | 5,6 : 1 | 8,8 : 1 |
| `teal-tint` na `surface-callout` (label lišty) | 4,6 : 1 | 6,3 : 1 |
| `orange-tint` na `surface-caution` | 4,5 : 1 | 7,4 : 1 |
| text štítku na `tint-*` | 4,7–4,8 : 1 | 6,3–7,5 : 1 |
| `accent` na `ground` | 4,5 : 1 | 5,3 : 1 |
| text na `fill-strong` | 4,5 : 1 | 5,1 : 1 |
| text na `fill-change` | 5,7 : 1 | 5,3 : 1 |
| bílé logo na `shape-primary` | 4,5 : 1 | 4,2 : 1 |

Logo a ikony jsou grafika (limit 3 : 1). Od verze 3.2 má každý text ve všech náhledech aspoň 4,5 : 1 v obou režimech, i velký (změřeno ve vykreslených náhledech, oddíl Kontrola kvality).

## Assety podle režimu

- Bílé logo ČS: v obou režimech na modrém čtvrtkruhu nebo na `navy-600`.
- Mark síť v teal: v obou režimech přímo na `ground`.
- Bubliny a glow linky ze šablony Síť: jen dark.
- Česlav, tři pózy na černém pozadí: jen dark. Bankéř budoucnosti v light nestojí volně na bílé.
