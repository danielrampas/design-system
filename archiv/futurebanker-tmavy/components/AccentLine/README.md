# AccentLine

Plná linka 3 px (`border-accent-line`) v barvě akcentu nebo významu. Nahrazuje svítící GlowLine.

- `--short` (120 px): otevírá Statement, citát a one-pager; stejná linka jako `.fb-topline` obsahového slidu.
- Plná šířka jen jako oddělovač bloků v reportu nebo banneru, max. 1 na slide.
- `--teal`, `--orange`, `--blue` jen když linka nese význam; jinak `accent`.
- Originály glow linek pro PowerPoint (`assets/Bubliny/glow-linka-*.png`) patří jen do decků převzatých ze šablony Síť v režimu dark.
- Starší třídy `.fb-glow-line*` vykreslí plnou linku bez záře.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-accent-line`, `.fb-accent-line--teal`, `.fb-accent-line--orange`, `.fb-accent-line--blue`, `.fb-accent-line--short`, `.fb-glow-line`, `.fb-glow-line--teal`, `.fb-glow-line--orange`, `.fb-glow-line--blue`.
