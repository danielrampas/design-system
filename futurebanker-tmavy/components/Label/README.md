# Label

Štítek nad porovnávaným obsahem: Varianta A / B, otevřený bod, pilot. Tónovaný obdélník `radius-sm`, text 28/700 v barvě významu. Nahrazuje skleněný štítek s glow (GlowLabel).

- `.fb-label` fakt (`tint-fact` + `blue-tint`), `.fb-label--b` / `--change` změna (`tint-change` + `teal-tint`), `--caution` výhrada, `--neutral` bez významu.
- Dvě rovnocenné varianty: A modrá, B teal. „Dnes vs. nově“: dnes `--caution`, nově `--change`.
- Max. 2 štítky na slide. Nikdy verzálky s rozestupem.
- Starší třídy `.fb-glow-label`, `--a`, `--b` dál fungují a vykreslí se bez záře.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-label`, `.fb-label--b`, `.fb-label--change`, `.fb-label--caution`, `.fb-label--neutral`, `.fb-glow-label`, `.fb-glow-label--a`, `.fb-glow-label--b`.
