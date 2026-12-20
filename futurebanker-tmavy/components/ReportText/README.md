# ReportText

Textový blok v režimu report: 24 px (12 pt) ve dvou sloupcích pro dokumenty, které se čtou bez výkladu.

- `.fb-report` nastaví 24/1,45; `.fb-report--2col` rozdělí bloky do dvou sloupců s mezerou `space-4`.
- Blok `.fb-report__block` = label `.fb-report__label` 24/700 + text `.fb-report__text` v `ink-muted`; blok se mezi sloupci nedělí.
- 150–250 slov na slide, řádek do 75 znaků. Když text přeteče, slide se rozdělí.
- Kostra slidu (kicker, titulek jako závěr, zdroj, patička, akční lišta) zůstává stejná jako v prezentaci.
- Report a prezentace se v jednom decku nemíchají: režim se volí pro celý dokument.
- Konzument dodá: labely a odstavce.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-report`, `.fb-report--2col`, `.fb-report__block`, `.fb-report__label`, `.fb-report__text`.
