# Postavy

Originály PNG. Postava stojí vpravo na 4–5 sloupcích gridu, spodní hrana na patičce, nikdy přes čísla.

## Bankéř budoucnosti (stylizovaný 3D, průhledné pozadí)
Průvodce adaptací a tréninkovým obsahem. Šest póz, póza = funkce slidu. Zdroj 1080 × 1080 px, póza s tabletem 2048 × 2048 px.

| Soubor | Póza | Funkce |
|---|---|---|
| `banker-tablet.png` | stojí s tabletem v ruce | úvod, titul, zadání |
| `banker-neutralni.png` | neutrální stoj | obsah, předěl |
| `banker-zkrizene-ruce.png` | zkřížené ruce | shrnutí, „co platí“ |
| `banker-otevrene-dlane.png` | otevřené dlaně, zdvižené obočí | otázka, otevřený bod, Cíl diskuze |
| `banker-ruka-nahoru.png` | ukazuje nahoru/do dálky | další krok, vize |
| `banker-ukazuje.png` | ukazuje na diváka | úkol pro publikum, „Pro regiony“ |

Postava zabírá jen střed plátna (u pózy s tabletem zhruba třetinu šířky); velikost se řídí výškou postavy, ne hranou souboru.

## Česlav (realistický avatar)
Jen pro obsah o Česlavovi (AI trenér). Vpravo na `ground` bez blobu.

| Soubor | Co | Pozadí |
|---|---|---|
| `ceslav-portret.png` | portrét po pás, 1620 × 2160 | průhledné |
| `ceslav-neutralni.png` | celá postava, neutrální, 2160 × 3840 | průhledné |
| `ceslav-tablet.png` | celá postava s tabletem, 1536 × 2752 | **černé, neprůhledné** |
| `ceslav-zkrizene-ruce.png` | celá postava, zkřížené ruce, 1536 × 2752 | **černé, neprůhledné** |
| `ceslav-otevrene-dlane.png` | celá postava, otevřené dlaně, 1536 × 2752 | **černé, neprůhledné** |

Tři pózy na černém pozadí jdou jen do režimu dark, na `ground` s jemným přechodem k okraji (maska; `mix-blend-mode:screen` nefunguje spolehlivě kvůli šedým tónům); v režimu light se nepoužívají. Pro light je potřeba verze s průhledností. Portrét a neutrální póza mají průhledné pozadí a fungují v obou režimech.

V režimu light: Bankéř budoucnosti má bílou obuv, která s bílým pozadím splývá (změřeno na neutrální póze: 3 % obrysu pod 1,3:1). Postava proto stojí na kruhu `shape-secondary`, na kartě `surface` nebo spodní hranou na patičce s linkou, ne volně na bílé ploše.
