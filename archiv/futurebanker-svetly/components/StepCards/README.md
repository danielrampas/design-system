# StepCards

Proces s kartami ve schodech (L9): pět karet `surface` s horní linkou a kruhem ikony na ní, název 36/700, popis 28 `ink-muted` na 2–3 řádky a velké číslo kroku 72/700 dole.

- Barevná posloupnost: krok 01 `orange-400` (`.fb-stepcard--orange`), 02–03 `teal-500` (`--teal`), 04–05 `blue-400` (výchozí). Kruh ikony ve stejné barvě (`IconCircle --orange / --teal / --blue`), číslo v tintě.
- `.fb-stepcards--stagger` posouvá karty 2–4 dolů (schody k prostřední), mezi kartami čárkované šipky `ink-muted` (dodá se v SVG).
- Text v kartě na střed — výjimka z levého zarovnání. Bez akční lišty; závěr nese titulek.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-stepcards`, `.fb-stepcard`, `.fb-stepcard--orange`, `.fb-stepcard--teal`, `.fb-stepcard__icon`, `.fb-stepcard__title`, `.fb-stepcard__note`, `.fb-stepcard__num`, `.fb-stepcards--stagger`, `.fb-stepcards--even`.
