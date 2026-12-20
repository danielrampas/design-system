# Rozdíly proti tmavému FutureBanker

Přehled pro toho, kdo převádí deck nebo komponentu mezi tmavým FutureBanker 2.4.1 a FutureBanker Light. Tabulky tokenů jsou vygenerované z `tokens.json` obou systémů.

## Co je stejné

Typografie (29 stylů), mezery, rádiusy, rozměry, linky, názvy všech tokenů a tříd `fb-*`, kompozice L1–L21, pravidla sazby a všech 248 assetů. Stejnou hodnotu nebo stejný odkaz mají i tyto barevné tokeny: `surface-header`, `blue-400`, `blue-600`, `teal-600`, `teal-500`, `orange-400`, `orange-500`, `navy-500`, `navy-600`, `signal-fact`, `signal-change`, `signal-caution`, `chart-axis`.

## Barvy, které se liší

| Token | Tmavý 2.4.1 | Light |
|---|---|---|
| `ground` | #0D1B2A | #FFFFFF |
| `surface` | #132B41 | #E3EBF4 |
| `surface-raised` | #16324A | #DBE6F2 |
| `surface-callout` | #1C3A52 | #D3E9ED |
| `surface-caution` | #22303D | #FAE1D3 |
| `rule` | #2B4157 | #A9BCCE |
| `ink` | #F3F6FA | #0D1B2A |
| `ink-muted` | #A9B7C8 | #44576A |
| `ink-faint` | #7A8FA5 | #526475 |
| `blue-tint` | #8DBBF8 | #135EE2 |
| `teal-tint` | #4FD0C9 | #017273 |
| `orange-tint` | #FFAD8A | #B14321 |
| `chart-focus` | `blue-400` | `blue-600` |
| `chart-muted` | `navy-500` | #A9B9C9 |

## Tokeny, které má jen Light

Řídí vše, čím se oba vzhledy liší mimo základní barvy. K čemu který slouží, je v poznámce u tokenu.

| Token | Light | Hodnota pro tmavý vzhled |
|---|---|---|
| `ink-inverse` | #FFFFFF | `ink` |
| `ink-inverse-muted` | #D3DDE8 | `ink-muted` |
| `logo-plate` | `ink` | `ground` |
| `fill-new` | `blue-600` | `blue-400` |
| `icon-on-navy` | `ink-inverse` | `blue-tint` |
| `hotspot-fill` | `blue-600` | `blue-400` |
| `on-hotspot` | `ink-inverse` | `ground` |
| `horizon-core` | RGBA(74, 142, 240, 0.6) | RGBA(74, 142, 240, 0.85) |
| `horizon-mid` | RGBA(2, 163, 164, 0.3) | RGBA(2, 163, 164, 0.35) |
| `glow-line-blue` | 0 0 12px 2px rgba(74, 142, 240, 0.75) | 0 0 12px 2px rgba(74, 142, 240, 0.75) |
| `glow-line-teal` | 0 0 12px 2px rgba(2, 163, 164, 0.75) | 0 0 12px 2px rgba(2, 163, 164, 0.75) |
| `glow-line-orange` | 0 0 12px 2px rgba(255, 138, 92, 0.75) | 0 0 12px 2px rgba(255, 138, 92, 0.75) |
| `glow-swot-blue` | 0 10px 18px -12px rgba(74, 142, 240, 0.7) | 0 10px 18px -12px rgba(74, 142, 240, 0.9) |
| `glow-swot-teal` | 0 10px 18px -12px rgba(2, 163, 164, 0.7) | 0 10px 18px -12px rgba(2, 163, 164, 0.9) |
| `glow-swot-orange` | 0 10px 18px -12px rgba(255, 138, 92, 0.7) | 0 10px 18px -12px rgba(255, 138, 92, 0.9) |
| `opacity-blob` | 0.8 | 0.9 |

## Glow (nejvyšší krytí záře)

| Token | Tmavý 2.4.1 | Light |
|---|---|---|
| `glow-glass` | 70 % | 55 % |
| `glow-teal` | 85 % | 60 % |
| `glow-orange` | 85 % | 60 % |
| `glow-blue` | 80 % | 55 % |

## Jeden `bundle.css` pro oba vzhledy

Od Light 1.5 nejsou v `components/bundle.css` žádné natvrdo psané barvy: každý rozdíl mezi vzhledy je token. Stejný soubor proto vykreslí i tmavý vzhled, když dostane tokeny tmavého FutureBanker a k nim tento doplněk:

```css
:root{
  --ink-inverse:var(--ink);
  --ink-inverse-muted:var(--ink-muted);
  --logo-plate:var(--ground);
  --fill-new:var(--blue-400);
  --icon-on-navy:var(--blue-tint);
  --hotspot-fill:var(--blue-400);
  --on-hotspot:var(--ground);
  --horizon-core:rgba(74, 142, 240, 0.85);
  --horizon-mid:rgba(2, 163, 164, 0.35);
  --glow-line-blue:0 0 12px 2px rgba(74, 142, 240, 0.75);
  --glow-line-teal:0 0 12px 2px rgba(2, 163, 164, 0.75);
  --glow-line-orange:0 0 12px 2px rgba(255, 138, 92, 0.75);
  --glow-swot-blue:0 10px 18px -12px rgba(74, 142, 240, 0.9);
  --glow-swot-teal:0 10px 18px -12px rgba(2, 163, 164, 0.9);
  --glow-swot-orange:0 10px 18px -12px rgba(255, 138, 92, 0.9);
  --opacity-blob:0.9;
}
```

Ověřeno 25. 11. 2026: všech 36 náhledů tmavého FutureBanker 2.4.1, vykreslených tímto `bundle.css` s tmavými tokeny a doplňkem výše, se pixelově shoduje s vykreslením původními tmavými styly (v každém náhledu méně než 0,05 % odlišných pixelů).

Ve značkování se liší jen to, co souvisí s logy a jedním písmenem: v Light je bílé logo v obalu `.fb-logo-plate` a písmeno SWOT na ocelové bublině má třídu `.fb-swot__letter--inverse`. Obojí je v tmavém vzhledu neškodné (destička má barvu pozadí).

## Assety

- Bílá loga (síť bílá, síť s glow, ČESKÁ spořitelna · Future Lab, logo ČS) leží v Light na destičce `logo-plate`; přímo na `ground` jde jen mark síť v teal.
- Tři pózy Česlava na černém pozadí se v Light nepoužívají.
- Bubliny, rámečky, 3D objekty, ikony, mockupy a Bankéř budoucnosti se používají stejně.

## Převod decku z tmavého do Light

1. Vyměnit tokeny: blok `:root` z oddílu Slidy v Claude Slides (nebo `tokens.json` tohoto systému).
2. Použít `components/bundle.css` tohoto systému; třídy se nemění.
3. Projít loga a postavy podle odstavce Assety.
4. Najít barvy psané ručně mimo třídy (inline styly, SVG grafy): text na barevné výplni a čísla v `ink`.
5. Slidy vykreslit a přeměřit podle oddílu Pravidla sazby slidu.
