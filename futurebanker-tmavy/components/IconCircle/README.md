# IconCircle

Ikona ze sady šablony (50 originálů v `assets/Ikony/`, cesty v `ikony.json`) v kruhu 112 px nebo 80 px (`--sm`), nebo samostatně v řádku 48 px (`.fb-icon-inline`).

- Na `ground` je výchozí kruh tónovaný; uvnitř karty má kruh podklad `ground`, jinak v light splyne. Výchozí: `tint-fact` + ikona `blue-tint`. `--teal` změna, `--orange` výhrada, `--solid` plný ocelový (`navy-500`, ikona `icon-on-navy`) pro rozcestník nebo titulní ikonu.
- V jedné sadě (kroky, rozcestník) mají všechny kruhy stejnou barvu; barva se mění jen tam, kde nese význam.
- Ikony v řádku v `accent`. Datové a statusové slidy bez ikon.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-icon-circle`, `.fb-icon-circle--sm`, `.fb-icon-circle--teal`, `.fb-icon-circle--blue`, `.fb-icon-circle--orange`, `.fb-icon-circle--solid`, `.fb-icon`, `.fb-icon-inline`.
