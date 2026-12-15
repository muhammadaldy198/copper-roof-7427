import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import main


class EntryTest(unittest.TestCase):
    def test_line_gate(self):
        self.assertTrue(1 <= len(main.LINE) <= 140)
        self.assertNotIn("\n", main.LINE)
        self.assertIn("late", main.LINE.lower())

    def test_validate_rejects_bad_lines(self):
        for bad in ("", "x" * 141, "two\nlines late", "no anchor here"):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_writes_exact_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "nested" / "entry.txt"
            env = dict(os.environ, ENTRY_OUTPUT=str(out))
            subprocess.run(
                [sys.executable, "-P", "-s", str(Path(main.__file__))],
                check=True, env=env, cwd="/", capture_output=True, text=True,
            )
            data = out.read_bytes()
            self.assertEqual(data, main.LINE.encode("utf-8"))
            self.assertFalse(data.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
