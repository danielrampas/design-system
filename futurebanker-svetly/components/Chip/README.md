# Chip

Štítek stavu (pill) ze slidu Komponenty: **Nové** `blue-600`, **Řešení** `teal-600`, **Riziko** `orange-500`, **Hotovo** `navy-500`; text 26/700 `ink-inverse`, na oranžové `ink`.

- Výška 56 px, padding `space-4`, `radius-pill`. Používá se v tabulce, vedle labelu karty nebo v seznamu, max. 4 druhy v decku.
- Barva nese význam: nové = fakt (modrá), řešení = změna (teal), riziko = pozor (oranžová), hotovo = neutrál (ocelová).
- Kontrast textu: `ink-inverse` na `blue-600` 4,5:1, na `teal-600` 4,2:1, na `navy-500` 8,2:1; `ink` na `orange-500` 5,8:1. Bílý text na oranžové vychází jen 3,0:1, proto je na štítku Riziko tmavý. Pro menší text štítek nezmenšovat.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-chip`, `.fb-chip--new`, `.fb-chip--solution`, `.fb-chip--risk`, `.fb-chip--done`.
