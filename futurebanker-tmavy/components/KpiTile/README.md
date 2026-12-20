# KpiTile

Jedna metrika: velké číslo, label a jednořádkový kontext pod linkou `border-strong` v `rule`, přímo na pozadí slidu. 3 v řadě (`.fb-kpi-row`, mezera `space-6`) nebo 2 pod sebou vedle grafu (`.fb-kpi--sm`).

- Číslo `slide-kpi` 96/500 v `blue-tint`, tabulkové číslice; label 36/700; popis 28 `ink-muted`.
- `--change` (číslo `teal-tint`) pro růst a dosažený cíl, max. jedna na řadu. `--caution` (`orange-tint`) jen pro hodnotu s výhradou: nedokončené období, odhad, zpoždění. Nikdy pozitivní výsledek.
- `--card`: číslo na kartě `surface` bez barevného okraje, když metrika potřebuje vlastní plochu (např. vedle tabulky).
- Číslo česky s mezerami: `23 %`, `+16,6 p. b.`, `22,2 mil. Kč`; podíl vždy s n v popisu („141 z 613“). Bez ikony.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-kpi-row`, `.fb-kpi`, `.fb-kpi--card`, `.fb-kpi__value`, `.fb-kpi--sm`, `.fb-kpi--change`, `.fb-kpi--caution`, `.fb-kpi__label`, `.fb-kpi__note`.
