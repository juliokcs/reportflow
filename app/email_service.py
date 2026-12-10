import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

email_user = os.getenv("EMAIL_USER")
email_password = os.getenv("EMAIL_PASSWORD")
smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
smtp_port = int(os.getenv("SMTP_PORT", "587"))


def send_email(file_path, recipient, subject, body):
    message = EmailMessage()

    message["Subject"] = subject
    message["From"] = email_user
    message["To"] = recipient

    message.set_content(body)

    with open(file_path, "rb") as file:
        file_data = file.read()

    message.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename=file_path.name
    )

    with smtplib.SMTP(smtp_host, smtp_port) as smtp:
        smtp.starttls()
        smtp.login(email_user, email_password)
        smtp.send_message(message)

    print("E-mail enviado com sucesso!")