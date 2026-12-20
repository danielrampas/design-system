# BarList

Pořadí v horizontálních pruzích: popisek, pruh, hodnota. Rychlejší na čtení než sloupcový graf, když jde o pořadí a ne o vývoj v čase.

- Šířku pruhu určuje vlastnost `--v` v procentech od největší hodnoty (`style="--v:84%"`).
- `--focus` zvýrazní jednu položku (`chart-focus`, tučný popisek), ostatní jsou `chart-muted`. `--caution` pro položku s výhradou.
- Max. 7 řádků, seřazeno od největší hodnoty. Hodnota vždy vpravo, tabulkové číslice.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-bars`, `.fb-bars__row`, `.fb-bars__label`, `.fb-bars__track`, `.fb-bars__fill`, `.fb-bars__value`, `.fb-bars__row--focus`, `.fb-bars__row--caution`.
