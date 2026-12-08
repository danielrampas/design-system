# Kontrola kvality

Deset kontrol, které vznikly v auditu 3.2. Každá se pouští na vykreslené náhledy v obou režimech, ne na odhad z kódu. Platí pro změny systému i pro hotové materiály: kdo staví deck, one-pager nebo novou komponentu, projde je před předáním.

| # | Kontrola | Limit | Jak se měří |
|---|---|---|---|
| 1 | Kontrast textu | 4,5 : 1 pro každý text, i velký | barva textu proti skutečnému podkladu ve vykresleném náhledu, light i dark |
| 2 | Nejmenší písmo | slide 24 px, banner 22 px, one-pager 11 px | vypočtená velikost písma každého textu |
| 3 | Ořez a hustota | žádný oříznutý text; obsahový slide 40–90 slov | šířka obsahu proti šířce prvku; počet slov bez kickeru, zdroje a patičky |
| 4 | Pásma slidu | kicker y 58, titulek 106–279, status 293, lišta končí 916, zdroj 946, patička 988 (text 1006) | polohy prvků ve vykresleném slidu, tolerance 2 px; titulek smí přesáhnout jen o dotahy písmen (8 px) |
| 5 | Návody a styly | každá třída má návod, každá třída v náhledu existuje, každý token v textu existuje | porovnání `bundle.css`, náhledů, návodů a `tokens.json` |
| 6 | Česká typografie | nedělitelná mezera za k, s, v, z, o, u, a, i; „23 %“; bez „nyní, dle, lze“ | text náhledů |
| 7 | Barevná disciplína | modrá fakt, teal změna, oranžová jen výhrada; žádné staré pravidlo pořadí barev | dokumenty a třídy výhrady v náhledech |
| 8 | Úklid | každá třída má návod, žádný token bez použití mimo výjimky, žádná barva natvrdo v náhledu; varianty bez vlastního náhledu (ve 3.2: 45, většinou zpětná kompatibilita a bubliny pro dark) jsou popsané v návodu | styly, tokeny a náhledy |
| 9 | Přístupnost | každý obrázek má `alt` (dekorativní prázdný), `lang="cs"`, tabulka má hlavičku, význam nenese jen barva | značkování náhledů |
| 10 | Dokumentace | každá komponenta a každý oddíl je v README, žádné staré názvy mimo historii | text dokumentace |

Výjimky v kontrole 8: tokeny `object-3d-*` (limit pro výběr assetu), `signal-*` (aliasy pro grafy a vlastní komponenty) a `orange-500` (úplnost brandové palety). Opakovaná stejná pravidla ve stylech (např. tinta výhrady u šesti komponent) jsou záměr: každá komponenta má své třídy čitelně pohromadě.

Co měření nepozná: jestli slide dává smysl publiku, jestli je pořadí sdělení správné a jestli 3D objekt sedí k tématu. To se kontroluje pohledem na hotový výstup.
