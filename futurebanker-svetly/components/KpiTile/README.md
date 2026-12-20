# KpiTile

Dlaždice s jednou metrikou: velké číslo, bold label a jednořádkový kontext; 3–4 v řadě (`.fb-kpi-row`) nebo 2 pod sebou vedle grafu (`.fb-kpi--sm`).

- Podklad `surface`, horní linka `border-accent` v `blue-400`; číslo `slide-kpi` 96/500 v `blue-tint`; label 36/700; popis 28 `ink-muted`.
- `.fb-kpi--change` (linka `teal-500`, číslo `teal-tint`) pro růst, návratnost, dosažený cíl. Max. jedna na řadu.
- `.fb-kpi--caution` (linka `orange-400`, číslo `orange-tint`) jen pro hodnotu s výhradou: nedokončené období („Q4“), odhad, zpoždění. Nikdy pozitivní výsledek.
- `.fb-kpi--sm`: číslo 80 px, karta vedle grafu (L5), typicky fakt + výhrada.
- Číslo česky s mezerami: `23 %`, `+16,6 p. b.`, `22,2 mil. Kč`. Jednotka hned za číslem. Podíl vždy s n v popisu („141 z 613“).
- Dlaždice nemá ikonu.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-kpi-row`, `.fb-kpi`, `.fb-kpi--change`, `.fb-kpi--caution`, `.fb-kpi__value`, `.fb-kpi--sm`, `.fb-kpi__label`, `.fb-kpi__note`.
