import unittest
from pathlib import Path
from unittest.mock import call, patch

from app.main import reports
from app.report_config import REPORTS


class MainTests(unittest.TestCase):
    @patch("app.main.is_pdf_file", return_value=True)
    def test_reports_returns_configured_report_status(
        self,
        mock_is_pdf_file
    ):
        result = reports()

        self.assertEqual(len(result), len(REPORTS))

        self.assertEqual(
            result[0],
            {
                "id": "sales",
                "name": "Relatório de Vendas",
                "file": "vendas.pdf",
                "available": True,
                "frequency": "daily",
                "day": None,
                "time": "18:00"
            }
        )

        mock_is_pdf_file.assert_has_calls(
            [
                call(Path("reports") / "vendas.pdf"),
                call(Path("reports") / "carga.pdf")
            ]
        )


if __name__ == "__main__":
    unittest.main()