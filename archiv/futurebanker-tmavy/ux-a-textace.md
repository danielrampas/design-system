# UX a textace

Zásady vytěžené z **CSAS CookBooku 3.0** (Product Design ČS, červen 2026: Desatero designu digitálních aplikací a Komunikační desatero) a převedené na to, co tvoří FutureBanker: prezentace, podklady a výukové materiály. CookBook píše pravidla pro aplikace; tady je jejich obdoba pro slide a modul. Kde se pravidlo týká přímo klientských textů v George, platí originál a George Design System.

## Desatero materiálů FutureBanker

| # | Zásada CookBooku | Co to znamená pro slide a výukový modul |
|---|---|---|
| 1 | Mobile first | Navrhuj pro nejhorší kanál: sdílená obrazovka v Teams a PDF na telefonu. Text pod 26 px (13 pt) jen pro zdroj, patičku a kicker (24 px); nic pod 24 px. |
| 2 | Bez změny kanálu | Všechno potřebné k rozhodnutí nebo ke splnění úkolu je na slidu. Odkaz ven je doplněk, ne podmínka. |
| 3 | Viditelnost tlačítka | Jedna akce na slide. Akční lišta je jedna a vždy na stejném místě (y 824–916); v e-learningu je hlavní tlačítko jedno a nemění polohu. |
| 4 | Krok zpět | Čtenář vždy ví, kde je: kicker `KATEGORIE / TÉMA`, číslo slidu, obsah s čísly sekcí. V modulu je Zpět a Další vždy na stejném místě. |
| 5 | Minimum scrollování | 40–90 slov a 3–5 jednotek na slide. Raději dva slidy než menší písmo; a naopak jednu myšlenku nedrobit na pět slidů. |
| 6 | Konzistence vizuálních prvků | Jedna sada outline ikon, jeden styl 3D objektů (George), jedna postava. Žádné emoji, žádné míchání sad. |
| 7 | Předvyplňování informací | Co víme, neptáme se: podklad k rozhodnutí má doporučenou variantu, šablona má předvyplněnou strukturu, úkol má vzor řešení. |
| 8 | Input bez námahy | Když po publiku něco chceme, řekneme přesně co a do kdy a nabídneme volby (Varianta A / B, Ano / Ne), ne otevřenou otázku. |
| 9 | Dva režimy | Každý materiál funguje v režimu dark i light bez změny značkování. Asset se proto kontroluje na obou pozadích: bílé logo patří na modrý čtvrtkruh, pózy Česlava na černém pozadí jen do dark. U ilustrace se kontroluje kontrast objektu proti panelu. |
| 10 | Performance | Slide se dá pochopit do pěti vteřin: titulek + jeden důkaz. Obrázky se vkládají ve velikosti použití, deck se posílá jako PDF. |

Body 1 a 10 obsahují pracovní hranice FutureBanker (26 px, pět vteřin), ne citaci CookBooku.

## Textace

Platí pro všechny texty v materiálech; u ukázek klientských textů (George, e-mail, promoplocha) doslova.

- **Jen to potřebné, k věci.** Krátké věty, dlouhá souvětí rozdělit, výčet do bodů. Interní procesy nepopisovat.
- **Žádná bankovština.** Spisovně, ale lidsky: *můžou, ho, už, jde, teď, tady, podle* místo *mohou, jej, již, lze, nyní, zde, dle*.
- **Aktivně a na člověka.** „Stačí, když kliknete“, ne „Je třeba kliknout“. V interních materiálech 1. osoba množného čísla („ladíme“, „už měníme“).
- **Tón.** Přívětivý, ne žoviální; humor jen tam, kde sedí. V klientských textech vykání s velkým V.
- **Ženy i muži.** Neutrální množné číslo („založili, sjednali“) místo lomítek.
- **Tlačítko říká, co bude dál.** „Přejít k podpisu“, „Pokračovat“, „Spočítat“ podle toho, co čeká na další obrazovce.
- **Název nezkracovat směrem ke klientům.** Vždy „Česká spořitelna“. Zkratka ČS a „Spořka“ jen v interních materiálech.
- **Nadpis bez tečky, text bez vykřičníků.** Výjimka: jeden vykřičník u pozitivní zprávy (gratulace, odměna).
- **Bez dvojsmyslů a ironie.** Čtenář ve spěchu nebo ve stresu čte doslova.
- **Číslo patří do nadpisu**, případně na začátek podnadpisu.
- **Jednopísmenná předložka nezůstává na konci řádku** (v, k, s, z, a, i, o, u): pevná mezera.

### Limity délky

| Prvek | Limit | Ideál |
|---|---|---|
| Titulek slidu | 2 řádky, 1100 px | celá věta se závěrem |
| Nadpis banneru, karty, promoplochy | 30 znaků | 25 znaků, 4–5 slov |
| Podnadpis | 90 znaků | 50 znaků, 2 řádky, končí výzvou |
| Popisek pole ve formuláři | bez slovesa a otázky | „Rodinný stav“, ne „Jaký je Váš rodinný stav?“ |
| Chybová hláška | říká, co udělat | „Vyberte aspoň jednu možnost“, bez „prosím“ |
| Pravidlo v RuleList | 3 řádky | jedna věta |

## Vzor: pravidla + anotovaná obrazovka

Hlavní výukový vzor CookBooku: vlevo obrazovka s číslovanými body, vpravo pravidla ve skupinách **Obsah · Vzhled a zobrazení · Textace**. Ve FutureBanker je to kompozice L18 (AnnotatedScreen + RuleList):

- barva skupiny nese význam: výchozí modrá, teal pro změnu, oranžová jen pro výhradu (místo teal · levandulová · růžová v CookBooku),
- číslování je průběžné přes skupiny, bod na obrazovce a pravidlo sdílí číslo,
- titulek slidu je i tady závěr („Startovací místo má jednu hlavní nabídku“), ne název kapitoly,
- správný a chybný příklad se ukazuje dvojicí DoDont (L19).

Z CookBooku se **nepřebírá**: záložková navigace kapitol v horní liště (v decku ji nahrazuje kicker a obsah), ručně psané žluté šipky a poznámky (čtvrtá barva mimo systém) a aubergine / indigo gradient pozadí.
