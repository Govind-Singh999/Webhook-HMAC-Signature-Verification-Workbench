import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze, parse_json

class ProjectTests(unittest.TestCase):
    def test_result_01(self):
        self.assertEqual(analyze({'key_hex': '0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b', 'payload_hex': '4869205468657265', 'signature_hex': 'b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7'}), {'valid': True})

    def test_result_02(self):
        self.assertEqual(analyze({'key_hex': '0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b', 'payload_hex': '4869205468657265', 'signature_hex': '0000000000000000000000000000000000000000000000000000000000000000'}), {'valid': False})

    def test_result_03(self):
        self.assertEqual(analyze({'key_hex': '0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b', 'payload_hex': '4869205468657266', 'signature_hex': 'b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7'}), {'valid': False})

    def test_result_04(self):
        self.assertEqual(analyze({'key_hex': '0B0B0B0B0B0B0B0B0B0B0B0B0B0B0B0B0B0B0B0B', 'payload_hex': '4869205468657265', 'signature_hex': 'B0344C61D8DB38535CA8AFCEAF0BF12B881DC200C9833DA726E9376C2E32CFF7'}), {'valid': True})

    def test_result_05(self):
        self.assertEqual(analyze({'key_hex': '0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c0c', 'payload_hex': '4869205468657265', 'signature_hex': 'b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7'}), {'valid': False})

    def test_result_06(self):
        self.assertEqual(analyze({'key_hex': '0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b', 'payload_hex': '', 'signature_hex': '0000000000000000000000000000000000000000000000000000000000000000'}), {'valid': False})

    def test_invalid_01(self):
        with self.assertRaises(ValueError): analyze({'key_hex': '0b', 'payload_hex': '', 'signature_hex': '0000000000000000000000000000000000000000000000000000000000000000'})

    def test_invalid_02(self):
        with self.assertRaises(ValueError): analyze({'key_hex': '0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b', 'payload_hex': 'a', 'signature_hex': '0000000000000000000000000000000000000000000000000000000000000000'})

    def test_invalid_03(self):
        with self.assertRaises(ValueError): analyze({'key_hex': '0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b', 'payload_hex': '', 'signature_hex': '00000000000000000000000000000000000000000000000000000000000000'})

    def test_invalid_04(self):
        with self.assertRaises(ValueError): analyze({'key_hex': '0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b0b', 'payload_hex': '  ', 'signature_hex': '0000000000000000000000000000000000000000000000000000000000000000'})

    def test_cli_demo(self):
        run=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(run.stdout),json.loads(Path('examples/output.json').read_text()))

    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'bad.json'; path.write_text('{')
            run=subprocess.run([sys.executable,'main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(run.returncode,2)

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError): parse_json('{"a":1,"a":2}')
