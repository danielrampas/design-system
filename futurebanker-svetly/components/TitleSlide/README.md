# TitleSlide

Titulní slide (L1): kicker `SÍŤ · MĚSÍC ROK`, název na 1–2 řádky, lead o 2–3 řádcích a tříbarevný hero blob vpravo. Bez horní linky, bez patičky.

- Text vlevo od `space-12`, svisle na střed; název `slide-title-cover` 96/800, lead `slide-caption` 26 v `ink-muted`, max. 1000 px.
- Vpravo `GlowBlob` hero (560 px) nebo tři samostatné bloby (oranžová nahoře, modrá vpravo, teal dole) — jediné místo s plnou glow kompozicí.
- Předěl sekce používá SectionDivider; slide „Pomocné slidy“ je TitleSlide s hero blobem a popisem „Komponenty ke kopírování, barvy a návod. Před odesláním smažte.“
- Vpravo nahoře mark síť v teal (`sit-mark-teal.png`). Logo ČESKÁ spořitelna | Future Lab dole vpravo volitelně: je jen bílé, proto leží na destičce `.fb-logo-plate` (`logo-plate`).

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-cover`, `.fb-cover__kicker`, `.fb-cover__title`, `.fb-cover__lead`, `.fb-logo-plate`.
