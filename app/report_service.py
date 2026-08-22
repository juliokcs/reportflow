import os
from pathlib import Path

from dotenv import load_dotenv

from app.database import record_history
from app.email_service import send_email
from app.report_config import REPORTS


load_dotenv()

recipient = os.getenv("TEST_RECIPIENT")


def send_report(report):
    file_path = Path("reports") / report["file"]

    if not file_path.exists():
        error_message = f'Arquivo não encontrado: {report["file"]}'

        print(error_message)

        record_history(
            report["id"],
            "error",
            error_message
        )

        return False

    print("Enviando:", report["name"])
    print("Frequência:", report["frequency"])

    try:
        send_email(
            file_path,
            recipient,
            report["subject"],
            report["message"]
        )

        record_history(
            report["id"],
            "success"
        )

        return True

    except Exception as error:
        print("Erro ao enviar:", error)

        record_history(
            report["id"],
            "error",
            str(error)
        )

        return False


def send_all_reports():
    for report in REPORTS:
        send_report(report)


if __name__ == "__main__":
    send_all_reports()