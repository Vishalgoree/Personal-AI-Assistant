from fastapi import FastAPI

from app.auth import authenticate
from app.agent import run_agent
from app.gmail_service import (
    get_latest_emails,
    read_email,
    send_email,
)
from app.calendar_service import (
    get_upcoming_events,
    create_event,
)
from app.schemas import (
    PromptRequest,
    CalendarEventRequest,
)

app = FastAPI(
    title="Personal AI Assistant",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Personal AI Assistant is running 🚀"
    }


@app.get("/login")
def login():
    authenticate()
    return {
        "message": "Google Authentication Successful"
    }


# ---------------- AI ----------------

@app.post("/assistant")
def assistant(request: PromptRequest):

    result = run_agent(request.prompt)

    print("\nReturned Data:")
    print(result)
    print(type(result))

    return result


# ---------------- Gmail ----------------

@app.get("/gmail/latest")
def gmail_latest():
    return get_latest_emails()


@app.get("/gmail/read/{message_id}")
def gmail_read(message_id: str):
    return read_email(message_id)


# Optional Gmail Send API
@app.post("/gmail/send")
def gmail_send(request):
    return send_email(
        request.to,
        request.subject,
        request.body,
    )


# ---------------- Calendar ----------------

@app.get("/calendar/events")
def calendar_events():
    return get_upcoming_events()


@app.post("/calendar/create")
def calendar_create(request: CalendarEventRequest):
    return create_event(
        request.summary,
        request.start,
        request.end,
    )