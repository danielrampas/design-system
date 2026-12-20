# Slidy v Claude Slides

Jak postavit deck FutureBanker ve formátu Claude Slides, aby vyšel napoprvé. Vychází ze zkušebního decku „Rollout nové adaptace“ (listopad 2026). Pravidla sazby jsou v hlavním README v oddílu **Pravidla sazby slidu**; tady je jen to, co je specifické pro Slides.

## Co formát neumí a čím se to nahrazuje

Od verze 3.0 systém nepoužívá rozostření, záři ani zaoblení jednoho rohu na kartách, takže většina dřívějších náhrad odpadla.

| V bundle.css | Ve Slides | Náhrada |
|---|---|---|
| Čtvrtkruh (`border-top-left-radius:100%`) | jeden roh nejde | kruh dvojnásobného poloměru posunutý za hranu slidu (`overflow:hidden` na `section`) |
| Posun o procenta (`translate(-50%)`) | zahodí se | zarovnání přes flex nebo absolutní souřadnice v px |
| `z-index` | zahodí se | pořadí v kódu: tvar první, objekt druhý, text poslední |
| Ikona s `currentColor` | SVG je obrázek, barvu nedědí | cesty z `ikony.json` s pevnou barvou výplně, `viewBox` shodný s rozměrem |
| `var()` z tokens.css | tokeny se nenačtou samy | blok režimu níže vložit do `project/deck.css` |
| Assety přes `/_blob/<id>` systému | deck má vlastní úložiště | obrázky nahrát do decku; do `project/ds/futurebanker/` se kopíruje jen `tokens.json` |
| Bubliny ze šablony Síť | — | jen v režimu dark: originál PNG z `assets/Bubliny/` jako obrázek, první v pořadí |

## Kostra stylů decku

```css
section{background:var(--ground);color:var(--ink);padding:0 96px;display:flex;flex-direction:column}
.fb-topline{position:absolute;left:96px;top:40px;width:120px;height:6px;background:var(--accent)}
.fb-kicker{margin-top:58px;font-size:24px;line-height:30px;font-weight:700;letter-spacing:2.4px}
.fb-title{margin-top:18px;width:1100px;font-size:80px;line-height:1.08;font-weight:700;letter-spacing:-1.6px}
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

## Tokeny pro `deck.css`

Slides tokeny nenačte samo. Na začátek `project/deck.css` patří společný blok a pod něj blok **jednoho** režimu, ve kterém deck je (výchozí light). Vygenerováno z `tokens.json` (FutureBanker 3.2, verze tokenů 7); po změně tokenů se bloky vygenerují znovu.

### Společné (rozměry, mezery, písmo)

```css
:root{
  --space-1:8px;
  --space-2:16px;
  --space-3:24px;
  --space-4:32px;
  --space-6:48px;
  --space-8:64px;
  --space-12:96px;
  --radius-sm:6px;
  --radius-md:8px;
  --radius-lg:12px;
  --radius-pill:999px;
  --radius-circle:50%;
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
  --logo-corner:200px;
  --onepager-w:794px;
  --onepager-h:1123px;
  --banner-w:1600px;
  --banner-h:400px;
  --thumb-w:1280px;
  --thumb-h:720px;
  --shape-quarter:400px;
  --shape-circle:640px;
  --opacity-shape-soft:0.5;
  --opacity-blob:0.9;
  --border-hairline:1px;
  --border-topline:6px;
  --border-strong:2px;
  --border-accent-line:3px;
  --font-sans:Inter, "Segoe UI", Arial, sans-serif;
}
```

### Režim light (výchozí)

```css
:root{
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
  --accent:var(--blue-600);
  --tint-fact:#e3ecfd;
  --tint-change:#d9efee;
  --tint-caution:#fbe4d8;
  --shape-primary:var(--blue-600);
  --shape-secondary:#e3ebf4;
  --fill-strong:var(--blue-600);
  --fill-change:#017273;
  --logo-plate:var(--ink);
  --icon-on-navy:var(--ink-inverse);
  --hotspot-fill:var(--blue-600);
  --on-hotspot:var(--ink-inverse);
  --signal-fact:var(--blue-tint);
  --signal-change:var(--teal-tint);
  --signal-caution:var(--orange-tint);
  --chart-focus:var(--blue-600);
  --chart-muted:#a9b9c9;
  --chart-axis:var(--rule);
}
```

### Režim dark

```css
:root{
  --ground:#0d1b2a;
  --surface:#132b41;
  --surface-raised:#16324a;
  --surface-callout:#1c3a52;
  --surface-caution:#22303d;
  --surface-header:var(--navy-500);
  --rule:#2b4157;
  --ink:#f3f6fa;
  --ink-muted:#a9b7c8;
  --ink-faint:#8799ad;
  --ink-inverse:var(--ink);
  --ink-inverse-muted:#c3cedb;
  --blue-400:#4a8ef0;
  --blue-600:#2870ed;
  --blue-tint:#8dbbf8;
  --teal-600:#018a8b;
  --teal-500:#02a3a4;
  --teal-tint:#4fd0c9;
  --orange-400:#ff8a5c;
  --orange-500:#ff6130;
  --orange-tint:#ffad8a;
  --navy-500:#245375;
  --navy-600:#1c425c;
  --accent:var(--blue-400);
  --tint-fact:#17355a;
  --tint-change:#0d3a40;
  --tint-caution:#3b2a24;
  --shape-primary:var(--blue-600);
  --shape-secondary:var(--navy-600);
  --fill-strong:#2263d6;
  --fill-change:#017273;
  --logo-plate:var(--ground);
  --icon-on-navy:var(--blue-tint);
  --hotspot-fill:var(--blue-400);
  --on-hotspot:var(--ground);
  --signal-fact:var(--blue-tint);
  --signal-change:var(--teal-tint);
  --signal-caution:var(--orange-tint);
  --chart-focus:var(--blue-400);
  --chart-muted:var(--navy-500);
  --chart-axis:var(--rule);
}
```

V obou režimech platí: bílé logo ČS leží na modrém čtvrtkruhu (`--shape-primary`), text na syté výplni je `var(--ink-inverse)`.
