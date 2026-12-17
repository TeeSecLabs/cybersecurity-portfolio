import hashlib
import tempfile
import unittest
from pathlib import Path
from verify_integrity import demo, inventory

class IntegrityTests(unittest.TestCase):
    def test_demo(self):
        c = demo()["comparison"]
        self.assertEqual(c, {"changed":["report.txt"], "missing":["notes.txt"],
                             "added":["new.txt"], "unchanged":["reference.txt"]})
    def test_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/"item"
            p.write_bytes(b"abc")
            self.assertEqual(inventory(folder)["item"],
                             {"sha256":hashlib.sha256(b"abc").hexdigest(),"bytes":3})
    def test_missing_folder(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                inventory(Path(folder)/"missing")
    def test_read_only(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/"document.txt"
            p.write_bytes(b"training evidence")
            inventory(folder)
            self.assertEqual(p.read_bytes(),b"training evidence")

if __name__ == "__main__":
    unittest.main()
