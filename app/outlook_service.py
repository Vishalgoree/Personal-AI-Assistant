import requests
from app.outlook_auth import get_access_token

GRAPH_URL = "https://graph.microsoft.com/v1.0"


def get_latest_outlook_emails():

    print("\n===== OUTLOOK SERVICE STARTED =====")

    access_token = get_access_token()

    print("Access Token Received")

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    url = f"{GRAPH_URL}/me/messages?$top=5&$orderby=receivedDateTime desc"

    print("Request URL:", url)

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=30,
        )

        print("Status Code:", response.status_code)
        print("Response:")
        print(response.text)

        response.raise_for_status()

        emails = response.json().get("value", [])

        result = []

        for email in emails:
            result.append(
                {
                    "id": email["id"],
                    "from": email["from"]["emailAddress"]["address"],
                    "subject": email.get("subject", ""),
                    "received": email.get("receivedDateTime", ""),
                }
            )

        return result

    except Exception as e:

        print("ERROR:", e)

        return {
            "success": False,
            "error": str(e),
        }


def read_outlook_email(message_id):

    access_token = get_access_token()

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    response = requests.get(
        f"{GRAPH_URL}/me/messages/{message_id}",
        headers=headers,
        timeout=30,
    )

    response.raise_for_status()

    email = response.json()

    return {
        "from": email["from"]["emailAddress"]["address"],
        "subject": email.get("subject", ""),
        "body": email["body"]["content"],
    }


def send_outlook_email(to, subject, body):

    access_token = get_access_token()

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }

    payload = {
        "message": {
            "subject": subject,
            "body": {
                "contentType": "Text",
                "content": body,
            },
            "toRecipients": [
                {
                    "emailAddress": {
                        "address": to
                    }
                }
            ]
        }
    }

    response = requests.post(
        f"{GRAPH_URL}/me/sendMail",
        headers=headers,
        json=payload,
        timeout=30,
    )

    print("Send Status:", response.status_code)
    print(response.text)

    response.raise_for_status()

    return {
        "message": "Outlook Email Sent Successfully"
    }