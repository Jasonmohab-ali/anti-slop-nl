---
name: anti-slop-toegankelijk-nl
description: Gebruik bij toegankelijkheidsreviews en herstel van contrast, toetsenbordbediening, focus, formulieren en foutmeldingen in interfaces.
---

# Controleer de hele handeling

Lees het lokale ACCESSIBILITY.md en de toepasselijke [A11Y-richtlijnen](https://raw.githubusercontent.com/fecarrico/A11Y.md/main/docs/en/A11Y.md). Volg het afgesproken profiel. Neem bij onbekend profiel WCAG 2.2 AA als voorlopig uitgangspunt en benoem die aanname.

1. Probeer zonder muis de hoofdtaak te voltooien, ook na een fout. Controleer Tab, Shift+Tab, Enter, spatie en de toetsen die bij het gekozen patroon horen. Geef een blokkade voorrang op cosmetiek.
2. Gebruik native knoppen voor acties en links voor navigatie. Controleer toegankelijke naam, rol en toestand. Koppel elk veld aan een zichtbaar label. Verbind de fout met het veld en laat ingevulde waarden staan. Meld dynamische resultaten aan hulptechnologie zonder onnodige focuswissel.
3. Bij een modaal venster gaat de focus naar binnen, blijft de achtergrond inactief en keert de focus na sluiten terug naar de opener of een logisch vervolg. Test ook sluiten met Escape. Zorg voor zichtbare, onbelemmerde focus bij navigatie en zoom.
4. Meet tekst tegen de werkelijke achtergrond, ook bij hover en focus. Reken voor gewone tekst met 4,5 op 1, voor grote tekst met 3 op 1 (vanaf 18 pt of 14 pt vet). Essentiële grafische informatie en herkenbare grenzen van bedieningselementen vragen doorgaans 3 op 1. Gebruik ook tekst of vorm voor status.
5. Controleer tekst op 200%, reflow op 320 CSS-pixels, verminderde beweging en aanraakdoelen. Streef naar 44 bij 44 CSS-pixels. Onder 24 bij 24 moet je voor AA de afstand of een toepasselijke uitzondering controleren.
6. Noteer per probleem de stap, het waargenomen effect, herstel en hertest. Onderscheid inspectie, automatische meting en handmatige tests met toetsenbord en schermlezer. Een scan alleen bewijst geen conformiteit.

Voer voor twee effen, ondoorzichtige kleuren vanuit deze skillmap bijvoorbeeld `python3 contrast-check.py FFFFFF 777777` uit. De verhouding is 4,48 op 1 en faalt voor gewone tekst. Het script kent de werkelijke lettergrootte, transparantie en achtergrondfoto niet.
