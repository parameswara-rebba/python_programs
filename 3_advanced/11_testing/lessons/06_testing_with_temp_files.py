# Lesson: Testing with temp files
# Run it from the repo root:  python 3_advanced/11_testing/lessons/06_testing_with_temp_files.py

"""Code that reads or writes files should be tested in a temporary folder, never in your real files."""

import tempfile
import unittest
from pathlib import Path


def save_note(folder, title, text):
    path = Path(folder) / f"{title.lower().replace(' ', '_')}.txt"
    path.write_text(text, encoding="utf-8")
    return path


class SaveNoteTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()       # a fresh empty folder for each test
        self.folder = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()                             # deleted again afterwards

    def test_file_name(self):
        path = save_note(self.folder, "Shopping List", "eggs")
        self.assertEqual(path.name, "shopping_list.txt")

    def test_content(self):
        path = save_note(self.folder, "x", "hello")
        self.assertEqual(path.read_text(encoding="utf-8"), "hello")

    def test_only_one_file(self):
        save_note(self.folder, "a", "1")
        self.assertEqual(len(list(self.folder.iterdir())), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
