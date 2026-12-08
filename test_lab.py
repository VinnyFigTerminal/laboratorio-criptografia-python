import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from shutil import copyfile
from cryptography.fernet import Fernet

SOURCE = Path(__file__).resolve().parent


class LaboratoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in ('lab.py', 'encrypter.py', 'decrypter.py'):
            copyfile(SOURCE / name, self.root / name)
        self.lab = self.root / 'laboratorio'

    def run_script(self, name):
        return subprocess.run([sys.executable, '-B', str(self.root / name)], capture_output=True)

    def test_round_trip_and_no_overwrite(self):
        self.assertEqual(self.run_script('encrypter.py').returncode, 0)
        original = (self.lab / 'exemplo.txt').read_bytes()
        snapshot = {p.name: p.read_bytes() for p in self.lab.iterdir()}
        self.assertNotEqual(self.run_script('encrypter.py').returncode, 0)
        self.assertEqual(snapshot, {p.name: p.read_bytes() for p in self.lab.iterdir()})
        self.assertEqual(self.run_script('decrypter.py').returncode, 0)
        self.assertEqual(original, (self.lab / 'recuperado.txt').read_bytes())
        self.assertEqual(original, (self.lab / 'exemplo.txt').read_bytes())
        self.assertNotEqual(self.run_script('decrypter.py').returncode, 0)

    def test_wrong_key(self):
        self.assertEqual(self.run_script('encrypter.py').returncode, 0)
        (self.lab / 'chave.key').write_bytes(Fernet.generate_key())
        self.assertNotEqual(self.run_script('decrypter.py').returncode, 0)
        self.assertFalse((self.lab / 'recuperado.txt').exists())

    def test_tampered_token(self):
        self.assertEqual(self.run_script('encrypter.py').returncode, 0)
        (self.lab / 'exemplo.fernet').write_bytes(b'arquivo adulterado')
        self.assertNotEqual(self.run_script('decrypter.py').returncode, 0)
        self.assertFalse((self.lab / 'recuperado.txt').exists())

    def test_existing_original_preserved(self):
        self.lab.mkdir()
        original = self.lab / 'exemplo.txt'
        original.write_bytes(b'Nao alterar')
        self.assertNotEqual(self.run_script('encrypter.py').returncode, 0)
        self.assertEqual(original.read_bytes(), b'Nao alterar')
        self.assertFalse((self.lab / 'chave.key').exists())


if __name__ == '__main__':
    unittest.main()
