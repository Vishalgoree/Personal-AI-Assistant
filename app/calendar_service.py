from datetime import datetime

from googleapiclient.discovery import build

from app.auth import authenticate


def get_upcoming_events():
    creds = authenticate()

    service = build(
        "calendar",
        "v3",
        credentials=creds,
    )

    now = datetime.utcnow().isoformat() + "Z"

    events_result = (
        service.events()
        .list(
            calendarId="primary",
            timeMin=now,
            maxResults=10,
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )

    events = events_result.get("items", [])

    if not events:
        return {
            "message": "No upcoming events."
        }

    data = []

    for event in events:
        start = event["start"].get(
            "dateTime",
            event["start"].get("date"),
        )

        end = event["end"].get(
            "dateTime",
            event["end"].get("date"),
        )

        data.append(
            {
                "id": event.get("id"),
                "title": event.get("summary", "No Title"),
                "start": start,
                "end": end,
                "link": event.get("htmlLink"),
            }
        )

    return data


def create_event(summary: str, start: str, end: str):
    creds = authenticate()

    service = build(
        "calendar",
        "v3",
        credentials=creds,
    )

    event = {
        "summary": summary,
        "start": {
            "dateTime": start,
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": end,
            "timeZone": "Asia/Kolkata",
        },
    }

    created_event = (
        service.events()
        .insert(
            calendarId="primary",
            body=event,
        )
        .execute()
    )

    return {
        "message": "Calendar event created successfully ✅",
        "event_id": created_event.get("id"),
        "event_link": created_event.get("htmlLink"),
    }


def delete_event(event_id: str):
    creds = authenticate()

    service = build(
        "calendar",
        "v3",
        credentials=creds,
    )

    service.events().delete(
        calendarId="primary",
        eventId=event_id,
    ).execute()

    return {
        "message": "Calendar event deleted successfully ✅"
    }