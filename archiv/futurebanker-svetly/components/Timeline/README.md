# Timeline

Osa se čtyřmi zastávkami (L13, slide „Od zadání k rozhodnutí“): tečkovaná linka `orange-400` 6 px přes celou šířku, hexagonové značky, karty s názvem střídavě nad a pod osou, popis na druhé straně.

- Převod ze šablony: světlé karty → `surface` s názvem 36/700 v `blue-tint` (poslední zastávka `teal-tint`), písmo Inter místo Verdany. Hexagon 36 px `blue-600`, u mezikroků `navy-500`, poslední `teal-600`.
- Kruh ikony 112 px (`IconCircle`) sedí na horní hraně karty (teal pro start, modrá dál). Popis 28 `ink-muted`, max. 2 řádky, 360 px.
- Titulek a podnadpis na střed (jediný strukturní slide se středovým zarovnáním), bez horní linky; horizont dole volitelně.
- 3–5 zastávek. Víc = StepCards.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-timeline`, `.fb-timeline__axis`, `.fb-timeline__stops`, `.fb-timeline__stop`, `.fb-timeline__marker`, `.fb-timeline__stop--muted`, `.fb-timeline__stop--teal`, `.fb-timeline__card`, `.fb-timeline__text`, `.fb-timeline__up`, `.fb-timeline__down`.
