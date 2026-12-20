# Ikony

50 originálních ikon ze šablony Síť (Sit_sablona_prezentace_v3, slide „Ikony“), vytažených z PDF ve vektoru – nic není překreslené. Jde o obrysové ikony uložené jako plné tvary (obrys je převedený na výplň); pro systém jsou jen přepočítané na mřížku 24 × 24 s kresbou v poli 2–22.

**Dvě podoby:**

- `ikona-<název>.svg` – jednotlivé soubory v barvě šablony `blue-600` (#2870ED) pro vložení jako obrázek (`<img>`, PowerPoint, Confluence).
- `ikony.json` – stejné ikony jako cesty SVG s `currentColor`. Pro slidy a náhledy v HTML: `<svg class="fb-icon" viewBox="0 0 24 24">…cesty…</svg>`, barvu určuje CSS `color` (v tónovaném IconCircle tinta významu, v plném ocelovém `icon-on-navy`, v řádku `accent`, ve srovnání tinta varianty).

**Rodiny:**

| Rodina | Ikony |
|---|---|
| Lidé | `lide`, `uzivatel`, `sluchatka`, `pece`, `predani`, `podani-ruky` |
| Komunikace | `odeslat`, `chat`, `megafon`, `telefon` |
| Cíle a stav | `cil`, `zvonek`, `napad`, `raketa`, `pohar`, `hvezda`, `hotovo`, `vlajka`, `varovani`, `otazka` |
| Proces a data | `obnovit`, `tok`, `organizace`, `vetveni`, `trend`, `graf-rust`, `graf-kolac`, `meric`, `nastaveni`, `banka` |
| Finance | `mince`, `karta`, `pytel`, `trezor`, `penezenka`, `stit`, `kalkulacka`, `kalendar`, `hodiny`, `dokument` |
| Vzdělávání a nástroje | `skoleni`, `ukol-hotovo`, `kniha`, `hledat`, `tablet`, `prezentace`, `notebook`, `aplikace`, `domov`, `misto` |

**Pravidla:** jedna sada v celém materiálu, žádné míchání s emoji ani s jinou ikonovou sadou. Velikosti: 48 px v kruhu 112 px, 36 px v kruhu 80 px, 48 px v záložce karty a v řádku (`icon-inline`), 56 px v řádku srovnání. Ikona nikdy nenese význam sama: vždy má vedle sebe text. Datové a statusové slidy jsou bez ikon. Ikony se nepřebarvují mimo `ink`, `ink-inverse`, `blue-600` a tinty; nedeformují se a nedoplňují vlastními tvary.

Názvy jsou česky bez diakritiky; `tablet` v původním inventáři figuroval jako telefon, `meric` jako gauge, `aplikace` jako grid.
