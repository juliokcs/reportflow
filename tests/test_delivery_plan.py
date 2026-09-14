import unittest
from datetime import date
from pathlib import Path

from app.delivery_plan import (
    SellerRecipient,
    build_delivery_plan
)
from app.report_pairing import ReportPair


class DeliveryPlanTests(unittest.TestCase):
    def create_pair(self, seller):
        return ReportPair(
            seller=seller,
            report_date=date(2026, 9, 12),
            sales_pdf=Path(
                f"{seller} 2026-09-12--1.pdf"
            ),
            clients_pdf=Path(
                f"{seller} 2026-09-12--2.pdf"
            )
        )

    def test_builds_delivery_for_each_seller(self):
        pairs = [
            self.create_pair("João"),
            self.create_pair("Maria")
        ]

        recipients = [
            SellerRecipient(
                seller="João",
                email="joao@example.com",
                subject="Relatório João"
            ),
            SellerRecipient(
                seller="Maria",
                email="maria@example.com",
                subject="Relatório Maria"
            )
        ]

        plan = build_delivery_plan(
            pairs,
            recipients
        )

        self.assertTrue(plan.is_ready)
        self.assertEqual(len(plan.deliveries), 2)
        self.assertEqual(
            len(plan.deliveries[0].attachments),
            2
        )
        self.assertEqual(plan.errors, ())

    def test_missing_recipient_blocks_delivery(self):
        pairs = [self.create_pair("João")]

        plan = build_delivery_plan(pairs, [])

        self.assertFalse(plan.is_ready)
        self.assertEqual(plan.deliveries, ())
        self.assertIn(
            "Sem destinatário: João",
            plan.errors
        )

    def test_recipient_without_reports_blocks_delivery(self):
        recipients = [
            SellerRecipient(
                seller="Maria",
                email="maria@example.com",
                subject="Relatório"
            )
        ]

        plan = build_delivery_plan([], recipients)

        self.assertFalse(plan.is_ready)
        self.assertIn(
            "Sem relatórios: Maria",
            plan.errors
        )

    def test_duplicate_seller_blocks_delivery(self):
        pairs = [self.create_pair("João")]

        recipients = [
            SellerRecipient(
                seller="João",
                email="primeiro@example.com",
                subject="Relatório"
            ),
            SellerRecipient(
                seller="  JOÃO  ",
                email="segundo@example.com",
                subject="Relatório"
            )
        ]

        plan = build_delivery_plan(
            pairs,
            recipients
        )

        self.assertFalse(plan.is_ready)
        self.assertTrue(
            any(
                "Destinatário duplicado" in error
                for error in plan.errors
            )
        )

    def test_invalid_email_and_subject_block_delivery(self):
        pairs = [self.create_pair("João")]

        recipients = [
            SellerRecipient(
                seller="João",
                email="email-incorreto",
                subject=""
            )
        ]

        plan = build_delivery_plan(
            pairs,
            recipients
        )

        self.assertFalse(plan.is_ready)
        self.assertEqual(plan.deliveries, ())
        self.assertIn(
            "E-mail inválido: João",
            plan.errors
        )
        self.assertIn(
            "Assunto vazio: João",
            plan.errors
        )


if __name__ == "__main__":
    unittest.main()