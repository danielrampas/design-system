# Swot

SWOT (L12): čtyři karty 2 × 2, v každé písmeno ve čtverci 80 px, nadpis 40/700 a popis 28 `ink-muted`.

- Písmeno leží na čtverci `ground` (tónovaný podklad by v light splynul s kartou). Barva písmene nese význam: **S** `teal-tint`, **W** `ink-muted`, **O** `blue-tint`, **T** `orange-tint`.
- Max. 3 body na kvadrant; delší obsah patří do odrážek pod nadpis.
- Starší značkování s bublinami a písmeny (`.fb-swot__letter`) dál funguje, ale nové decky ho nepoužívají.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-swot`, `.fb-swot__cell`, `.fb-swot__badge`, `.fb-swot__cell--s`, `.fb-swot__cell--w`, `.fb-swot__cell--o`, `.fb-swot__cell--t`, `.fb-swot__title`, `.fb-swot__desc`, `.fb-swot__letter`, `.fb-swot__letter--inverse`.
