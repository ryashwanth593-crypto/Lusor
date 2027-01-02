from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReadmeSmokeTest(unittest.TestCase):
    def test_readme_identifies_project_and_scope(self):
        readme = ROOT / "README.md"
        self.assertTrue(readme.is_file(), "README.md should exist")

        content = readme.read_text(encoding="utf-8")
        self.assertIn("# Lusor", content)
        self.assertIn("Android automation skills", content)


if __name__ == "__main__":
    unittest.main()
