# Slidy v Claude Slides

Jak postavit deck FutureBanker ve formátu Claude Slides, aby vyšel napoprvé. Vychází ze zkušebního decku „Rollout nové adaptace“ (listopad 2026). Pravidla sazby jsou v hlavním README v oddílu **Pravidla sazby slidu**; tady je jen to, co je specifické pro Slides.

## Co formát neumí a čím se to nahrazuje

| V bundle.css | Ve Slides | Náhrada |
|---|---|---|
| GlowBlob (`filter: blur` 60–70 px) | rozostření končí na 20 px | originál PNG z `assets/Bubliny/` jako obrázek, vždy první v pořadí |
| Horizont (radiální přechod s rozostřením) | nevykreslí se | `pruh-teal-modra.png` u spodní hrany, šířka 1400 px, na střed |
| Rohy zaoblené jen dole nebo jen vpravo | jeden roh nejde | obal s `border-radius` a `overflow:hidden`, uvnitř 3px pruh nahoře nebo 4px pruh vlevo |
| Šestiúhelník timeline (`clip-path`) | nevykreslí se | `<x-shape kind="diamond">` 36 px v barvě zastávky |
| Posun o procenta (`translate(-50%)`) | zahodí se | zarovnání přes flex, u kruhu ikony záporný horní okraj −56 px |
| `z-index` | zahodí se | pořadí v kódu: podklad první, obsah po něm |
| Ikona s `currentColor` | SVG je obrázek, barvu nedědí | cesty z `ikony.json` s pevnou barvou výplně, `viewBox` shodný s rozměrem |
| `var()` z tokens.css | tokeny se nenačtou samy | všechny použité tokeny deklarovat v `project/deck.css` v `:root` |
| Assety přes `/_blob/<id>` systému | deck má vlastní úložiště | obrázky nahrát do decku; do `project/ds/futurebanker/` se kopíruje jen `tokens.json` |

## Kostra stylů decku

```css
section{background:var(--ground);color:var(--ink);padding:0 96px;display:flex;flex-direction:column}
.fb-topline{position:absolute;left:96px;top:0;width:1728px;height:6px}
.fb-kicker{margin-top:58px;font-size:24px;line-height:30px;font-weight:700;letter-spacing:3.4px}
.fb-title{margin-top:18px;width:1100px;font-size:80px;line-height:1.08;font-weight:800}
.fb-content{margin-top:64px;height:573px;flex:none;display:flex;flex-direction:column}
.fb-action{margin-top:auto}
.fb-source{margin-top:30px;font-size:24px;line-height:1.4}
.fb-footer{margin-top:auto;display:flex;justify-content:space-between;padding:18px 0 40px}
```

Titul, předěl a závěr používají `section` s `justify-content:center` a nemají horní linku ani patičku.

## Postup, který se osvědčil

1. Z podkladů vypsat obsah slidů a zkontrolovat délky proti pravidlům sazby (titulek, názvy kroků, položky seznamu) ještě před psaním HTML.
2. Nahrát do decku jen obrázky, které se použijí, zmenšené na dvojnásobek zobrazené velikosti.
3. Slidy vykreslit, změřit polohy pásem, výšky karet a středy, opravit a teprve potom předat.
4. Chybějící údaj označit `[DOPLNIT]`; návrh autora nesmí vypadat jako údaj z podkladů.

## Co zůstává na oku

Měření nepozná, jestli slide dává smysl publiku: pořadí sdělení, srozumitelnost zkratek, vhodnost 3D objektu k tématu a to, jestli volné místo působí jako záměr. Tohle se kontroluje pohledem na hotové slidy.

## Tokeny Light pro `deck.css`

Slides tokeny nenačte samo, proto se celý blok vloží na začátek `project/deck.css`. Je vygenerovaný z `tokens.json` tohoto systému (FutureBanker Light, verze tokenů 4); po změně tokenů se vygeneruje znovu. Stejný blok s hodnotami tmavého systému přepne deck zpět do tmavého režimu.

```css
:root{
  /* barvy */
  --ground:#ffffff;
  --surface:#e3ebf4;
  --surface-raised:#dbe6f2;
  --surface-callout:#d3e9ed;
  --surface-caution:#fae1d3;
  --surface-header:var(--navy-500);
  --rule:#a9bcce;
  --ink:#0d1b2a;
  --ink-muted:#44576a;
  --ink-faint:#526475;
  --ink-inverse:#ffffff;
  --ink-inverse-muted:#d3dde8;
  --blue-400:#4a8ef0;
  --blue-600:#2870ed;
  --blue-tint:#135ee2;
  --teal-600:#018a8b;
  --teal-500:#02a3a4;
  --teal-tint:#017273;
  --orange-400:#ff8a5c;
  --orange-500:#ff6130;
  --orange-tint:#b14321;
  --navy-500:#245375;
  --navy-600:#1c425c;
  --logo-plate:var(--ink);
  --fill-new:var(--blue-600);
  --icon-on-navy:var(--ink-inverse);
  --hotspot-fill:var(--blue-600);
  --on-hotspot:var(--ink-inverse);
  --horizon-core:rgba(74, 142, 240, 0.6);
  --horizon-mid:rgba(2, 163, 164, 0.3);
  --signal-fact:var(--blue-tint);
  --signal-change:var(--teal-tint);
  --signal-caution:var(--orange-tint);
  --chart-focus:var(--blue-600);
  --chart-muted:#a9b9c9;
  --chart-axis:var(--rule);
  /* glow */
  --glow-glass:0 -10px 28px -10px rgba(74, 142, 240, 0.5), 10px 0 28px -12px rgba(255, 138, 92, 0.5), 0 12px 24px -12px rgba(2, 163, 164, 0.55);
  --glow-teal:0 -6px 24px -4px rgba(2, 163, 164, 0.6);
  --glow-orange:6px 6px 24px -4px rgba(255, 138, 92, 0.6);
  --glow-blue:-8px -8px 28px -4px rgba(74, 142, 240, 0.55);
  --glow-line-blue:0 0 12px 2px rgba(74, 142, 240, 0.75);
  --glow-line-teal:0 0 12px 2px rgba(2, 163, 164, 0.75);
  --glow-line-orange:0 0 12px 2px rgba(255, 138, 92, 0.75);
  --glow-swot-blue:0 10px 18px -12px rgba(74, 142, 240, 0.7);
  --glow-swot-teal:0 10px 18px -12px rgba(2, 163, 164, 0.7);
  --glow-swot-orange:0 10px 18px -12px rgba(255, 138, 92, 0.7);
  /* mezery */
  --space-1:8px;
  --space-2:16px;
  --space-3:24px;
  --space-4:32px;
  --space-6:48px;
  --space-8:64px;
  --space-12:96px;
  /* rádiusy */
  --radius-sm:6px;
  --radius-md:8px;
  --radius-lg:12px;
  --radius-pill:999px;
  --radius-circle:50%;
  /* rozměry */
  --icon-circle:112px;
  --icon-circle-sm:80px;
  --icon-inline:48px;
  --blob-hero:560px;
  --blob-accent:320px;
  --illustration-w:686px;
  --illustration-h:492px;
  --illustration-inner-w:502px;
  --illustration-inner-h:364px;
  --illustration-shape:360px;
  --object-3d-l:560px;
  --object-3d-m:280px;
  --object-3d-s:120px;
  --hotspot:56px;
  --logo-corner:160px;
  /* krytí */
  --opacity-shape-soft:0.5;
  --opacity-blob:0.8;
  /* linky */
  --border-hairline:1px;
  --border-accent:3px;
  --border-action:4px;
  --border-topline:6px;
  --border-swot:4px;
  --border-glow-line:3px;
  --font-sans:Inter, "Segoe UI", Arial, sans-serif;
}
```

V Light navíc platí: bílé logo jen na destičce (`background:var(--logo-plate)`), text na modré, teal a ocelové výplni `var(--ink-inverse)`, na oranžové `var(--ink)`.
