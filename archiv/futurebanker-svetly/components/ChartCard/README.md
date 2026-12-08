# ChartCard

Graf s kartami (L5): sloupcový graf na 7 sloupcích gridu vlevo, dvě KpiTile sm vpravo (fakt modrá, výhrada oranžová). Titulek slidu je závěr, který graf dokládá.

- Řady: aktuální období `chart-focus` (`blue-600`), srovnávací `chart-muted` (světlá ocelová), osa `chart-axis`. Přímé popisky hodnot 26 px nad sloupci, legenda 26 `ink-muted` jen u dvou období, bez mřížky.
- Pod grafem poznámka `slide-source`: „Zdroj: …“ (šablona: „Ukázková data – nahraďte vlastními.“).
- Jen sloupec nebo čára; max. 2 řady, max. 6 kategorií. Koláče a 3D grafy se nepoužívají. Za kartami může být jeden blob (`blob-accent`), nikdy za grafem.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-chart`, `.fb-chart__legend`, `.fb-chart__note`, `.fb-chart__cards`.
