"""Vergelijk twee UTF-8-teksten lokaal. Signalen vragen om menselijke beoordeling."""
import argparse
import re
from collections import Counter
from pathlib import Path

PATROON = re.compile(
    r'(?:€\s*)?\d+(?:[.,:/-]\d+)*(?:\s*%)?|'
    r'\b(?:vanaf|tot(?: en met)?|uiterlijk|minimaal|maximaal|ongeveer|kan|kunnen|kunt|'
    r'meestal|tenzij|alleen|niet|geen|nooit|zonder|inclusief|exclusief|btw|'
    r'januari|februari|maart|april|mei|juni|juli|augustus|september|oktober|november|december|'
    r'per (?:dag|week|maand|kwartaal|jaar))\b', re.I)

def kenmerken(tekst):
    return Counter(re.sub(r'\s+', '', m.group().casefold()) for m in PATROON.finditer(tekst))

def controle(bron, nieuw):
    oud, nu = kenmerken(bron), kenmerken(nieuw)
    for label, verschil in [('Verdwenen', oud - nu), ('Toegevoegd', nu - oud)]:
        if verschil:
            yield label + ' — ' + ', '.join(verschil.elements())
    if re.search(r'\b(u|uw)\b', nieuw, re.I) and re.search(r'\b(je|jij|jou|jouw)\b', nieuw, re.I):
        yield 'Controleer de wisseling tussen u en je.'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for naam in ['bron', 'nieuw']:
        parser.add_argument(naam, type=Path)
    args = parser.parse_args()
    meldingen = list(controle(args.bron.read_text(encoding='utf-8'), args.nieuw.read_text(encoding='utf-8')))
    print('\n'.join(meldingen) or 'Geen signalen. Controleer betekenis en samenhang ook zelf.')
    raise SystemExit(int(bool(meldingen)))
