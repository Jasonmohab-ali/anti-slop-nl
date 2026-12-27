<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/antislop-banner.png">
  <img src="assets/antislop-banner-light.png" alt="Anti Slop" width="100%">
</picture>

<div align="center">

# Anti-slop NL

**Zeven Nederlandse skills voor Codex en Claude Code. Controleer wat een herschrijving verandert, test een website en houd codecommentaar bruikbaar.**

[![Tests van de Nederlandse skills](https://github.com/Jasonmohab-ali/anti-slop-nl/actions/workflows/skills.yml/badge.svg)](https://github.com/Jasonmohab-ali/anti-slop-nl/actions/workflows/skills.yml)
[![MIT-licentie](https://img.shields.io/badge/licentie-MIT-0f7a5a)](LICENSE)
[![Codex](https://img.shields.io/badge/Codex-7_skills-151515)](#codex)
[![Claude Code](https://img.shields.io/badge/Claude_Code-7_skills-a84020)](#claude-code)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/images/demo.png">
  <img src="docs/images/demo.gif" width="840" alt="De tekstcontrole meldt dat het woord tot is verdwenen. Tot 30% korting is veranderd in een vaste korting van 30%.">
</picture>

[Snelstart](#snelstart) · [Voorbeelden](#voor-en-na) · [Werking](#hoe-het-werkt) · [Installatie](#installeren) · [Veelgestelde vragen](#veelgestelde-vragen) · [Made by](#made-by)

</div>

## Snelstart

Installeer het pakket in [Codex](#codex) of [Claude Code](#claude-code) vanuit je [lokale kopie](#installeren). Probeer daarna deze opdracht in een nieuwe sessie.

> Controleer of mijn aanbod hetzelfde blijft. In de offerte staat ‘Je bespaart tot 30% per jaar.’ Op de website staat ‘Je bespaart 30% per jaar.’ Welke woorden moet ik terugzetten?

Het woord **tot** maakt van 30% een bovengrens. De demo toont de echte melding van het lokale controlescript. [Bekijk de stilstaande versie](docs/images/demo.png) of [oefen met een betaalverzoek op AI Buildprint](https://aibuildprint.nl/gratis/skills/pakketten/anti-slop-nl).

## Hoe het werkt

De agent kiest op basis van je opdracht welke instructies relevant zijn. Bij een website kunnen meerdere skills samenwerken. Een losse tekstcontrole heeft geen browser nodig.

```mermaid
flowchart TD
    A["Je opdracht"] --> B["Codex of Claude Code"]
    B --> C["Tekst en voorwaarden"]
    B --> D["Ontwerp, mobiel en toegankelijkheid"]
    B --> E["Codecommentaar"]
    B --> F["Beeldvergelijking"]
    C --> G["Vergelijk het resultaat met de bron"]
    D --> G
    E --> G
    F --> G
    G --> H["Verbeterde versie of beoordeling"]
```

## Voor en na

[Website](assets/gifs/website.gif) · [Tekst](assets/gifs/tekst.gif) · [Toegankelijkheid](assets/gifs/toegankelijkheid.gif) · [Mobiel](assets/gifs/mobiel.gif) · [Code](assets/gifs/code.gif)

De vijf gifjes tonen eerst het origineel en na twee seconden de bewerking. Ze stoppen vanzelf. De beelden komen uit [Anti Slop van Miqdad Badjuber](https://github.com/miqdadbadjuber/anti-slop/tree/bf84720b8e00e0c04f94825844440314ef4794f4/assets). De tekst in de beelden is Engels. Dit zijn voorbeelden uit het oorspronkelijke project.

### Website

De tweede versie combineert de kwaliteitscontrole met ontwerpkeuzes uit `DESIGN.md`. Bekijk ook de twee tussenstappen om het verschil te zien.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/compare/ui/w-all.webp">
  <img src="assets/gifs/website.gif" alt="De landingspagina wisselt van een nagebootste terminal naar een geïllustreerde voorpagina." width="100%">
</picture>

| Voor | Na |
| --- | --- |
| [![Een landingspagina met een verzonnen snelheidsclaim in een terminal.](assets/compare/ui/without.webp)](assets/compare/ui/without.webp) | [![Een illustratie over de hele breedte met één kop en navigatie voor dit product.](assets/compare/ui/w-all.webp)](assets/compare/ui/w-all.webp) |
| Een landingspagina met een verzonnen snelheidsclaim in een terminal. | Een illustratie over de hele breedte met één kop en navigatie voor dit product. |

[Bekijk de gif voor website](assets/gifs/website.gif)

| Alleen Anti Slop | Alleen de ontwerpregels |
| --- | --- |
| [![Eenvoudige donkere pagina zonder verzonnen cijfers.](assets/compare/ui/w-antislop.webp)](assets/compare/ui/w-antislop.webp) | [![Pagina met een grote foto en een onbewezen rendementsclaim.](assets/compare/ui/w-design.webp)](assets/compare/ui/w-design.webp) |

### Tekst

| Voor | Na |
| --- | --- |
| [![Een aankondiging vol hoofdletters, emoji’s en superlatieven.](assets/compare/copywriting/before.png)](assets/compare/copywriting/before.png) | [![Dezelfde aankondiging in gewone zinnen met een concrete boodschap.](assets/compare/copywriting/after.png)](assets/compare/copywriting/after.png) |
| Een aankondiging vol hoofdletters, emoji’s en superlatieven. | Dezelfde aankondiging in gewone zinnen met een concrete boodschap. |

[Bekijk de gif voor tekst](assets/gifs/tekst.gif)

### Toegankelijkheid

| Voor | Na |
| --- | --- |
| [![Een inlogformulier met bleke labels en een rond keuzerondje.](assets/compare/human/before.png)](assets/compare/human/before.png) | [![Donkere labels, een selectievakje, onderstreepte links en een duidelijke inlogknop.](assets/compare/human/after.png)](assets/compare/human/after.png) |
| Een inlogformulier met bleke labels en een rond keuzerondje. | Donkere labels, een selectievakje, onderstreepte links en een duidelijke inlogknop. |

[Bekijk de gif voor toegankelijkheid](assets/gifs/toegankelijkheid.gif)

### Mobiel

| Voor | Na |
| --- | --- |
| [![Een dashboard met een afgebroken kop en een tabel die buiten het scherm valt.](assets/compare/layoutmobile/before.png)](assets/compare/layoutmobile/before.png) | [![Het dashboard in één kolom met een ringdiagram en gestapelde balken.](assets/compare/layoutmobile/after.png)](assets/compare/layoutmobile/after.png) |
| Een dashboard met een afgebroken kop en een tabel die buiten het scherm valt. | Het dashboard in één kolom met een ringdiagram en gestapelde balken. |

[Bekijk de gif voor mobiel](assets/gifs/mobiel.gif)

### Code

| Voor | Na |
| --- | --- |
| [![Python met decoratieve scheidingslijnen en commentaar dat de code herhaalt.](assets/compare/code/before.png)](assets/compare/code/before.png) | [![Dezelfde code met alleen de toelichting die informatie toevoegt.](assets/compare/code/after.png)](assets/compare/code/after.png) |
| Python met decoratieve scheidingslijnen en commentaar dat de code herhaalt. | Dezelfde code met alleen de toelichting die informatie toevoegt. |

[Bekijk de gif voor code](assets/gifs/code.gif)

## Probeer dit

> Gebruik anti-slop-tekst-nl. Maak deze zin korter en behoud de voorwaarden. ‘Wij willen u erop attenderen dat de betaling uiterlijk op 3 mei bij ons binnen dient te zijn.’

Een goede uitkomst is ‘Zorg dat uw betaling uiterlijk op 3 mei bij ons binnen is.’ De kortere versie ‘Betaal op 3 mei’ verliest de ontvangsttermijn.

| Skill | Wanneer gebruik je die? |
| --- | --- |
| [anti-slop-nl](skills/anti-slop-nl/SKILL.md) | Beoordeel een hele pagina of gebruikersreis. |
| [anti-slop-tekst-nl](skills/anti-slop-tekst-nl/SKILL.md) | Herschrijf in de stem van de afzender en controleer voorwaarden. |
| [anti-slop-ui-nl](skills/anti-slop-ui-nl/SKILL.md) | Maak de hoofdactie en de gevolgen ervan duidelijk. |
| [anti-slop-mobiel-nl](skills/anti-slop-mobiel-nl/SKILL.md) | Vind waar lange woorden, zoom of een toetsenbord de bediening hinderen. |
| [anti-slop-toegankelijk-nl](skills/anti-slop-toegankelijk-nl/SKILL.md) | Test onder andere contrast, focus en herstel na een fout. |
| [anti-slop-code-nl](skills/anti-slop-code-nl/SKILL.md) | Verwijder overbodig commentaar en behoud technische redenen. |
| [anti-slop-pixel-nl](skills/anti-slop-pixel-nl/SKILL.md) | Vergelijk een render met een toegestane beeldreferentie. |

## Installeren

[Gebruik als GitHub-template](https://github.com/Jasonmohab-ali/anti-slop-nl/generate) om een eigen versie te onderhouden. Voor gewoon gebruik volstaat een lokale kopie.

```sh
git clone https://github.com/Jasonmohab-ali/anti-slop-nl.git
cd anti-slop-nl
```

Voer de opdrachten voor je eigen programma uit vanuit de hoofdmap van de lokale kopie. Bewaar die map voor updates.

### Codex

```sh
codex plugin marketplace add "$PWD"
codex plugin add anti-slop-nl@jason-skills-nl
```

### Claude Code

```sh
claude plugin marketplace add "$PWD"
claude plugin install anti-slop-nl@jason-skills-nl
```

Open daarna een nieuwe sessie. Vraag bijvoorbeeld om de skill anti-slop-tekst-nl te gebruiken. Kies één installatiemethode per programma om dubbele vermeldingen te voorkomen.

### Automatisch gebruiken

De beschrijvingen helpen de agent om per opdracht de juiste skill te kiezen. Test in een nieuwe sessie met ‘Maak deze e-mail korter zonder de voorwaarden te veranderen’. Voor expliciete projectregels kun je het gemarkeerde blok uit [AGENTS.md](AGENTS.md) of [CLAUDE.md](CLAUDE.md) toevoegen aan het overeenkomstige bestand van je project. Pas het pad aan naar de geïnstalleerde skills. Laat bestaande regels staan.

### Andere agents

Kopieer een gewenste submap uit skills met alle bijbehorende bestanden naar de skillmap van je agent. Voor een project met Cursor kun je bijvoorbeeld .cursor/skills/ gebruiken. Voor agents die alleen instructiebestanden lezen kun je in AGENTS.md naar het relevante SKILL.md verwijzen en vragen dat vóór de taak te lezen.

## Lokale controles

De instructies werken zonder extra pakketten. De tekstcontrole en contrastmeting gebruiken alleen Python 3.

```sh
python3 skills/anti-slop-tekst-nl/controle.py bron.txt nieuw.txt
python3 skills/anti-slop-toegankelijk-nl/contrast-check.py --selftest
python3 -m unittest discover -s tests
```

De tekstcontrole meldt onder meer gewijzigde bedragen, voorbehouden en gemengde aanspreekvormen. Ze telt woorden en getallen. Twee bedragen die van plaats wisselen kunnen daardoor onopgemerkt blijven. Lees de betekenis altijd na.

Voor optionele beeldmetingen staan de pakketten in [requirements.txt](skills/anti-slop-pixel-nl/requirements.txt). Gebruik een aparte Python-omgeving. De meegeleverde meetprogramma’s hebben deels Engelstalige uitvoer.

## Status

De tests controleren onder meer de zeven skillmappen, wijzigingen in bedragen en voorwaarden en negen contrastvoorbeelden. Bekijk de [laatste testrun](https://github.com/Jasonmohab-ali/anti-slop-nl/actions/workflows/skills.yml). De tests meten niet hoe vaak een agent zelfstandig de juiste skill kiest.

## Veelgestelde vragen

<details>
<summary>Moet ik alle zeven skills installeren?</summary>

Je kunt ook één map uit [skills](skills) kopiëren naar de skillmap van je agent. Neem de hele map mee zodat eventuele controlescripts beschikbaar blijven.

</details>

<details>
<summary>Moet ik de naam van de skill steeds noemen?</summary>

De agent kan zelf kiezen. Met de [projectregels](#automatisch-gebruiken) maak je die keuze expliciet. Noem de naam als je één specifieke controle wilt afdwingen.

</details>

<details>
<summary>Heb ik Python nodig?</summary>

De schrijfinstructies werken zonder Python. Voor de lokale tekstcontrole en contrastmeting heb je Python 3 nodig. De beeldvergelijking gebruikt extra pakketten.

</details>

<details>
<summary>Herkent de tekstcontrole elke betekenisverandering?</summary>

Nee. Als je in twee zinnen de prijzen verwisselt, staan dezelfde bedragen nog in de tekst. Controleer daarom per product of de juiste prijs erbij staat.

</details>

<details>
<summary>Blijven mijn teksten lokaal?</summary>

Het script controle.py leest twee lokale bestanden en drukt de verschillen af. Wat je met een AI-agent deelt, valt onder de instellingen van die agent. Gebruik fictieve gegevens om te oefenen.

</details>

<details>
<summary>Hoe kan ik de Nederlandse en Engelse variant naast elkaar gebruiken?</summary>

Kies voor een Nederlandse opdracht bijvoorbeeld anti-slop-tekst-nl. Vermijd dubbele instructies door in je projectregels aan te geven welke variant voorrang krijgt.

</details>

<details>
<summary>Mag ik deze skills aanpassen voor mijn bedrijf?</summary>

Ja. Bewaar de [MIT-licentie](LICENSE), de auteursrechtvermeldingen en de licenties bij de meegeleverde onderdelen. Gebruik de [GitHub-template](https://github.com/Jasonmohab-ali/anti-slop-nl/generate) voor een eigen kopie.

</details>

## Meewerken

Ken je een zin die de controle ten onrechte goedkeurt? [Meld een voorbeeld](https://github.com/Jasonmohab-ali/anti-slop-nl/issues/new/choose) met fictieve gegevens. In de [bijdragegids](CONTRIBUTING.md) staat hoe je zelf een test toevoegt.

## Made by

[Jason Mohab-Ali](https://jasonmohabali.nl) maakte de Nederlandse bewerking en de lokale tekstcontrole. Op [AI Buildprint](https://aibuildprint.nl/gratis) vind je meer Nederlandstalige oefeningen.

<a href="https://jasonmohabali.nl"><img src="docs/images/buttons/website.gif" height="44" alt="Website van Jason Mohab-Ali"></a>
<a href="https://www.youtube.com/@jasonmohabali"><img src="docs/images/buttons/youtube.gif" height="44" alt="YouTube"></a>
<a href="https://www.instagram.com/jasonmohabali/"><img src="docs/images/buttons/instagram.gif" height="44" alt="Instagram"></a>
<a href="https://www.linkedin.com/in/jasonmohab-ali/"><img src="docs/images/buttons/linkedin.gif" height="44" alt="LinkedIn"></a>
<a href="https://www.tiktok.com/@jason.mohabali"><img src="docs/images/buttons/tiktok.gif" height="44" alt="TikTok"></a>
<a href="https://www.threads.com/@jasonmohabali"><img src="docs/images/buttons/threads.gif" height="44" alt="Threads"></a>
<a href="https://aibuildprint.nl"><img src="docs/images/buttons/ai-buildprint.gif" height="44" alt="AI Buildprint"></a>

Vind je dit pakket handig? Geef het een ster op GitHub.

<a href="https://github.com/Jasonmohab-ali/anti-slop-nl"><img src="docs/images/buttons/star.gif" height="44" alt="Geef Anti-slop NL een ster op GitHub"></a>

## Herkomst en licentie

De acht geanimeerde knoppen komen uit [Prestige Player](https://github.com/Jasonmohab-ali/prestige-player/tree/19089468296e0072b0b9763d2d3505a757aea66a/docs/images/buttons). De [bijbehorende MIT-licentie](docs/images/buttons/LICENSE) is meegeleverd.

Nederlandse bewerking van [Anti Slop 4.1.9 van Miqdad Badjuber](https://github.com/miqdadbadjuber/anti-slop/tree/bf84720b8e00e0c04f94825844440314ef4794f4) onder de [MIT-licentie](LICENSE). De instructies zijn ingekort en herschreven met Nederlandse voorbeelden. De pixelhulpmiddelen zijn overgenomen, de contrasttest gebruikt een apart gegevensbestand. De oorspronkelijke CLI en MCP-server zijn niet inbegrepen.

<!-- jason-projects:start -->

## Meer projecten van Jason Mohab-Ali

| [AI Buildprint](https://aibuildprint.nl) | [Prestige Player](https://github.com/Jasonmohab-ali/prestige-player) |
| :---: | :---: |
| <a href="https://aibuildprint.nl"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/ai-buildprint.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/ai-buildprint.gif" alt="Volg een offerteaanvraag van invoer via controle naar resultaat." width="420"></picture></a> | <a href="https://github.com/Jasonmohab-ali/prestige-player"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/prestige-player.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/prestige-player/1c5632268c1dbc83f652e33fc093d13f0b641ff3/docs/images/demo.gif" alt="Zoek een woord in de ondertiteling, kies een hoofdstuk en wissel van spelerstijl." width="420"></picture></a> |

| [AI Buildprint Studio](https://studio.aibuildprint.nl) | [AI Buildprint Agent](https://agent.aibuildprint.nl) |
| :---: | :---: |
| <a href="https://studio.aibuildprint.nl"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/studio.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/studio.gif" alt="Kies een offertetool en bekijk de voorbeeldapps van Studio." width="420"></picture></a> | <a href="https://agent.aibuildprint.nl"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/agent.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/agent.gif" alt="Wissel tussen een conceptmail, een afspraak en een offerte." width="420"></picture></a> |

| [AI Buildprint MCP’s](https://aibuildprint.nl/gratis/mcp) | [Jason Mohab-Ali](https://jasonmohabali.nl) |
| :---: | :---: |
| <a href="https://aibuildprint.nl/gratis/mcp"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/mcp.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/mcp.gif" alt="Bekijk de uitleg over MCP-servers en de verwijzing naar Notion." width="420"></picture></a> | <a href="https://jasonmohabali.nl"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/jason.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/jason.gif" alt="Open de menu’s Software en Cases op de website van Jason." width="420"></picture></a> |

| [Servicedesk](https://jasonmohabali.dev) | [SEOs.studio](https://seos.studio) |
| :---: | :---: |
| <a href="https://jasonmohabali.dev"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/servicedesk.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/servicedesk.gif" alt="Kies automatisering en bekijk de vraag over de gewenste startdatum." width="420"></picture></a> | <a href="https://seos.studio"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/seos.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/seos.gif" alt="Bekijk de voorbeeldscore van een homepage en de bijbehorende controles." width="420"></picture></a> |

| [FirstReply.nl](https://firstreply.nl) | [1Creation.app](https://1creation.app) |
| :---: | :---: |
| <a href="https://firstreply.nl"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/firstreply.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/firstreply.gif" alt="Bekijk de voorbeeldinbox met gesprekken en klantgegevens." width="420"></picture></a> | <a href="https://1creation.app"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/1creation.png"><img src="https://raw.githubusercontent.com/Jasonmohab-ali/anti-slop-nl/a8d215836973904af6789e1c68da430fc8729b07/docs/images/screens/1creation.gif" alt="Bekijk de voorbeeldpagina en de onderdelen van de werkruimte." width="420"></picture></a> |

[Prestige Player](https://github.com/Jasonmohab-ali/prestige-player) · [Big Buck Bunny](https://peach.blender.org/) © Blender Foundation · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

<!-- jason-projects:end -->
