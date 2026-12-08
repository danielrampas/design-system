# ActionBar

Spodní lišta, kterou končí obsahový slide: label a jedna věta, co z obsahu plyne.

- Podklad `surface-callout`, levý okraj `border-action` v `teal-500`, label 32/700 `teal-tint`, věta 32/400 `ink` (šablona: callout lišta).
- Varianta `.fb-action--caution` (`surface-caution`, okraj `orange-400`, label `orange-tint`) jen pro interpretační výhradu k datům.
- Slovník labelů: **Rozhodnutí** (co bylo / má být rozhodnuto), **Další krok** (kdo, co, do kdy) — ze šablony; **Pro G11 / Pro regiony** (ask na publikum), **Cíl diskuze**, **Role TL**, **Jak výsledek čteme** (výhrada) — ze status update.
- Jedna lišta na slide, ukotvená nad zdrojem (y 824–916). Věta max. ~15 slov, jeden řádek.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-action`, `.fb-action__label`, `.fb-action__text`, `.fb-action--caution`.
