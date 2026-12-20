# CompareRows

Srovnání dvou variant (L11): dva panely `surface` s GlowLabel A/B nad nimi, v každém 4 řádky ikona + nadpis + popis oddělené 2px linkami; mezi panely svislá osa `ink-muted` se šipkami.

- Varianta A: levý okraj a linky `orange-400`, ikony a nadpisy `orange-tint`, text vlevo. Varianta B: pravý okraj a linky `blue-400`, ikony a nadpisy `blue-tint`, text vpravo (zrcadlově).
- Nadpis 32/700, popis 28 `ink`, ikona 56 px outline. Max. 4 řádky na panel.
- Jediná komponenta, kde oranžová a modrá stojí proti sobě jako rovnocenné; teal tu není.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-compare`, `.fb-compare__panel`, `.fb-compare__panel--b`, `.fb-compare__row`, `.fb-compare__title`, `.fb-compare__desc`, `.fb-compare__axis`, `.fb-compare--change`.
