# AnnotatedScreen

Obrazovka aplikace s číslovanými body, na které odkazují pravidla vedle (kompozice L18: obrazovka 3 sloupce + RuleList 9 sloupců).

- `.fb-annot` obalí obrázek (`.fb-annot__img`), body `.fb-hotspot` se umisťují `left`/`top` v procentech obrázku. Bod má 56 px (`hotspot`), `hotspot-fill` s číslem v `on-hotspot` a obrysem `ground`, aby byl čitelný na světlém i tmavém screenshotu.
- Mockup zařízení z `assets/Mockupy/` se vkládá bez rámečku; holý screenshot nebo desktop dostane `.fb-annot--framed` (`navy-600`, `radius-lg`).
- Bodů max. 5 na obrazovku. Každý bod má pravidlo se stejným číslem (`.fb-rule--linked`); bod bez pravidla neexistuje.
- Body nezakrývají prvek, o kterém mluví: leží na jeho pravém nebo dolním okraji.
- Screenshot je aktuální, česky a s demo daty. Mockupy v systému ukazují anglickou demo verzi George a slouží jen jako zástupný obrázek.
- Konzument dodá: screenshot nebo mockup, pozice bodů a pravidla.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-annot`, `.fb-annot--framed`, `.fb-annot__img`, `.fb-hotspot`.
