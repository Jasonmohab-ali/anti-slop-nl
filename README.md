# Anti-slop NL

Zeven Nederlandstalige skills voor Codex, Claude Code en andere agents die SKILL.md lezen. Gebruik ze samen voor een productreview of kies één skill voor een concrete klus.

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

## Herkomst

Nederlandse bewerking van [Anti Slop 4.1.9 van Miqdad Badjuber](https://github.com/miqdadbadjuber/anti-slop/tree/bf84720b8e00e0c04f94825844440314ef4794f4) onder de [MIT-licentie](LICENSE). De instructies zijn ingekort en herschreven met Nederlandse voorbeelden. De pixelhulpmiddelen zijn overgenomen, de contrasttest gebruikt een apart gegevensbestand. De oorspronkelijke CLI en MCP-server zijn niet inbegrepen.
