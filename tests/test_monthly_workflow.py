import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from app.monthly_workflow import (
    prepare_monthly_run,
    run_monthly_dry_run
)


class MonthlyWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_directory.name)
        self.report_date = date(2026, 9, 12)

    def tearDown(self):
        self.temp_directory.cleanup()

    def create_pdf(self, name):
        file_path = self.temp_path / name
        file_path.write_bytes(b"%PDF-1.7\nTest report")

        return file_path

    def create_pair(self, seller, report_date="2026-09-12"):
        self.create_pdf(
            f"{seller} {report_date}--1.pdf"
        )
        self.create_pdf(
            f"{seller} {report_date}--2.pdf"
        )

    def test_complete_pairs_are_ready(self):
        self.create_pair("João")
        self.create_pair("Maria")

        plan = prepare_monthly_run(
            self.temp_path,
            self.report_date
        )

        self.assertTrue(plan.is_ready)
        self.assertEqual(len(plan.report_pairs), 2)
        self.assertEqual(plan.incomplete_reports, ())
        self.assertEqual(plan.invalid_files, ())

    def test_incomplete_pair_blocks_run(self):
        self.create_pdf(
            "João 2026-09-12--1.pdf"
        )

        plan = prepare_monthly_run(
            self.temp_path,
            self.report_date
        )

        self.assertFalse(plan.is_ready)
        self.assertEqual(len(plan.report_pairs), 0)
        self.assertEqual(
            len(plan.incomplete_reports),
            1
        )

    def test_invalid_pdf_blocks_run(self):
        self.create_pair("João")
        self.create_pdf("nome-invalido.pdf")

        plan = prepare_monthly_run(
            self.temp_path,
            self.report_date
        )

        self.assertFalse(plan.is_ready)
        self.assertEqual(len(plan.report_pairs), 1)
        self.assertEqual(len(plan.invalid_files), 1)

    def test_ignores_complete_pairs_from_other_dates(self):
        self.create_pair("João")
        self.create_pair(
            "Maria",
            report_date="2026-08-31"
        )

        plan = prepare_monthly_run(
            self.temp_path,
            self.report_date
        )

        self.assertTrue(plan.is_ready)
        self.assertEqual(len(plan.report_pairs), 1)
        self.assertEqual(
            plan.report_pairs[0].seller,
            "João"
        )

    @patch("builtins.print")
    def test_dry_run_returns_false_without_pairs(
        self,
        mock_print
    ):
        result = run_monthly_dry_run(
            self.temp_path,
            self.report_date
        )

        self.assertFalse(result)
        mock_print.assert_called()


if __name__ == "__main__":
    unittest.main()