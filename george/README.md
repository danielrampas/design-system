# George design systém

George design systém (do 20. 12. 2026 „FutureBanker v2“) je výchozí ze tří samostatných design systémů pro materiály Retail Education (ČS Future Lab); další dva jsou FutureBanker Tmavý a FutureBanker Světlý. Než se začne tvořit, AI se zeptá, ve kterém designu; bez odpovědi použije George. Pravidla vznikla 28. 11. 2026 po 10 kolech auditu (`AUDIT-LOG.md`) a už obsahují ta vylepšení. Tahle složka je celý systém, žádná podsložka „návrh“ vedle něj není.

Pravidla použití a rozhodnutí: **GUIDE.md**. Měření a historie: **AUDIT-LOG.md**.

## Obsah

| Složka / soubor | Co obsahuje | Počet |
|---|---|---|
| `tokens-v2.css` | barvy, písmo, typografická škála, mřížka, mezery, rádiusy | 1 |
| `components-v2.css` | komponenty `c-*` a kostra slidu `s-*` (vč. Funnel, HeroMetric, DecisionOptions) | ~48 komponent |
| `katalog/` | HTML katalog komponent (K1 základy, K2 text/čísla/data, K3 výuka, K4 assety) | 4 stránky |
| `layouty/` | slidy 1920 × 1080 pro školení a prezentace | 23 |
| `onepagery/` | A4 (1240 × 1754) briefing, tahák, report, rozhodnutí (OP4), průvodce s mapou kroků (OP5); `nahledy/` PNG | 5 |
| `formaty/` | thumbnaily, banner, hlavičky, pozvánka, Teams | 9 |
| `loga/lockupy.html` | logo na poli, lockupy, ochranná zóna, zákazy | 1 list |
| `assets-v2/tvary/` | tvary George (SVG, currentColor) | 8 |
| `assets-v2/vzory/` | pozadí 1920 × 1080 (roh, pilulka, oblouk × modrá, teal, navy) | 9 |
| `assets-v2/postavy/` | Česlav ve 3 pózách, vyříznutý do průhledného PNG | 3 |
| `AUDIT-LOG.md` | 10 kol auditu: fokus, nálezy, opravy, metriky, pravidla | 1 |
| `assets/Ikony/` | ikony SVG + `ikony.json` | 50 |
| `assets/Loga/` | loga ČS, Erste Group a mark sítě | 5 |
| `assets/3D-objekty/` | 3D objekty George, hlavní ilustrace | 121 |
| `assets/Postavy/` | bankéř a Česlav | 11 |
| `assets/Mockupy/` | George v zařízení | 3 |

HTML soubory odkazují na `../assets/` (3D objekty, loga, mockupy, ikony) a na `../tokens-v2.css` + `../components-v2.css`.
Otevřete je v Chrome; náhledy se renderují headless Chrome v nativní velikosti.

Všechna čísla ve vzorech jsou ilustrativní, kde jde o vymyšlená data, je v patičce štítek **Ukázková data**.

## Generátor
`_generator/` obsahuje Python skripty, které HTML vyrábějí (`layouts.py`, `onepagers.py`, `formats.py`, `katalog.py`, `logos.py`, `assets.py`, sdílené `common.py`), a `render.sh` pro PNG náhledy přes headless Chrome. Úpravy dělejte v generátoru, ne ručně v HTML. `_generator/kontrola/kontrola.py` vyrenderuje vše přes Playwright a ověří 14 pravidel (kontrast, velikosti, pásma, mezery, tokeny).

Výjimka: `onepagery/OP4-rozhodnuti.html` a `OP5-pruvodce.html` (od 7. 12. 2026) jsou psané ručně, generátor je nevyrábí. Upravujte je přímo v HTML a ověřte kontrolou.
