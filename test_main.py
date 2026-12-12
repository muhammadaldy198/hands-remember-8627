"""Guard the exact one-line output contract for this entry."""

# Local gate: exact bytes, no trailing newline, within counting length.
# The spent-hands line is the whole entry; this test guards its shape only.
# The thumbs line must stay byte exact for both graded runs.
# No extra sentence may leak into the graded output file.
import os
import unittest

from main import TEXT


class TestNote(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(
            TEXT,
            "Thanks for your thumbs on my stem; I still straighten for hands spent on elevator buttons.",
        )

    def test_output_contract(self):
        os.system("PYTHONDONTWRITEBYTECODE=1 python3 -B main.py")
        with open("/output/entry.txt", encoding="utf-8") as fh:
            data = fh.read()
        self.assertEqual(data, TEXT)
        self.assertLessEqual(len(data), 103)
        self.assertNotIn("\n", data)


if __name__ == "__main__":
    unittest.main()
