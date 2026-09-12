import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.email_service import build_email


class EmailServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.temp_path = Path(self.temp_directory.name)

        self.sales_pdf = (
            self.temp_path / "Joao-31-08-2026-1.pdf"
        )
        self.clients_pdf = (
            self.temp_path / "Joao-31-08-2026-2.pdf"
        )

        self.sales_pdf.write_bytes(
            b"%PDF-1.7\nSales report"
        )

        self.clients_pdf.write_bytes(
            b"%PDF-1.7\nClients report"
        )

    def tearDown(self):
        self.temp_directory.cleanup()

    @patch(
        "app.email_service.email_user",
        "sender@example.com"
    )
    def test_build_email_supports_two_attachments(self):
        message = build_email(
            [
                self.sales_pdf,
                self.clients_pdf
            ],
            "recipient@example.com",
            "Relatórios mensais",
            "Segue em anexo."
        )

        attachments = list(message.iter_attachments())

        self.assertEqual(
            message["Subject"],
            "Relatórios mensais"
        )
        self.assertEqual(
            message["From"],
            "sender@example.com"
        )
        self.assertEqual(
            message["To"],
            "recipient@example.com"
        )

        self.assertEqual(len(attachments), 2)

        self.assertEqual(
            attachments[0].get_filename(),
            "Joao-31-08-2026-1.pdf"
        )
        self.assertEqual(
            attachments[1].get_filename(),
            "Joao-31-08-2026-2.pdf"
        )

    @patch(
        "app.email_service.email_user",
        "sender@example.com"
    )
    def test_build_email_keeps_single_file_compatibility(self):
        message = build_email(
            self.sales_pdf,
            "recipient@example.com",
            "Relatório mensal",
            "Segue em anexo."
        )

        attachments = list(message.iter_attachments())

        self.assertEqual(len(attachments), 1)
        self.assertEqual(
            attachments[0].get_filename(),
            "Joao-31-08-2026-1.pdf"
        )


if __name__ == "__main__":
    unittest.main()