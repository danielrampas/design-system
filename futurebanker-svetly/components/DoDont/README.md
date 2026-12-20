# DoDont

Správný a chybný příklad vedle sebe (Ano / Ne) pro výukové materiály a pravidla.

- Dvě karty `surface` 6 + 6 sloupců: `.fb-dodont__item` s teal linkou a štítkem Ano, `.fb-dodont__item--dont` s oranžovou linkou a štítkem Ne. Význam nese ikona a slovo, barva ho jen podporuje.
- Příklad leží v `.fb-dodont__example` na `ground`; chybný příklad je přeškrtnutý oranžovou úhlopříčkou 4 px.
- Pod příkladem jedna věta `.fb-dodont__note` 28 `ink-muted`: proč ano, proč ne.
- Vždy dvojice se stejným obsahem v obou verzích, ať je vidět jen rozdíl. Max. dvě dvojice na slide.
- Konzument dodá: dva příklady (text, obrázek nebo Illustration) a dvě věty zdůvodnění.

**Třídy** (všechny, které komponenta má v `components/bundle.css`): `.fb-dodont`, `.fb-dodont__item`, `.fb-dodont__item--dont`, `.fb-dodont__label`, `.fb-dodont__example`, `.fb-dodont__note`.
