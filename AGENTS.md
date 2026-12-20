# Pravidla pro AI a agenty

Tohle repo obsahuje tři samostatné design systémy retailového vzdělávání České spořitelny: **George design systém** (výchozí, složka `george/`), **FutureBanker Tmavý** (`futurebanker-tmavy/`) a **FutureBanker Světlý** (`futurebanker-svetly/`). Přehled je v [README.md](README.md).

## Nejdřív se zeptej, ve kterém designu

Než začneš tvořit prezentaci, slide, one-pager, thumbnail, banner nebo jiný vizuál, zeptej se:

> **Ve kterém designu to chceš: George (výchozí), FutureBanker Tmavý, nebo FutureBanker Světlý?**

- Když to zadání už říká, neptej se znovu.
- Když odpověď nepřijde (běžíš bez člověka), použij **George** a ve výstupu napiš, že jsi ho použil.
- Jeden materiál = jeden design. Systémy v jednom materiálu nemíchej.
- Materiály pro klienty a média patří do oficiální šablony ČS, ne do těchto systémů.

## Pak

- George: pravidla `george/GUIDE.md`, vzory `george/layouty/`, `george/onepagery/`, `george/formaty/`, kontrola `python3 george/_generator/kontrola/kontrola.py` (14/14).
- FutureBanker Tmavý: `futurebanker-tmavy/README.md`, tvoř v režimu dark (`data-theme="dark"`).
- FutureBanker Světlý: `futurebanker-svetly/README.md`.
- Nové styly jen z tokenů daného systému. Vymyšlená čísla vždy se štítkem „Ukázková data“.
