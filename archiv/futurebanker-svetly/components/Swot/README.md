# Swot

SWOT (L12): čtyři kvadranty vlevo (6 sloupců) — nadpis 40/700, popis 28 `ink-muted`, spodní linka 4 px se září — a vpravo čtyři bubliny s písmeny S / W / O / T.

- Barvy linek i bublin: **S** Silné stránky `orange-400`, **W** Slabé stránky `blue-400`, **O** Příležitosti `teal-500`, **T** Hrozby `blue-400` (světlejší blob). Písmeno 72/800 `ink` na středu bubliny; na ocelové bublině `ink-inverse` (`.fb-swot__letter--inverse`).
- Písmeno musí sedět k popisku — nejčastější chyba v šabloně. Pořadí kvadrantů: S vlevo nahoře, W vpravo nahoře, O vlevo dole, T vpravo dole.
- Popis každé položky na jeden až dva řádky; detail patří na další slide.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-swot`, `.fb-swot__cell`, `.fb-swot__cell--s`, `.fb-swot__cell--o`, `.fb-swot__title`, `.fb-swot__desc`, `.fb-swot__letter`, `.fb-swot__letter--inverse`.
