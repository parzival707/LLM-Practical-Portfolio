
from pathlib import Path
from datetime import datetime, timedelta, timezone

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

# ----------------------------------
# 1. GOOGLE CALENDAR CONNECTION
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent

CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "calendar_events_token.json"

LOCAL_TZ = timezone(timedelta(hours=5, minutes=30))

SCOPES = [
    "https://www.googleapis.com/auth/calendar.events"
]


def connect_calendar():
    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE),
            SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE),
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        TOKEN_FILE.write_text(
            creds.to_json(),
            encoding="utf-8"
        )

    return build("calendar", "v3", credentials=creds)


service = connect_calendar()

print("Google Calendar connected successfully!")


# ----------------------------------
# 2. TOOL: CHECK TODAY'S SCHEDULE
# ----------------------------------

@tool
def check_today_schedule() -> str:
    """Check today's events on the primary Google Calendar."""

    today = datetime.now(LOCAL_TZ).date()

    start = datetime.combine(
        today,
        datetime.min.time(),
        tzinfo=LOCAL_TZ
    )

    end = start + timedelta(days=1)

    response = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat(),
        timeMax=end.isoformat(),
        maxResults=100,
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = response.get("items", [])

    if not events:
        return "No events found on the primary calendar today."

    results = []

    for event in events:

        event_time = event["start"].get(
            "dateTime",
            event["start"].get("date")
        )

        results.append(
            f"{event.get('summary', 'Untitled')} - {event_time}"
        )

    return "\n".join(results)


# ----------------------------------
# 3. TOOL: CREATE CALENDAR EVENT
# ----------------------------------

@tool
def create_calendar_event(
    title: str,
    date: str,
    start_time: str,
    duration_minutes: int
) -> str:
    """Propose a Google Calendar event.
    Date must be YYYY-MM-DD.
    Start time must be HH:MM in 24-hour format.
    An explicit human confirmation is required before creation.
    """

    if not title.strip():
        return "Error: Event title cannot be empty."

    try:
        start = datetime.strptime(
            f"{date} {start_time}",
            "%Y-%m-%d %H:%M"
        ).replace(tzinfo=LOCAL_TZ)

        duration = int(duration_minutes)

        if duration <= 0 or duration > 1440:
            return "Error: Duration must be 1 to 1440 minutes."

        end = start + timedelta(minutes=duration)

    except (ValueError, TypeError) as error:
        return f"Invalid event details: {error}"

    if start < datetime.now(LOCAL_TZ):
        return "Error: Cannot schedule an event in the past."

    print("\nPROPOSED CALENDAR EVENT")
    print("-" * 40)

    print("Title:", title)
    print("Start:", start.strftime("%d %B %Y, %I:%M %p"))
    print("End:", end.strftime("%d %B %Y, %I:%M %p"))

    # Check for overlapping events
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
    else:
        print("\nNo overlapping events found on the primary calendar.")

    # Mandatory human approval
    approval = input(
        "\nType YES to create this event: "
    ).strip()

    if approval != "YES":
        return "Event creation cancelled by the user."

    event_body = {
        "summary": title,
        "start": {
            "dateTime": start.isoformat(),
            "timeZone": "Asia/Colombo"
        },
        "end": {
            "dateTime": end.isoformat(),
            "timeZone": "Asia/Colombo"
        }
    }

    created = service.events().insert(
        calendarId="primary",
        body=event_body
    ).execute()

    return (
        "Event successfully created. "
        f"Title: {created.get('summary')}. "
        f"Link: {created.get('htmlLink', 'Not available')}"
    )


# ----------------------------------
# 4. INITIALIZE LLAMA 3.2
# ----------------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

tools = [
    check_today_schedule,
    create_calendar_event
]

tool_map = {t.name: t for t in tools}

agent = llm.bind_tools(tools)


# ----------------------------------
# 5. AGENT EXECUTION LOOP
# ----------------------------------

messages = [
    SystemMessage(
        content=(
            "You are a Google Calendar AI assistant. "
            "Use check_today_schedule to answer questions "
            "about today's events. "
            "Use create_calendar_event to propose events. "
            "The tool itself requires explicit human approval. "
            "Never claim an event was created unless the tool "
            "confirms successful creation. "
            "For missing event details, ask the user. "
            "All times use Asia/Colombo (UTC+05:30). "
            f"Current local date and time: "
            f"{datetime.now(LOCAL_TZ).isoformat()}."
        )
    )
]

print("\nAI Calendar Agent is ready!")
print("Type 'exit' to quit.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        break

    if not user_input:
        continue

    messages.append(HumanMessage(content=user_input))

    for _ in range(5):

        response = agent.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            print("\nAI:", response.content)
            break

        for call in response.tool_calls:

            tool_name = call["name"]

            print("\nUsing tool:", tool_name)

            if tool_name in tool_map:
                try:
                    result = tool_map[tool_name].invoke(
                        call["args"]
                    )
                except Exception as error:
                    result = f"Tool error: {error}"
            else:
                result = "Unknown tool requested."

            print("Tool Result:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=call["id"]
                )
            )

    else:
        print("AI: Maximum tool-call rounds reached.")
