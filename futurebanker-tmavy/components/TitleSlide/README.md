# TitleSlide

Titulní slide (L1): kicker `SÍŤ · MĚSÍC ROK`, název na 1–2 řádky, lead o 2–3 řádcích a vpravo brandový tvar s jedním 3D objektem. Bez horní linky a patičky.

- Vpravo BrandShape: kruh `shape-secondary` (640 px) se středem na ose x 1425 a 3D objekt třídy L vycentrovaný na kruh; v pravém dolním rohu čtvrtkruh `shape-primary` s bílým logem ČS (`.fb-shape__logo`, výška 88 px).
- Mark síť v teal vpravo nahoře (200 px) jen u materiálů síť / Future Lab.
- Funguje v obou režimech beze změny značkování. Bubliny (`fb-blob`) jsou povolené jen v režimu dark jako alternativa tvaru; v light se nevykreslí.
- Předěl sekce používá SectionDivider; slide „Pomocné slidy“ je TitleSlide s popisem „Komponenty ke kopírování, barvy a návod. Před odesláním smažte.“

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-cover`, `.fb-cover__kicker`, `.fb-cover__title`, `.fb-cover__lead`.
