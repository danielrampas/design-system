# Roadmap

Plán v čase: sloupce období (kvartály, měsíce), řádky pracovních proudů, pruhy přes období.

- Počet období `--cols`; pruh se umisťuje `grid-column` (první období = sloupec 2) a `grid-row`.
- Stav pruhu: hotovo `--done` (teal), běží `--active` (`fill-strong`), riziko `--risk`, plán výchozí (`surface`). Aktuální období `--now` v `accent`.
- Max. 5 proudů a 6 období; popisek pruhu do 30 znaků.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-roadmap`, `.fb-roadmap__period`, `.fb-roadmap__period--now`, `.fb-roadmap__lane`, `.fb-roadmap__bar`, `.fb-roadmap__bar--done`, `.fb-roadmap__bar--active`, `.fb-roadmap__bar--risk`.
