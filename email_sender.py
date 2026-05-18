import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def send_email(to: str, subject: str, html_body: str) -> None:
    gmail_address = os.environ["GMAIL_ADDRESS"]
    app_password = "".join(c for c in os.environ["GMAIL_APP_PASSWORD"] if c.isascii()).replace(" ", "")

    message = MIMEMultipart("alternative")
    message["to"] = to
    message["from"] = gmail_address
    message["subject"] = subject
    message.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(gmail_address, app_password)
        server.sendmail(gmail_address, to, message.as_string())

    print(f"Email sent to {to}")
