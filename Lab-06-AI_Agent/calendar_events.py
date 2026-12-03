
from pathlib import Path
from datetime import datetime, timedelta, timezone, time

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Project configuration
BASE_DIR = Path(__file__).resolve().parent
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "calendar_events_token.json"

# Sri Lanka time zone (UTC +05:30)
LOCAL_TZ = timezone(timedelta(hours=5, minutes=30))
TIMEZONE_NAME = "Asia/Colombo"

# Permission to view and create calendar events
SCOPES = [
    "https://www.googleapis.com/auth/calendar.events"
]


# 1. Connect to Google Calendar
def connect_calendar():
    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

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


# 2. Check today's schedule
def check_today_schedule(service):
    today = datetime.now(LOCAL_TZ).date()

    start = datetime.combine(
        today, time.min, tzinfo=LOCAL_TZ
    )
    end = start + timedelta(days=1)

    result = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat(),
        timeMax=end.isoformat(),
        maxResults=100,
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = result.get("items", [])

    print("\nTODAY'S CALENDAR SCHEDULE")
    print("=" * 40)

    if not events:
        print("No events found for today.")

    for event in events:
        event_start = event["start"].get(
            "dateTime", event["start"].get("date")
        )

        print("Event:", event.get("summary", "Untitled"))
        print("Start:", event_start)
        print("-" * 40)


# 3. Create event only after user approval
def create_calendar_event(service):
    print("\nCREATE A CALENDAR EVENT")

    title = input("Event title: ").strip()
    event_date = input("Date (YYYY-MM-DD): ").strip()
    start_time = input("Start time (HH:MM): ").strip()
    duration = int(input("Duration in minutes: "))

    if not title or duration <= 0:
        print("Invalid event title or duration.")
        return

    start = datetime.strptime(
        f"{event_date} {start_time}",
        "%Y-%m-%d %H:%M"
    ).replace(tzinfo=LOCAL_TZ)

    end = start + timedelta(minutes=duration)

    print("\nEVENT DETAILS")
    print("Title:", title)
    print("Start:", start.strftime("%d %B %Y, %I:%M %p"))
    print("End:", end.strftime("%d %B %Y, %I:%M %p"))

    # Check for potentially overlapping events
    existing = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat(),
        timeMax=end.isoformat(),
        singleEvents=True,
        maxResults=100
    ).execute().get("items", [])

    if existing:
        print("\nPotential overlapping events:")
        for event in existing:
            print("-", event.get("summary", "Untitled"))

    # Require explicit approval
    approval = input(
        "\nType YES to create this Google Calendar event: "
    ).strip()

    if approval != "YES":
        print("Event creation cancelled.")
        return

    event_body = {
        "summary": title,
        "start": {
            "dateTime": start.isoformat(),
            "timeZone": TIMEZONE_NAME
        },
        "end": {
            "dateTime": end.isoformat(),
            "timeZone": TIMEZONE_NAME
        }
    }

    event = service.events().insert(
        calendarId="primary",
        body=event_body
    ).execute()

    print("\nEvent created successfully!")
    print("Event:", event.get("summary"))
    print("Google Calendar link:", event.get("htmlLink"))


# 4. Run application
print("Connecting to Google Calendar...")

service = connect_calendar()

print("Google Calendar connected successfully!")

check_today_schedule(service)

create_calendar_event(service)
