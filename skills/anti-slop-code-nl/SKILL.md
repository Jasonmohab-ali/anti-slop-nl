---
name: anti-slop-code-nl
description: Gebruik bij het opschonen van overbodige AI-commentaren, docstrings en onduidelijke toelichting in bestaande code zonder gedragswijziging.
---

# Bewaar de reden achter de code

Lees de omringende functie, aanroepers en tests. Zoek wat een volgende ontwikkelaar verkeerd zou kunnen veranderen als de uitleg verdwijnt.

- Schrap een parafrase zoals ‘Verhoog de teller’ boven teller += 1. Laat een onderbouwde reden staan, bijvoorbeeld ‘De leverancier telt de eerste pagina als 1’.
- Controleer beweringen over volgorde, tijdzones, compatibiliteit en prestaties aan de hand van contracten of tests. Verzin geen reden bij een raadselachtig getal. Benoem twijfel in de review.
- Houd publieke API-documentatie, licentietekst, generatorgrenzen, voorbeelden, lintinstructies, typeaanwijzingen en verwijzingen naar incidenten intact. Een commentaar kan door gereedschap worden gelezen.
- Volg de taal van de codebase. Vertaal geen identifiers, foutcodes of publieke velden. Houd hernoemingen en refactors buiten een opdracht die alleen commentaar betreft.
- Bekijk de diff. Controleer nieuwe regels rond return, plaatsing van directives en eventuele doctests. Voer de relevante bestaande checks uit en vermeld wat je niet kon draaien.

Voorbeeld bij een bewezen afspraak dat een export de einddatum uitsluit. Vervang ‘Voeg een dag toe’ door ‘De gebruiker kiest een inclusieve einddatum. De export stopt vóór de opgegeven dag.’ Ontbreekt die afspraak, controleer eerst een grensgeval.
