import json
from groq import Groq
from app.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """
You are a Personal AI Assistant.

Your ONLY job is to select one tool.

Available tools:

1. latest_emails
2. read_latest_email
3. send_email
4. outlook_latest_emails
5. outlook_read_latest_email
6. outlook_send_email
7. upcoming_events
8. create_event
9. chat

Return ONLY valid JSON.

Examples:

User: Show my latest Gmail emails
{"tool":"latest_emails"}

User: Read my latest Gmail email
{"tool":"read_latest_email"}

User: Send Gmail email to abc@gmail.com saying Hello
{"tool":"send_email","to":"abc@gmail.com","subject":"Message from Personal AI Assistant","body":"Hello"}

User: Show my latest Outlook emails
{"tool":"outlook_latest_emails"}

User: Read my latest Outlook email
{"tool":"outlook_read_latest_email"}

User: Send Outlook email to abc@example.com saying Hello
{"tool":"outlook_send_email","to":"abc@example.com","subject":"Message from Personal AI Assistant","body":"Hello"}

User: Show upcoming calendar events
{"tool":"upcoming_events"}

User: Create meeting tomorrow
{"tool":"create_event","summary":"Meeting"}

User: What is RAG?
{"tool":"chat"}
"""

conversation = [
    {
        "role": "system",
        "content": (
            "You are a helpful Personal AI Assistant. "
            "Remember previous conversation and answer clearly."
        ),
    }
]


def ask_ai(prompt: str):
    conversation.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation,
        temperature=0.3,
    )

    answer = response.choices[0].message.content

    conversation.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )

    return answer


def choose_tool(prompt: str):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0,
    )

    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()

    print("\nGroq Output:")
    print(text)

    try:
        tool = json.loads(text)

        # Normalize Outlook tool names
        mapping = {
            "latest_outlook_emails": "outlook_latest_emails",
            "read_latest_outlook_email": "outlook_read_latest_email",
            "send_outlook_email": "outlook_send_email",
        }

        if tool.get("tool") in mapping:
            tool["tool"] = mapping[tool["tool"]]

        return tool

    except Exception as e:
        print("Tool Selection Error:", e)
        print(text)
        return {"tool": "chat"}