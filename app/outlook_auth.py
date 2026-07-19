import os
import msal
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("OUTLOOK_CLIENT_ID")
AUTHORITY = os.getenv("OUTLOOK_AUTHORITY")
SCOPES = os.getenv("OUTLOOK_SCOPES").split()

CACHE_FILE = "outlook_token_cache.bin"

cache = msal.SerializableTokenCache()

if os.path.exists(CACHE_FILE):
    cache.deserialize(open(CACHE_FILE, "r").read())

app = msal.PublicClientApplication(
    CLIENT_ID,
    authority=AUTHORITY,
    token_cache=cache,
)


def save_cache():
    if cache.has_state_changed:
        with open(CACHE_FILE, "w") as f:
            f.write(cache.serialize())


def get_access_token():

    print("\n========== Outlook Authentication ==========")

    accounts = app.get_accounts()

    print("Accounts Found:", accounts)

    # Try silent authentication first
    if accounts:
        result = app.acquire_token_silent(
            SCOPES,
            account=accounts[0],
        )

        if result and "access_token" in result:
            print("✅ Silent Login Successful")
            save_cache()
            return result["access_token"]

    print("Starting Device Login...")

    flow = app.initiate_device_flow(scopes=SCOPES)

    if "user_code" not in flow:
        raise Exception(flow)

    print("\n========================================")
    print("Open this URL:")
    print(flow["verification_uri"])
    print()
    print("Enter this code:")
    print(flow["user_code"])
    print("========================================\n")

    result = app.acquire_token_by_device_flow(flow)

    if "access_token" not in result:
        raise Exception(
            result.get(
                "error_description",
                "Authentication Failed",
            )
        )

    save_cache()

    print("✅ Authentication Successful")

    return result["access_token"]