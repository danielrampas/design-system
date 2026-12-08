# StepCards

Proces v kartách (L9): 3–5 karet stejné výšky, nahoře velké číslo kroku, pod ním název a popis. Ikona jen volitelně (`.fb-stepcard__icon`): číslo už krok označuje.

- Číslo `slide-step-num` 72/700: hotové kroky `--teal`, ostatní `blue-tint`. Aktuální krok `--current` (podklad `ground`, rámeček 3 px `accent`, stejně jako doporučená varianta v DecisionOptions), max. jeden.
- Název na jeden řádek (v pěti sloupcích do 12 znaků), popis max. 3 řádky.
- `--even` drží výšku 408 px. Schodové řazení (`--stagger`) je jen v oddílu zpětné kompatibility.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-stepcards`, `.fb-stepcard`, `.fb-stepcard__num`, `.fb-stepcard__icon`, `.fb-stepcard__title`, `.fb-stepcard__note`, `.fb-stepcard--teal`, `.fb-stepcard--orange`, `.fb-stepcard--current`, `.fb-stepcards--even`, `.fb-stepcards--stagger`.
