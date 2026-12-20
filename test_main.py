"""Gate checks for the birthday-excuse entry."""

import os
import tempfile
import unittest
from pathlib import Path

import main


class EntryGateTests(unittest.TestCase):
    def test_written_line_matches_entry_and_fits(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "entry.txt"
            os.environ["ENTRY_OUTPUT"] = str(target)
            try:
                main.main()
            finally:
                os.environ.pop("ENTRY_OUTPUT", None)
            written = target.read_text(encoding="utf-8")
        self.assertEqual(written, main.ENTRY)
        self.assertGreaterEqual(len(written), 1)
        self.assertLessEqual(len(written), 200)
        self.assertTrue(written.strip())
        self.assertNotIn("\n", written)


if __name__ == "__main__":
    unittest.main()
