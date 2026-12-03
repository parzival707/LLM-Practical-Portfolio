
from pathlib import Path
from datetime import datetime, timezone

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Project paths
BASE_DIR = Path(__file__).resolve().parent
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"

# Read-only permission for now
SCOPES = [
    "https://www.googleapis.com/auth/calendar.readonly"
]


def connect_calendar():
    creds = None

    # Load previous login if available
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

    # Authenticate if necessary
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )
            creds = flow.run_local_server(port=0)

        TOKEN_FILE.write_text(
            creds.to_json(),
            encoding="utf-8"
        )

    return build("calendar", "v3", credentials=creds)


# Connect to Google Calendar
print("Connecting to Google Calendar...")

service = connect_calendar()

print("Google Calendar connected successfully!")

# Get upcoming events
now = datetime.now(timezone.utc).isoformat()

result = service.events().list(
    calendarId="primary",
    timeMin=now,
    maxResults=10,
    singleEvents=True,
    orderBy="startTime"
).execute()

events = result.get("items", [])

print("\nUPCOMING CALENDAR EVENTS")

if not events:
    print("No upcoming events found.")

else:
    for event in events:
        start = event["start"].get(
            "dateTime",
            event["start"].get("date")
        )

        print("Event:", event.get("summary", "Untitled"))
        print("Start:", start)
        print("-" * 40)
