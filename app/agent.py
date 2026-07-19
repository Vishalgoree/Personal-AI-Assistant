from datetime import datetime, timedelta

from app.ai_agent import ask_ai, choose_tool

# Gmail
from app.gmail_service import (
    get_latest_emails,
    read_email,
    send_email,
)

# Google Calendar
from app.calendar_service import (
    get_upcoming_events,
    create_event,
)

# Outlook
from app.outlook_service import (
    get_latest_outlook_emails,
    read_outlook_email,
    send_outlook_email,
)


def run_agent(prompt: str):

    tool = choose_tool(prompt)
    print("Selected Tool:", tool)

    # ---------------- Gmail ----------------

    if tool["tool"] == "latest_emails":
        return get_latest_emails()

    if tool["tool"] == "read_latest_email":
        emails = get_latest_emails()

        if emails:
            return read_email(emails[0]["id"])

        return {"message": "No Gmail emails found."}

    if tool["tool"] == "send_email":
        return send_email(
            tool["to"],
            tool["subject"],
            tool["body"],
        )

    # ---------------- Outlook ----------------

    if tool["tool"] == "outlook_latest_emails":
        return get_latest_outlook_emails()

    if tool["tool"] == "outlook_read_latest_email":
        emails = get_latest_outlook_emails()

        if emails:
            return read_outlook_email(emails[0]["id"])

        return {"message": "No Outlook emails found."}

    if tool["tool"] == "outlook_send_email":
        return send_outlook_email(
            tool["to"],
            tool["subject"],
            tool["body"],
        )

    # ---------------- Calendar ----------------

    if tool["tool"] == "upcoming_events":
        return get_upcoming_events()

    if tool["tool"] == "create_event":

        start = (
            datetime.now() + timedelta(days=1)
        ).replace(
            hour=17,
            minute=0,
            second=0,
            microsecond=0,
        )

        end = start + timedelta(hours=1)

        return create_event(
            tool["summary"],
            start.isoformat(),
            end.isoformat(),
        )

    # ---------------- Chat ----------------

    return {
        "response": ask_ai(prompt)
    }