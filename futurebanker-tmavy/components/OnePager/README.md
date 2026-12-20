# OnePager

One-pager A4 na výšku (794 × 1123 px při 96 dpi): kicker, titulek-závěr, lead, tři čísla, dva sloupce textu, tabulka dalších kroků, akční lišta a patička se zdrojem.

- Typografie ze skupiny Dokument (`doc-*`): titulek 30/700, tělo 13/1,55, nejmenší text 11 px.
- V hlavičce malý modrý čtvrtkruh v pravém horním rohu; žádný další dekor. Logo jen v patičce slovy nebo bílé na čtvrtkruhu.
- Light je výchozí pro tisk a PDF; dark jen pro obrazovku.
- Obsah drží pravidla slidu: titulek je závěr, čísla s n, každý dokument končí rozhodnutím nebo dalším krokem.
- Export do PDF: stránka 210 × 297 mm, okraje jsou součástí komponenty (56 px).
- Pevná výška A4 obsah, který se nevejde, ořízne. Delší text: zkrátit, nebo `.fb-doc--auto` (výška podle obsahu) a rozdělit na dvě strany.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-doc`, `.fb-doc__head`, `.fb-doc__kicker`, `.fb-doc__title`, `.fb-doc__lead`, `.fb-doc__kpis`, `.fb-doc__kpi`, `.fb-doc__kpi-value`, `.fb-doc__kpi--change`, `.fb-doc__kpi--caution`, `.fb-doc__kpi-label`, `.fb-doc__kpi-note`, `.fb-doc__cols`, `.fb-doc__h2`, `.fb-doc__p`, `.fb-doc__list`, `.fb-doc__table`, `.fb-doc__wide`, `.fb-doc__action`, `.fb-doc__foot`, `.fb-doc--auto`.
