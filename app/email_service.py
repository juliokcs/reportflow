import os
import smtplib
from email.message import EmailMessage
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()

email_user = os.getenv("EMAIL_USER")
email_password = os.getenv("EMAIL_PASSWORD")


def normalize_file_paths(file_paths):
    if isinstance(file_paths, (str, Path)):
        return [Path(file_paths)]

    return [Path(file_path) for file_path in file_paths]


def build_email(file_paths, recipient, subject, body):
    message = EmailMessage()

    message["Subject"] = subject
    message["From"] = email_user
    message["To"] = recipient

    message.set_content(body)

    for file_path in normalize_file_paths(file_paths):
        with file_path.open("rb") as file:
            file_data = file.read()

        message.add_attachment(
            file_data,
            maintype="application",
            subtype="pdf",
            filename=file_path.name
        )

    return message


def send_email(file_paths, recipient, subject, body):
    message = build_email(
        file_paths,
        recipient,
        subject,
        body
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(email_user, email_password)
        smtp.send_message(message)

    print("E-mail enviado com sucesso!")