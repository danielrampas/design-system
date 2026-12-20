# Frame

Rámeček: zaoblená plocha s přechodem jako podklad pro obrázek, screenshot, graf nebo 3D objekt. Tři styly podle originálů ze šablony Síť.

- `.fb-frame` modrý (vodorovně `blue-400` → `blue-600`): hlavní obsah, jeden na slide.
- `.fb-frame--steel` ocelový (vodorovně `navy-500` → `navy-600`) a `.fb-frame--dark` tmavý (svisle `navy-500` → `navy-600`): neutrální podklad pro screenshoty a fotky.
- Sedm formátů: 1 : 1, 4 : 3, 16 : 9, 2 : 1, 3 : 1, 4 : 1, 6 : 1. Velikost určuje konzument (`aspect-ratio` nebo šířka a výška); roh vždy `radius-sm`.
- Obsah uvnitř má okraj aspoň `space-2`. Prázdný rámeček nese placeholder `[Místo pro tématický obrázek]`.
- Do PowerPointu se vkládají originály PNG z `assets/Ramecky/`; tmavý styl má v originále čtyři barevné zastávky, CSS je jeho nejbližší podoba z tokenů.
- Text přímo v rámečku je `ink-inverse`, druhá úroveň v ocelovém a tmavém rámečku `ink-inverse-muted`.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-frame`, `.fb-frame--steel`, `.fb-frame--dark`.
