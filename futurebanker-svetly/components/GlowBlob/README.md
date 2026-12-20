# GlowBlob

Bublina (blob): rozostřený kruh v brandové barvě. Hero (`--hero`, 560 px, teal + modrá + oranžová) na titulu, obsahu, předělu a pomocných slidech; jednobarevný (`--sm`, 320 px) jako podklad písmen SWOT nebo za kartami u grafu.

- Barvy: `--blue`, `--teal`, `--orange`, `--navy`. Rozostření 60–70 px, opacity 0,8.
- Na obsahovém slidu max. 1 blob, vždy za kartou nebo textem vpravo, nikdy za čísly, grafem ani tabulkou. Glow linky a bloby nejsou dekorace prázdného místa.
- Originály ze šablony (hero, kruhy, oblázky, trojúhelníky, ovály, pruhy, klíny, rohy) jsou v `assets/Bubliny/`. Do PowerPointu se vkládají ony. V HTML je nahrazuje tato komponenta; když má slide odpovídat šabloně přesně, vloží se originál jako `<img class="fb-blob-img" src="/_blob/<id>">` s pozicí a šířkou od konzumenta.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-blob`, `.fb-blob--blue`, `.fb-blob--teal`, `.fb-blob--orange`, `.fb-blob--navy`, `.fb-blob--hero`, `.fb-blob--sm`, `.fb-blob-img`.
