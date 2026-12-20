# ActionBar

Spodní lišta, kterou končí obsahový slide: label a jedna věta, co z obsahu plyne.

- Celá tónovaná plocha `surface-callout`, `radius-md`; label 32/700 `teal-tint` oddělený od věty svislou linkou `rule`; věta 32/400 `ink`. Bez barevného okraje.
- `.fb-action--caution` (`surface-caution`, label `orange-tint`) jen pro interpretační výhradu k datům.
- Slovník labelů: **Rozhodnutí**, **Další krok** (kdo, co, do kdy), **Pro G11 / Pro regiony**, **Cíl diskuze**, **Role TL**, **Jak výsledek čteme** (výhrada).
- Jedna lišta na slide, ukotvená nad zdrojem (y 823–916). Věta max. ~15 slov, jeden řádek.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-action`, `.fb-action__label`, `.fb-action__text`, `.fb-action--caution`.
