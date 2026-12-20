# Rámečky

21 originálů ze šablony Síť (slide „Assety rámečky“): 7 formátů ve třech stylech. Rámeček je podklad pro obrázek, screenshot, graf nebo 3D objekt, ne dekorace prázdného místa. PNG s průhledností a s jemným stínem zapečeným v obrázku.

## Styly

| Styl | Soubory | Přechod (změřeno z originálu) | V HTML |
|---|---|---|---|
| Modrý | `ramecek-modry-*.png` | vodorovně `blue-400` #4A8EF0 → `blue-600` #2870ED | `.fb-frame` |
| Ocelový | `ramecek-ocelovy-*.png` | vodorovně `navy-500` #245375 → `navy-600` #1C425C | `.fb-frame--steel` |
| Tmavý | `ramecek-tmavy-*.png` | svisle #30648E → #214B6A (50 %) → `navy-600` #1C425C (75 %) → #1B4860 | `.fb-frame--dark` |

Modrý nese hlavní obsah slidu (jeden na slide). Ocelový a tmavý jsou neutrální podklad pro screenshoty a fotky; tmavý má nahoře světlejší hranu, proto se hodí pod obsah s vlastním tmavým pozadím.

## Formáty

| Formát | Přípona souboru | Viditelná plocha (px) | Doporučené použití |
|---|---|---|---|
| 1 : 1 | `-1x1.png` | 1198 × 1198 | portrét, 3D objekt, QR kód |
| 4 : 3 | `-4x3.png` | 1598 × 1198 | screenshot aplikace, fotografie |
| 16 : 9 | `-16x9.png` | 1598 × 898 | screenshot slidu, náhled videa |
| 2 : 1 | `-2x1.png` | 1598 × 798 | graf, široký screenshot |
| 3 : 1 | `-3x1.png` | 1598 × 531 | pás s několika čísly, banner |
| 4 : 1 | `-4x1.png` | 1598 × 398 | citace, lišta s textem |
| 6 : 1 | `-6x1.png` | 1598 × 265 | podklad nadpisu nebo štítku |

Každý soubor má kolem viditelné plochy průhledný okraj 37 px se stínem (soubor 1672 px na šířku, u formátu 1 : 1 1272 px). Při zarovnání na grid se počítá s viditelnou plochou, ne s hranou souboru.

## Pravidla

- **PowerPoint:** vkládá se PNG. Obsah (obrázek, screenshot) leží uvnitř rámečku s vnitřním okrajem aspoň `space-2`.
- **HTML:** rámeček kreslí CSS třída (`.fb-frame`, `.fb-frame--steel`, `.fb-frame--dark`, `.fb-frame--soft`), protože drží `radius-sm` při každé velikosti. Od verze 3.0 je to plná plocha bez přechodu a stínu; přechod a stín mají jen PNG originály pro PowerPoint. PNG má zaoblení zapečené: při šířce 226 px odpovídá `radius-sm` (6 px), při zvětšení roste úměrně.
- Rámeček se neroztahuje nerovnoměrně. Když formát nesedí, vybere se jiný ze sedmi.
- Na slidu max. dva styly rámečků; text přímo na modrém rámečku jen `ink-inverse` a od 28 px.
- Stín je součást originálu ze šablony. Jiné stíny se v systému nepoužívají.
