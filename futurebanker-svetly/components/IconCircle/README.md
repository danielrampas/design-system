# IconCircle

Kruh s originální ikonou ze šablony: 112 px (`icon-circle`) nebo 80 px (`--sm`), ikona 48 / 36 px.

- Varianty podkladu: výchozí `navy-500`; `--teal` `teal-600`; `--blue` `blue-600` — s ikonou `ink-inverse`; `--orange` `orange-400` s ikonou `ink`.
- Ikona se vkládá jako `<svg class="fb-icon" viewBox="0 0 24 24">` s cestami z `assets/Ikony/ikony.json`; třída `fb-icon` přepne kruh z tahu na výplň a barvu bere z `color`. Ručně kreslené ikony se nepoužívají.
- Mimo kruh: `<span class="fb-icon-inline">` 48 px (`icon-inline`) v barvě `blue-600`, např. vedle labelu nebo v seznamu.
- Použití: hlavička kroku (ProcessSteps, StepCards), záložka karty (TabCards), řádek srovnání (CompareRows), slide Komponenty. Ne vedle čísel a ne v tabulce.
- Konzument dodá: název ikony z 50 dostupných (rodiny v `assets/Ikony/README.md`).

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-icon-circle`, `.fb-icon-circle--sm`, `.fb-icon-circle--teal`, `.fb-icon-circle--blue`, `.fb-icon-circle--orange`, `.fb-icon`, `.fb-icon-inline`.
