import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import storage
from models import Student, Course


class StorageTests(unittest.TestCase):
    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            test_file = Path(temp_dir) / "data.json"
            with patch.object(storage, "FILE_NAME", test_file):
                storage.save_data([Student(1, "Asha", 20, ["Python"])],
                                  [Course(1, "Python", [1])])
                students, courses = storage.load_data()
                self.assertEqual(students[0].name, "Asha")
                self.assertEqual(courses[0].name, "Python")
                saved = json.loads(test_file.read_text(encoding="utf-8"))
                self.assertIn("students", saved)
                self.assertIn("courses", saved)

    def test_missing_file_returns_empty_lists(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.object(storage, "FILE_NAME", Path(temp_dir) / "missing.json"):
                self.assertEqual(storage.load_data(), ([], []))


if __name__ == "__main__":
    unittest.main()
