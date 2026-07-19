import base64
import re
from email.mime.text import MIMEText

from googleapiclient.discovery import build

from app.auth import authenticate


def get_latest_emails():
    creds = authenticate()

    service = build("gmail", "v1", credentials=creds)

    results = (
        service.users()
        .messages()
        .list(userId="me", maxResults=5)
        .execute()
    )

    messages = results.get("messages", [])

    if not messages:
        return {
            "message": "No emails found."
        }

    emails = []

    for message in messages:
        msg = (
            service.users()
            .messages()
            .get(
                userId="me",
                id=message["id"],
                format="full",
            )
            .execute()
        )

        subject = "No Subject"
        sender = "Unknown"
        date = ""

        headers = msg["payload"]["headers"]

        for header in headers:
            if header["name"] == "Subject":
                subject = header["value"]

            elif header["name"] == "From":
                sender = header["value"]

            elif header["name"] == "Date":
                date = header["value"]

        emails.append(
            {
                "id": message["id"],
                "from": sender,
                "subject": subject,
                "date": date,
            }
        )

    return emails


def read_email(message_id: str):
    creds = authenticate()

    service = build("gmail", "v1", credentials=creds)

    msg = (
        service.users()
        .messages()
        .get(
            userId="me",
            id=message_id,
            format="full",
        )
        .execute()
    )

    subject = "No Subject"
    sender = "Unknown"
    date = ""

    headers = msg["payload"]["headers"]

    for header in headers:
        if header["name"] == "Subject":
            subject = header["value"]

        elif header["name"] == "From":
            sender = header["value"]

        elif header["name"] == "Date":
            date = header["value"]

    body = ""

    payload = msg["payload"]

    if "parts" in payload:
        for part in payload["parts"]:
            if part.get("mimeType") == "text/plain":
                data = part["body"].get("data")
                if data:
                    body = base64.urlsafe_b64decode(data).decode(
                        "utf-8", errors="ignore"
                    )
                    break
    else:
        data = payload["body"].get("data")
        if data:
            body = base64.urlsafe_b64decode(data).decode(
                "utf-8", errors="ignore"
            )

    # Clean body
    body = body.replace("\r", "")
    body = re.sub(r"https?://\S+", "", body)
    body = re.sub(r"\s+", " ", body).strip()

    return {
        "from": sender,
        "subject": subject,
        "date": date,
        "body": body,
    }


def send_email(to: str, subject: str, body: str):
    creds = authenticate()

    service = build("gmail", "v1", credentials=creds)

    message = MIMEText(body)

    message["to"] = to
    message["subject"] = subject

    raw = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    sent_message = (
        service.users()
        .messages()
        .send(
            userId="me",
            body={
                "raw": raw
            }
        )
        .execute()
    )

    return {
        "message": "Email sent successfully ✅",
        "message_id": sent_message["id"]
    }