# RuleList

Pravidla k výuce (L18): skupiny pravidel pod nadpisem s linkou `rule`; pravidlo = karta `surface` s číslem v kruhu `ground` a textem.

- Barva skupiny nese význam: `--orange` obsah s výhradou, `--teal` změna, výchozí modrá. Max. 3 skupiny.
- `.fb-rule--linked`: číslo v plném kruhu `hotspot-fill`, když pravidlo odkazuje na bod v AnnotatedScreen.
- `--grid`: dvě kolony s nadpisem přes obě (desatero).

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-rules`, `.fb-rules__head`, `.fb-rules--orange`, `.fb-rules--teal`, `.fb-rule`, `.fb-rule__num`, `.fb-rule--linked`, `.fb-rule__text`, `.fb-rule__title`, `.fb-rule__desc`, `.fb-rules--grid`.
