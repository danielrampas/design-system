# Illustration

Sestavená ilustrace podle pravidel George (3D objekt + vektorový tvar + doplňky) v barvách FutureBanker: panel 686 × 492 px, uvnitř bezpečná zóna 502 × 364 px, tvar max. 360 px.

- Skladba: `.fb-illu` (panel) → `.fb-illu__inner` (bezpečná zóna) → `.fb-illu__shape` (inline SVG, `viewBox="0 0 180 180"`) → `.fb-illu__object` (`<img>` z `assets/3D-objekty/`) → 2, výjimečně 3× `.fb-illu__accent` (mince, hvězdička `--spark`).
- Barevné páry (panel + tvar), vždy analogické: výchozí `navy-500` + `teal-600` (oficiální pár Stone + Teal), `--navy` `navy-600` + `blue-600`, `--blue` `blue-600` + `blue-400`. `--bare` je bez panelu přímo na `ground`. `.fb-illu__shape--soft` dá tvaru 50 % krytí.
- Zarovnání: na střed zóny jde buď tvar, nebo celý objem (tvar + objekt). Objekt tvar překrývá a může ho citlivě přesahovat; tvar nesmí vypadat jako stín objektu.
- Doplňky mají různé velikosti v poměru zhruba 1 : 1,6 a leží na opačné straně než těžiště objektu.
- Konzument dodá: jeden 3D objekt, jeden z osmi tvarů (originální cesty z Figmy jsou v náhledu), pozice `left`/`top` v procentech zóny. Objekt k produktu najde v oddílu Katalog produktových ilustrací George.
- Kde: titul, předěl, karta tréninkového obsahu, úvod modulu. Jedna ilustrace na slide, nikdy vedle čísel ani grafu.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-illu`, `.fb-illu--navy`, `.fb-illu--blue`, `.fb-illu--bare`, `.fb-illu__inner`, `.fb-illu__shape`, `.fb-illu__shape--soft`, `.fb-illu__object`, `.fb-illu__accent`, `.fb-illu__accent--spark`, `.fb-shape-swatch`.
