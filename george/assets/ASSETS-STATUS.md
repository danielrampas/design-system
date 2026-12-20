# Stav obrazových assetů

Porovnání souborů ve složkách `assets/` s manifestem FutureBanker Light.

## Loga — kompletní
- V manifestu: 5
- Obnoveno pod původním názvem: 5

## Ikony — kompletní + nespárované
- V manifestu: 50
- Obnoveno pod původním názvem: 50
- Navíc / nespárované: `ikony.json`

## 3D-objekty — částečná
- V manifestu / původním README: 121 (Daniel uváděl 122; viz nespárovaný snímek slidu)
- Obnoveno pod původním názvem: 52
- Chybí (69): `aktovka.png`, `banka.png`, `bankovky-bez-loga.png`, `bankovky-euro.png`, `bankovky-george.png`, `bankovky.png`, `bublina.png`, `budovy.png`, `chat-napad.png`, `chat-otazka.png`, `darek.png`, `destnik-plus.png`, `destnik.png`, `dokument-hotovo-modry.png`, `dokument-hotovo-zeleny.png`, `hotovo.png`, `hrnek.png`, `hvezdicka-fialova.png`, `hvezdicka-oranzova.png`, `hvezdicky-modre.png`, `kalkulacka.png`, `karty-debetni.png`, `karty-kreditni.png`, `kolo.png`, `kompas.png`, `konektor.png`, `kostky.png`, `kufr.png`, `kurzor-fialovy.png`, `letadlo.png`, `lupa.png`, `mince-diamant.png`, `mince-euro-dolar.png`, `mince-nanuk.png`, `mince-plus.png`, `mince-stribrna.png`, `mince-zlata-bok.png`, `mince-zlata-celni.png`, `mince-zlata-sikma.png`, `mince-zlata.png`, `mince-zlate.png`, `server-chyba.png`, `sklenice-mince.png`, `srdce-tep.png`, `stit-hotovo-modry.png`, `stit-hotovo.png`, `taska-jidlo.png`, `tasky.png`, `telefon-george-deti.png`, `telefon-george.png`, `telefon-hvezda.png`, `telefon-karta-fialova.png`, `telefon-varovani.png`, `telefon-zvonek.png`, `telefon.png`, `tenisky.png`, `terc.png`, `trezor.png`, `uzivatel-george.png`, `uzivatel-plus.png`, `valecek-tyrkysovy.png`, `valecek.png`, `varovani.png`, `vaza-rozbita.png`, `volant.png`, `vstupenka.png`, `zamek.png`, `zlate-slitky.png`, `zvonek.png`
- Nespárované (1): `_incoming/03debc847cd110778f324951d49599193142fe41d252250c98cee8b23cbdeabf.png` — snímek slidu Česlav G11 (1920 × 1080, 171556 B), není 3D objekt
- Podrobnosti: `assets/3D-objekty/ASSETS-STATUS.md`

## Mockupy — kompletní
- V manifestu: 3
- Obnoveno pod původním názvem: 3

## Postavy — kompletní
- V manifestu: 11
- Obnoveno pod původním názvem: 11

## Bubliny — v tomhle repu nejsou
Složka `assets/Bubliny/` sem zkopírovaná nebyla. Patří k systémům FutureBanker Tmavý a Světlý (v manifestu 37 souborů), v tomto repu jsou v `futurebanker-assety/Bubliny/`. Originál zůstává ve složce design systému na počítači. Nové materiály podle tohohle systému ji nepoužívají.

## Ramecky — v tomhle repu nejsou
Složka `assets/Ramecky/` sem zkopírovaná nebyla. Patří k systémům FutureBanker Tmavý a Světlý (v manifestu 21 souborů), v tomto repu jsou v `futurebanker-assety/Ramecky/`. Originál zůstává ve složce design systému na počítači. Nové materiály podle tohohle systému ji nepoužívají.


## Poznámka k logům

Soubor `assets/Loga/cs-future-lab-bila.png` je v indexu popsaný jako „ČESKÁ spořitelna · Future Lab, bílá“, ale jeho obsah je **logo Erste Group**. Oficiální bílé logo České spořitelny je v `ceska-sporitelna-bila.svg` a na světlém pozadí patří na destičku `.fb-logo-plate`. Soubor jsme nepřejmenovávali (originály se nemění). Až přijde správný originál Future Lab, nahradí tento PNG.

## Stav k 28. 11. 2026
3D-objekty: kompletní, 121/121 PNG ověřeno podle velikosti z manifest.json.

## Repo design-system (8. 12. 2026)
V repu `design-system` jsou složky `Bubliny/` (37) a `Ramecky/` (21) v `futurebanker-assety/` (do 20. 12. 2026 `archiv/assets/`), stažené z design systému „FutureBanker“ a ověřené kontrolním součtem. George je nepoužívá.
