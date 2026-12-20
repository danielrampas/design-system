# ProcessSteps

Řada 4–6 kroků pod modrou linkou (L8): kruh ikony 112 px `navy-500` + číslo 36/700 `blue-tint`, název 36/700, popis 28 `ink-muted`.

- Linka `border-accent` v `blue-400` nad každým krokem, mezera `space-3`. Všechny kroky stejně modré; barevnou posloupnost (oranžová → teal → modrá) používá jen StepCards.
- Ikona z outline sady (users, compass, scale, target, rocket…). Bez ikony (jen číslo) na datových slidech.
- Popis max. 4 slova; detail dávají VariantCards pod řadou. Víc než 6 kroků = rozdělit na fáze.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-steps`, `.fb-step`, `.fb-step__head`, `.fb-step__num`, `.fb-step__title`, `.fb-step__note`.
