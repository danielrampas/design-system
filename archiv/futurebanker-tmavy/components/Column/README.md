# Column

Sloupec obsahu pod linkou `border-strong` (L3, L7): barevný nadpis `slide-subhead` 40/700 a pod ním bloky label 36/700 + popis 28 `ink-muted`, nebo NumberedList, nebo Bullets.

- Nadpis v tintě dle významu: **Co jsme zjistili** `blue-tint` (výchozí), **Co ladíme** `.fb-column__head--caution` `orange-tint`, **Co už měníme** `.fb-column__head--change` `teal-tint`.
- Tři sloupce + HighlightCard (3 + 3 + 3 + 3) nebo dva sloupce odrážek (6 + 6, nadpisy modrá a teal).
- Max. 2 bloky label + popis na sloupec, popis max. 3 řádky.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-column`, `.fb-column__head`, `.fb-column__head--change`, `.fb-column__head--caution`, `.fb-column__label`, `.fb-column__desc`.
