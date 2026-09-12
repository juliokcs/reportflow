import tempfile
import unittest
from datetime import date
from pathlib import Path

from app.report_pairing import (
    find_report_pairs,
    parse_report_file
)


class ReportPairingTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_directory.name)

    def tearDown(self):
        self.temp_directory.cleanup()

    def create_pdf(self, name):
        file_path = self.temp_path / name
        file_path.write_bytes(b"%PDF-1.7\nTest report")

        return file_path

    def test_parses_real_report_filename(self):
        file_path = Path(
            "João da Silva 2026-09-12--1.pdf"
        )

        report = parse_report_file(file_path)

        self.assertEqual(report.seller, "João da Silva")
        self.assertEqual(
            report.report_date,
            date(2026, 9, 12)
        )
        self.assertEqual(report.report_number, 1)
        self.assertEqual(report.path, file_path)

    def test_rejects_invalid_calendar_date(self):
        report = parse_report_file(
            "João 2026-02-30--1.pdf"
        )

        self.assertIsNone(report)

    def test_finds_complete_report_pair(self):
        sales_pdf = self.create_pdf(
            "João 2026-09-12--1.pdf"
        )
        clients_pdf = self.create_pdf(
            "João 2026-09-12--2.pdf"
        )

        pairs, incomplete, invalid = find_report_pairs(
            self.temp_path
        )

        self.assertEqual(len(pairs), 1)
        self.assertEqual(pairs[0].seller, "João")
        self.assertEqual(pairs[0].sales_pdf, sales_pdf)
        self.assertEqual(pairs[0].clients_pdf, clients_pdf)
        self.assertEqual(incomplete, [])
        self.assertEqual(invalid, [])

    def test_reports_incomplete_pair(self):
        sales_pdf = self.create_pdf(
            "Maria 2026-09-12--1.pdf"
        )

        pairs, incomplete, invalid = find_report_pairs(
            self.temp_path
        )

        self.assertEqual(pairs, [])
        self.assertEqual(len(incomplete), 1)
        self.assertEqual(incomplete[0].path, sales_pdf)
        self.assertEqual(incomplete[0].report_number, 1)
        self.assertEqual(invalid, [])

    def test_supports_variable_seller_count(self):
        for seller in ["João", "Maria"]:
            self.create_pdf(
                f"{seller} 2026-09-12--1.pdf"
            )
            self.create_pdf(
                f"{seller} 2026-09-12--2.pdf"
            )

        pairs, incomplete, invalid = find_report_pairs(
            self.temp_path
        )

        self.assertEqual(len(pairs), 2)
        self.assertEqual(
            [pair.seller for pair in pairs],
            ["João", "Maria"]
        )
        self.assertEqual(incomplete, [])
        self.assertEqual(invalid, [])

    def test_reports_invalid_pdf_files(self):
        self.create_pdf("nome-fora-do-padrao.pdf")

        corrupted_pdf = (
            self.temp_path /
            "Carlos 2026-09-12--1.pdf"
        )
        corrupted_pdf.write_bytes(b"not a real PDF")

        text_file = self.temp_path / "observacao.txt"
        text_file.write_text("ignore me")

        pairs, incomplete, invalid = find_report_pairs(
            self.temp_path
        )

        invalid_names = {
            file_path.name for file_path in invalid
        }

        self.assertEqual(pairs, [])
        self.assertEqual(incomplete, [])
        self.assertEqual(
            invalid_names,
            {
                "nome-fora-do-padrao.pdf",
                "Carlos 2026-09-12--1.pdf"
            }
        )


if __name__ == "__main__":
    unittest.main()