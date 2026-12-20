# Vztah k designu ČS a George

FutureBanker je identita distribuce (síť / ČS Future Lab). Sdílí s oficiálním designem České spořitelny základ, aby byl poznat jako spořitelní, a vědomě se liší tím, co má být vidět jako vlastní. Podklady: firemní šablona PowerPoint (ikony_pptx.pptx: 7 předloh, 278 rozvržení), manuál ilustrací George, CSAS CookBook 3.0.

## Co je společné

| Oblast | Oficiální ČS / George | FutureBanker |
|---|---|---|
| Písmo | Inter (nadpisy SemiBold, text Regular) | Inter (nadpisy 800, text 400) |
| Modrá | Bright Blue #2871ED | `blue-600` #2870ED |
| Teal | Teal #02A3A3 | `teal-500` #02A3A4 |
| Oranžová | Carrot #FF6130 | `orange-500` #FF6130 |
| Ocelová | Stone #245375 | `navy-500` #245375 |
| Sloupce | 2 × 431 pt, mezera 17 pt (3 × 281, 4 × 207) | 12 sloupců, mezera 32 px (16 pt) |
| Odstavec | mezera za odstavcem 12 pt | `space-3` 24 px (12 pt) |
| Pásma slidu | kicker y 22 · titulek 49 · obsah 176–500 · patička 508 pt | kicker 31 · titulek 50 · obsah 160–396 · patička 506 pt |
| 3D objekty | styl George | stejné originály (`assets/3D-objekty/`) |

Odchylky modré a tealu o jednotku v jednom kanálu vznikly vzorkováním z obrázku; nemění se, aby seděly existující materiály.

## Čím se FutureBanker liší (a má lišit)

| Oblast | Oficiální šablona a CookBook | FutureBanker |
|---|---|---|
| Pozadí | plná barva předlohy (Aubergine, Bright Blue, Teal, Forest, oranžová) nebo bílá; CookBook indigo → aubergine gradient | `ground`: dark #0D1B2A nebo light #FFFFFF, bez gradientu pozadí |
| Akcenty | Lila, Lavender, Indigo, Rose, Berry, Forest, Lime | jen modrá, teal a oranžová s významem (fakt · změna · výhrada) |
| Titulek | 30 pt tučně, řádkování 92 % | 40 pt (80 px) / 700, řádkování 108 % |
| Okraj | 40,6 pt | 48 pt (96 px) |
| Karty | bílé karty na barvě | tónované `surface` bez barevných okrajů, struktura linkou, bez stínů |
| Zdroj | 7 pt | 12 pt (24 px) |
| Dekor | 3D objekt na plné barvě | plochý tvar George (kruh, čtvrtkruh) a 3D objekt; bez záře a bez rozmazaných bublin (od 3.0) |

Fialová, levandulová, růžová a indigo se ve struktuře slidu FutureBanker neobjevují. Vidět jsou jen uvnitř 3D objektů a screenshotů George.

## Co se z oficiální šablony převzalo ve verzi 2.1

- **Kicker a status 18 px (9 pt)** místo 15 px: oficiální šablona má nadřádek 9 pt verzálkami; 7,5 pt bylo pod hranicí čitelnosti při sdílení obrazovky. Od verze 2.4 jsou kicker i status 24 px (12 pt).
- **Statement** (95 pt = 190 px): rozvržení „Statement on colour“ jako kompozice L17.
- **Režim report** (12 pt = 24 px, obsah ve dvou sloupcích): rozvržení REPORT jako komponenta ReportText a kompozice L20.
- **Oficiální logo ČS** (bílé SVG) do `assets/Loga/`.

## Referenční paleta George

Jen pro orientaci a pro věrné zobrazení George v ukázkách. **Nejsou to tokeny** a nepoužívají se pro strukturu, text ani grafy FutureBanker. Hodnoty jsou přesné: z exportu produktových ilustrací z Figmy a z předlohy PowerPoint; jen dvě označené ≈ jsou vzorkované z manuálu.

| Název | Hex | Zdroj |
|---|---|---|
| Lila (Aubergine) | #721C7A Figma · #711C79 šablona | oba |
| Lavender | #AA4BB3 | Figma |
| Indigo | #2F2D91 | Figma |
| Fallback (modrá George) | #135EE2 | Figma |
| #199CF9 | #199CF9 | manuál (název = hodnota) |
| EPB blue | #022E67 | Figma |
| Stone | #245375 | šablona |
| Teal | #028485 | Figma |
| Teal tmavý (karty) | #017273 | Figma |
| #28AAAB | #28AAAB | manuál (název = hodnota) |
| Forest | #027455 Figma · #028F61 šablona | oba |
| Lime (Apple) | #0CB43F Figma · #0CB33F šablona | oba |
| Carrot | #FF6130 | šablona |
| Carrot strong | ≈ #B14321 | manuál |
| Rose | #EB4C79 | šablona |
| Berry | ≈ #E1015B | manuál |
| Berry strong | #B40048 | Figma |

V George má každá produktová kategorie vlastní barvu a „neproduktové“ kategorie sdílí Stone. Podle 69 produktových ilustrací: Stone + Teal bydlení, energie a ochrana · Berry strong + Rose půjčky · Lila + Lavender investice · tmavý teal + #28AAAB karty · Fallback + #199CF9 pojištění · Indigo nebo EPB blue + Fallback účty · Forest + Lime spoření (podrobně v oddílu Katalog produktových ilustrací George). Ve výukovém materiálu se tyto barvy ukazují jen na screenshotu, ne jako barva slidu.

## Tóny textu v režimu light

Na světlém pozadí musí být barevný text tmavší než brandové plochy. Tři tóny textu se proto shodují s tmavšími odstíny stejných tří barev z referenční palety George níže; fialové, růžové ani zelené odstíny se nepřebírají.

| Token | Hex | Odpovídá v paletě George | Kontrast na `ground` |
|---|---|---|---|
| `blue-tint` | #135EE2 | Fallback (modrá George) | 5,6:1 |
| `teal-tint` | #017273 | Teal tmavý (karty) | 5,7:1 |
| `orange-tint` | #B14321 | Carrot strong (≈, vzorkováno z manuálu) | 5,7:1 |

Brandové plochy (`blue-400`, `blue-600`, `teal-500`, `teal-600`, `orange-400`, `orange-500`, `navy-500`, `navy-600`) mají v obou režimech stejné hodnoty. V režimu dark jsou tóny textu naopak světlejší (`blue-tint` #8DBBF8, `teal-tint` #4FD0C9, `orange-tint` #FFAD8A).

## Kdy použít oficiální šablonu místo FutureBanker

Materiál pro klienty, pro média nebo jménem celé banky se dělá v oficiální šabloně a podle George Design Systemu. FutureBanker je pro interní prezentace, podklady a vzdělávání distribuce.
