# CompareRows

Srovnání dvou variant (L11): dva panely `surface` vedle sebe, nad každým Label, v panelu 2–4 řádky ikona + nadpis + popis oddělené linkou `rule`.

- Výchozí: Varianta A modrá (`Label`, ikony `blue-tint`), Varianta B teal (`Label --b`, ikony `teal-tint`).
- „Dnes vs. nově“: `.fb-compare--change` — dnešní stav oranžově (ikony `orange-tint`, Label `--caution`), nový stav teal.
- Řádky si mezi panely odpovídají (stejný počet, stejné pořadí). Bez svislé osy mezi panely.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-compare`, `.fb-compare__head`, `.fb-compare__panel`, `.fb-compare__row`, `.fb-compare__panel--b`, `.fb-compare__title`, `.fb-compare__desc`, `.fb-compare--change`, `.fb-compare__axis`.
