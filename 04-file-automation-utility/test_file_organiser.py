import tempfile, unittest
from pathlib import Path
from file_organiser import category_for, organise, find_duplicates

class TestOrganiser(unittest.TestCase):
    def test_categories(self):
        self.assertEqual(category_for("photo.JPG"), "Images")
        self.assertEqual(category_for("report.pdf"), "Documents")
        self.assertEqual(category_for("mystery.xyz"), "Other")
    def test_dry_run_moves_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.png").write_bytes(b"x")
            organise(d, apply=False)
            self.assertTrue(Path(d, "a.png").exists())
    def test_apply_moves(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.png").write_bytes(b"x")
            organise(d, apply=True)
            self.assertTrue(Path(d, "Images", "a.png").exists())
    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.txt").write_text("same"); Path(d, "b.txt").write_text("same")
            Path(d, "c.txt").write_text("different")
            groups = find_duplicates(d)
            self.assertEqual(len(groups), 1)
            self.assertEqual(len(groups[0]), 2)
if __name__ == "__main__": unittest.main()
