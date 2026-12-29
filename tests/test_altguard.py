
import tempfile
import unittest
from pathlib import Path

import importlib.util

CHECK_PATH = (
    Path(__file__).resolve().parents[1]
    / "alt-guard"
    / "check.py"
)

spec = importlib.util.spec_from_file_location(
    "check", CHECK_PATH
)

check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


class TestAltGuard(unittest.TestCase):

    def test_detects_missing_alt(self):
        with tempfile.TemporaryDirectory() as temp:
            html_file = Path(temp) / "index.html"
            html_file.write_text(
                '<img src="photo.jpg">',
                encoding="utf-8"
            )

            files, errors = check.scan_html_files(temp)

            self.assertEqual(len(files), 1)
            self.assertEqual(len(errors), 1)
            self.assertEqual(
                errors[0]["message"],
                "Image is missing alt text."
            )

    def test_accepts_image_with_alt(self):
        with tempfile.TemporaryDirectory() as temp:
            html_file = Path(temp) / "index.html"
            html_file.write_text(
                '<img src="photo.jpg" alt="A mountain">',
                encoding="utf-8"
            )

            files, errors = check.scan_html_files(temp)

            self.assertEqual(len(files), 1)
            self.assertEqual(len(errors), 0)

    def test_accepts_decorative_image(self):
        with tempfile.TemporaryDirectory() as temp:
            html_file = Path(temp) / "index.html"
            html_file.write_text(
                '<img src="decoration.png" alt="">',
                encoding="utf-8"
            )

            files, errors = check.scan_html_files(temp)

            self.assertEqual(len(errors), 0)

    def test_scans_nested_html_files(self):
        with tempfile.TemporaryDirectory() as temp:
            nested = Path(temp) / "pages"
            nested.mkdir()

            (nested / "page.html").write_text(
                '<img src="photo.jpg">',
                encoding="utf-8"
            )

            files, errors = check.scan_html_files(temp)

            self.assertEqual(len(files), 1)
            self.assertEqual(len(errors), 1)


if __name__ == "__main__":
    unittest.main()
