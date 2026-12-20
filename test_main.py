import os
import tempfile
import unittest
from pathlib import Path

import main


class GateTest(unittest.TestCase):
    def test_entry_passes_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            os.environ["ENTRY_OUTPUT"] = str(out)
            try:
                main.main()
            finally:
                del os.environ["ENTRY_OUTPUT"]
            text = out.read_text(encoding="utf-8")
        self.assertEqual(text, main.ENTRY)
        self.assertTrue(1 <= len(text) <= 200)
        self.assertTrue(text.strip())
        self.assertNotIn("\n", text)


if __name__ == "__main__":
    unittest.main()
