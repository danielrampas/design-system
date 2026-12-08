# StatusBoard

Stav programů pro vedení: tabulka proud · vlastník · stav · plnění · další krok.

- Stav je Chip: Podle plánu (`--solution`), Riziko (`--risk`), Hotovo (`--done`). Význam nese i slovo.
- Plnění mini pruhem (`.fb-board__meter`, `--v`). Další krok vždy s termínem.
- Max. 6 řádků; na slide s akční lištou „Pro G11“, když něco čeká na rozhodnutí.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-board`, `.fb-board__name`, `.fb-board__owner`, `.fb-board__next`, `.fb-board__meter`.
