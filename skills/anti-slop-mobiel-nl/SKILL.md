---
name: anti-slop-mobiel-nl
description: Gebruik bij afgebroken Nederlandse labels, horizontaal scrollen, mobiele navigatie en responsive lay-outs die bij zoom of op kleine schermen vastlopen.
---

# Vind de eerste breedte waarop het misgaat

Lees ACCESSIBILITY.md. Volg één taak met echte inhoud. Probeer 320, 375, 768 en 1280 CSS-pixels als startpunten. Verander de breedte geleidelijk rond een breuk. Noteer bij welke breedte welk element faalt.

1. Test ‘Betalingsherinnering versturen’, een lang e-mailadres, een bedrag met decimalen en een lege lijst. Controleer ook 200% tekstvergroting en reflow bij 400% zoom vanaf 1280 CSS-pixels.
2. Zoek bij overloop eerst het te brede kind. Controleer vaste breedtes, de minimale inhoudsbreedte van flex- en griditems, afbeeldingen en onbreekbare waarden. Overweeg min-inline-size: 0 op het kind en overflow-wrap: anywhere voor lange identifiers. Verberg het probleem niet met globaal afkappen.
3. Laat kolommen omslaan waar de inhoud knelt. Handhaaf een logische lees- en tabvolgorde. Houd koppen bij waarden. Beperk noodzakelijk tweedimensionaal scrollen tot bijvoorbeeld de datatabel en maak die bereikbaar met het toetsenbord.
4. Test menu openen, sluiten en focusherstel. Controleer of een schermtoetsenbord, veilige schermranden of vaste actiebalk een foutmelding of invoerveld afdekt. Maak aanraakdoelen bij voorkeur 44 bij 44 CSS-pixels.
5. Herhaal de mislukte handeling op de probleemmaat en aan beide kanten daarvan. Meld welke fysieke apparaten of interacties alleen gesimuleerd zijn.
