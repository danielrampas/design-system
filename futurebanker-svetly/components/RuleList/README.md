# RuleList

Číslovaná pravidla ve skupinách s barevnou hlavičkou – vzor z CookBooku 3.0 (Obsah · Vzhled a zobrazení · Textace) převedený do tokenů FutureBanker.

- Skupina `.fb-rules`: hlavička `.fb-rules__head` 36/700 v tintě nad linkou 3 px, pod ní řádky `.fb-rule` na `surface` (číslo + text 28 px).
- Barvy skupin v pořadí sad: první `--orange`, druhá `--teal`, třetí výchozí modrá. Na slidu max. tři skupiny a jedna oranžová.
- Číslování běží přes všechny skupiny průběžně (1–12), aby se na pravidlo dalo odkázat jedním číslem.
- `.fb-rule--linked` dá číslu modrý kruh `blue-600` s číslem `ink-inverse`: pravidlo má stejně očíslovaný bod na obrazovce (AnnotatedScreen). Pravidlo bez bodu má číslo bez podkladu.
- Varianta s nadpisem: `.fb-rule__title` 32/700 + `.fb-rule__desc` 26 `ink-muted`; `.fb-rules--grid` ji rozloží do dvou sloupců (desatero 5 + 5).
- Jedno pravidlo = jedna věta, max. 3 řádky. Max. 5 pravidel ve sloupci, jinak slide rozdělit.
- Konzument dodá: název skupiny, text pravidel a která pravidla mají bod na obrazovce.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-rules`, `.fb-rules__head`, `.fb-rules--orange`, `.fb-rules--teal`, `.fb-rule`, `.fb-rule__num`, `.fb-rule--linked`, `.fb-rule__text`, `.fb-rule__title`, `.fb-rule__desc`, `.fb-rules--grid`.
