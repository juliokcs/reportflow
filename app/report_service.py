import os
from pathlib import Path
from dotenv import load_dotenv

from report_config import REPORTS
from email_service import send_email

load_dotenv()

recipient = os.getenv("TEST_RECIPIENT")

for report in REPORTS:
    file_path = Path("reports") / report["file"]

    if file_path.exists():
        print("Enviando:", report["name"])
        print("Frequência:", report["frequency"])

        send_email(
            file_path,
            recipient,
            report["subject"],
            report["message"]
        )
    else:
        print("Arquivo não encontrado:", report["file"])