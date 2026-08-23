import unittest
from unittest.mock import patch

from app.report_service import send_report


class ReportServiceTests(unittest.TestCase):
    @patch("app.report_service.send_email")
    @patch("app.report_service.record_history")
    def test_missing_files_does_not_send_email(
        self,
        mock_record_history,
        mock_send_email
    ):

        report = {
            "id" : "missing-test",
            "name": "Relatório inexistente",
            "file": "arquivo-que-nao-existe.pdf",
            "frequency": "manual",
            "subject": "Teste",
            "message": "Teste"
        }

        result = send_report(report)

        self.assertFalse(result)

        mock_send_email.assert_not_called()

        mock_record_history.assert_called_once_with(
        "missing-test",
        "error",
        (
            "Arquivo PDF inválido ou não encontrado: "
            "arquivo-que-nao-existe.pdf"
        )
)

    @patch("app.report_service.is_pdf_file", return_value=True)
    @patch("app.report_service.send_email")
    @patch("app.report_service.record_history")
    def test_successful_send_records_success(
        self,
        mock_record_history,
        mock_send_email,
        mock_is_pdf_file
    ):
        report = {
            "id": "sales",
            "name": "Relatório de Vendas",
            "file": "vendas.pdf",
            "frequency": "daily",
            "subject": "Relatório de Vendas",
            "message": "Segue o relatório."
        }

        result = send_report(report)

        self.assertTrue(result)

        mock_is_pdf_file.assert_called_once()
        mock_send_email.assert_called_once()

        mock_record_history.assert_called_once_with(
            "sales",
            "success"
        )

    @patch("app.report_service.is_pdf_file", return_value=True)
    @patch(
        "app.report_service.send_email",
        side_effect=Exception("Servidor de e-mail indisponível")
    )
    @patch("app.report_service.record_history")
    def test_email_error_records_failure(
        self,
        mock_record_history,
        mock_send_email,
        mock_is_pdf_file
    ):
        report = {
            "id": "sales",
            "name": "Relatório de Vendas",
            "file": "vendas.pdf",
            "frequency": "daily",
            "subject": "Relatório de Vendas",
            "message": "Segue o relatório."
        }

        result = send_report(report)

        self.assertFalse(result)

        mock_is_pdf_file.assert_called_once()
        mock_send_email.assert_called_once()

        mock_record_history.assert_called_once_with(
            "sales",
            "error",
            "Servidor de e-mail indisponível"
        )

if __name__ == "__main__":
    unittest.main()