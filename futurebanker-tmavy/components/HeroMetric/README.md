# HeroMetric

Jedno velké číslo přes třetinu slidu (L16): hodnota 200/500 s jednotkou, vedle ní co číslo znamená, z čeho je spočítané a s čím ho srovnat.

- Barva podle významu: výchozí fakt `blue-tint`, `--change` růst nebo splněný cíl, `--caution` hodnota s výhradou.
- Srovnání (`.fb-hero__compare`) se štítkem Chip: rozdíl proti minulému období nebo cíli. Bez srovnání číslo nic neříká.
- `--stack`: číslo nad popisem, do užšího sloupce vedle grafu nebo funnelu.
- Jedno hero číslo na slide. Podíl vždy s absolutním n v poznámce.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-hero`, `.fb-hero__value`, `.fb-hero__unit`, `.fb-hero--change`, `.fb-hero--caution`, `.fb-hero__label`, `.fb-hero__note`, `.fb-hero__compare`, `.fb-hero--stack`.
