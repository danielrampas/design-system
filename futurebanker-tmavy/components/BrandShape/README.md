# BrandShape

Plochý brandový tvar z geometrie George (kruh, čtvrtkruh, oblouk) jako jediný dekor titulu, předělu, závěru, banneru, thumbnailu a one-pageru. Nahrazuje rozmazané bubliny a horizont.

- **Kruh** `.fb-shape--circle` (`shape-secondary`, 640 px): klidné pozadí za 3D objektem. Nikdy pod textem.
- **Čtvrtkruh** `.fb-shape--quarter` (`shape-primary` = `blue-600`, poloměr 400 px, `shape-quarter`) v pravém dolním rohu; `--quarter-tl` v levém horním. Na čtvrtkruhu smí ležet bílé logo ČS (`.fb-shape__logo`).
- **Oblouk** `.fb-shape--arc` a **linka** `.fb-shape--bar` pro banner a menší formáty.
- Max. dva tvary na formát (kruh + čtvrtkruh) a jeden 3D objekt (`.fb-shape__object`). Na obsahových slidech se tvary nepoužívají.
- Tvar se nepřebarvuje mimo tokeny `shape-primary` a `shape-secondary`, nerozmazává se a nemá stín.
- **Destička loga** `.fb-logo-plate`: nouzové řešení pro bílé logo mimo čtvrtkruh (starší decky).
- **Bubliny** (`.fb-blob*`, originály v `assets/Bubliny/`) zůstávají jen pro režim dark a decky převzaté ze šablony Síť: max. jedna kompozice na titulu nebo předělu, místo tvaru, ne vedle něj. V režimu light se nevykreslí.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-shape`, `.fb-shape__object`, `.fb-shape__logo`, `.fb-blob`, `.fb-blob-img`, `.fb-shape--circle`, `.fb-shape--quarter`, `.fb-shape--quarter-tl`, `.fb-shape--arc`, `.fb-shape--bar`, `.fb-blob--blue`, `.fb-blob--teal`, `.fb-blob--orange`, `.fb-blob--navy`, `.fb-blob--hero`, `.fb-blob--sm`, `.fb-logo-plate`, `.fb-horizon`.
