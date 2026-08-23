import tempfile
import unittest
from pathlib import Path

from app.report_manager import is_pdf_file


class ReportManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_directory.name)

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_nonexistent_file_is_rejected(self):
        file_path = self.temp_path / "missing.pdf"

        self.assertFalse(is_pdf_file(file_path))

    def test_empty_pdf_is_rejected(self):
        file_path = self.temp_path / "empty.pdf"
        file_path.touch()

        self.assertFalse(is_pdf_file(file_path))

    def test_wrong_extension_is_rejected(self):
        file_path = self.temp_path / "report.txt"
        file_path.write_bytes(b"%PDF-1.7")

        self.assertFalse(is_pdf_file(file_path))

    def test_pdf_signature_is_accepted(self):
        file_path = self.temp_path / "report.pdf"
        file_path.write_bytes(
            b"%PDF-1.7\nTemporary test content"
        )

        self.assertTrue(is_pdf_file(file_path))


if __name__ == "__main__":
    unittest.main()