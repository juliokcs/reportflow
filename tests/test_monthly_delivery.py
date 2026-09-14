import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from app.delivery_plan import SellerRecipient
from app.monthly_delivery import (
    prepare_monthly_delivery,
    run_monthly_delivery_dry_run
)


class MonthlyDeliveryTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_directory.name)
        self.report_date = date(2026, 9, 12)

    def tearDown(self):
        self.temp_directory.cleanup()

    def create_pdf(self, name):
        file_path = self.temp_path / name
        file_path.write_bytes(
            b"%PDF-1.7\nTest report"
        )

        return file_path

    def create_pair(self, seller):
        self.create_pdf(
            f"{seller} 2026-09-12--1.pdf"
        )
        self.create_pdf(
            f"{seller} 2026-09-12--2.pdf"
        )

    def create_recipient(self, seller):
        return SellerRecipient(
            seller=seller,
            email=f"{seller.casefold()}@example.com",
            subject=f"Relatório {seller}"
        )

    def test_complete_delivery_is_ready(self):
        self.create_pair("Joao")

        recipients = [
            self.create_recipient("Joao")
        ]

        plan = prepare_monthly_delivery(
            self.temp_path,
            self.report_date,
            recipients
        )

        self.assertTrue(plan.is_ready)
        self.assertIsNotNone(plan.delivery_plan)
        self.assertEqual(
            len(plan.delivery_plan.deliveries),
            1
        )

    def test_incomplete_files_stop_delivery_plan(self):
        self.create_pdf(
            "Joao 2026-09-12--1.pdf"
        )

        recipients = [
            self.create_recipient("Joao")
        ]

        plan = prepare_monthly_delivery(
            self.temp_path,
            self.report_date,
            recipients
        )

        self.assertFalse(plan.is_ready)
        self.assertIsNone(plan.delivery_plan)

    def test_missing_recipient_blocks_delivery(self):
        self.create_pair("Joao")

        plan = prepare_monthly_delivery(
            self.temp_path,
            self.report_date,
            []
        )

        self.assertFalse(plan.is_ready)
        self.assertIsNotNone(plan.delivery_plan)
        self.assertIn(
            "Sem destinatário: Joao",
            plan.delivery_plan.errors
        )

    def test_invalid_recipient_blocks_delivery(self):
        self.create_pair("Joao")

        recipients = [
            SellerRecipient(
                seller="Joao",
                email="email-invalido",
                subject="Relatório"
            )
        ]

        plan = prepare_monthly_delivery(
            self.temp_path,
            self.report_date,
            recipients
        )

        self.assertFalse(plan.is_ready)
        self.assertEqual(
            plan.delivery_plan.deliveries,
            ()
        )

    @patch("builtins.print")
    def test_dry_run_approves_valid_delivery(
        self,
        mock_print
    ):
        self.create_pair("Joao")

        result = run_monthly_delivery_dry_run(
            self.temp_path,
            self.report_date,
            [self.create_recipient("Joao")]
        )

        self.assertTrue(result)
        mock_print.assert_called()


if __name__ == "__main__":
    unittest.main()