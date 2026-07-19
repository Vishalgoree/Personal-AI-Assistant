from pydantic import BaseModel, EmailStr


class PromptRequest(BaseModel):
    prompt: str


class EmailRequest(BaseModel):
    to: EmailStr
    subject: str
    body: str


class CalendarEventRequest(BaseModel):
    summary: str
    start: str
    end: str