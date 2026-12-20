# Funnel

Kolik lidí prošlo kterým krokem: 3–4 pruhy, šířka podle počtu (`--v`), mezi nimi kolik procent pokračuje.

- Pruh `fill-strong` s číslem `ink-inverse` 48/600 (4,5 / 5,1 : 1); cílový krok `--change` (`fill-change`), krok mimo zájem `--muted`.
- Procento pokračování (`.fb-funnel__drop`) se počítá z předchozího kroku a musí sedět s čísly.
- Popisek kroku vpravo, max. 2 řádky.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-funnel`, `.fb-funnel__step`, `.fb-funnel__bar`, `.fb-funnel__step--change`, `.fb-funnel__step--muted`, `.fb-funnel__label`, `.fb-funnel__note`, `.fb-funnel__drop`.
