# Archiv: FutureBanker tmavý a FutureBanker Light

Starší verze design systému FutureBanker. Od 28. 11. 2026 platí jen [`../futurebanker-cs/`](../futurebanker-cs/) (rozhodnutí D1). Archiv slouží k úpravám starších materiálů a jako reference; nové materiály podle něj nevznikají.

## Obsah

| Složka | Verze | Zdroj | Co je uvnitř |
|---|---|---|---|
| `futurebanker-tmavy/` | FutureBanker 3.2 (11/2026) | artefakt Design System „FutureBanker“, verze z 28. 11. 2026 | sloučení tmavého FutureBankeru 2.4 a Light 1.13: jeden systém, režimy dark a light (`rezimy-dark-a-light.md`), 55 komponent, audit 11/2026, kontrola kvality |
| `futurebanker-svetly/` | FutureBanker Light 1.13 (11/2026) | artefakt Design System „FutureBanker Light“, verze z 25. 11. 2026 | světlá varianta tmavého systému, glow komponenty (GlowBlob, GlowLabel, GlowLine), `rozdily-proti-tmavemu.md` |
| `assets/Bubliny/` | – | assety artefaktu „FutureBanker“ | 37 rozostřených bublin a glow linek ze šablony Síť |
| `assets/Ramecky/` | – | assety artefaktu „FutureBanker“ | 21 rámečků obrázků (modrý, ocelový, tmavý × 7 poměrů stran) |

Každá složka systému má `README.md` (hlavní dokumentace), `tokens.json`, `design-system.json`, `components/<Komponenta>/README.md` + `preview.html` a `components/bundle.css`.

## Kde jsou assety

Popisy sad leží v `futurebanker-*/assets/<Sada>/README.md`. Soubory samotné:

| Sada | Soubory v repu |
|---|---|
| 3D-objekty, Ikony, Loga, Postavy, Mockupy | [`../futurebanker-cs/assets/`](../futurebanker-cs/assets/) (shodné soubory) |
| Bubliny, Ramecky | [`assets/`](assets/) |

Rozdíl: v Light se logo Erste Group jmenuje `Loga/cs-future-lab-bila.png`, v ostatních systémech `Loga/erste-group-bila.png` (stejný soubor).

## Náhledy komponent

`preview.html` byly psané pro prohlížeč artefaktu na claude.ai: obrázky vkládají přes `/_blob/<id>` a styly přes `bundle.css`. Mimo claude.ai se obrázky nezobrazí. Mapa `název souboru → id` je v `design-system.json` pod klíčem `assetGroups` (např. `Loga/sit-mark-bila.png` → `1933ce7193c5b358bf62b1e11a7f00fc`). Při oživení archivu stačí `/_blob/<id>` nahradit cestou k souboru podle této mapy.
