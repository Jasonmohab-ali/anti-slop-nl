import sys
import unittest
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'skills/anti-slop-tekst-nl'))
from controle import controle

class Controle(unittest.TestCase):
    def test_voorwaarden(self):
        for a,b in [('tot 30%', '30%'), ('€ 29,95', '€ 29,99'), ('per jaar', 'per maand'),
                    ('niet betaald', 'betaald'), ('3 mei', '3 juni'), ('exclusief btw', 'inclusief btw'),
                    ('Je bestelling', 'Je bestelling staat in uw account')]:
            with self.subTest(a=a):
                self.assertTrue(list(controle(a,b)))

    def test_behoud(self):
        self.assertFalse(list(controle('Vanaf € 29 per maand.', 'Je betaalt vanaf €29 per maand.')))

    def test_skills(self):
        files = list(root.glob('skills/*/SKILL.md'))
        self.assertEqual(len(files), 7)
        for f in files:
            self.assertTrue(f.read_text().startswith('---\nname: '+f.parent.name+'\ndescription: '))
