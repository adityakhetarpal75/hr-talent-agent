from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from datetime import datetime, timedelta
import os

SCOPES = ['https://www.googleapis.com/auth/calendar']

def get_calendar_service():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
        creds = flow.run_local_server(port=8080, open_browser=True)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    return build('calendar', 'v3', credentials=creds)

def scheduler_agent(candidate_name: str, candidate_email: str) -> dict:
    service = get_calendar_service()

    interview_time = datetime.now() + timedelta(days=2)
    interview_time = interview_time.replace(hour=10, minute=0, second=0, microsecond=0)
    end_time = interview_time + timedelta(hours=1)

    event = {
    'summary': f'Interview - {candidate_name}',
    'description': 'Technical interview scheduled by HR Agent',
    'start': {
        'dateTime': interview_time.isoformat(),
        'timeZone': 'America/Los_Angeles',
    },
    'end': {
        'dateTime': end_time.isoformat(),
        'timeZone': 'America/Los_Angeles',
    },
    'attendees': [
        {'email': candidate_email}
    ],
    'conferenceData': {
        'createRequest': {
            'requestId': f'hr-agent-{candidate_name.replace(" ", "-")}',
            'conferenceSolutionKey': {'type': 'hangoutsMeet'}
        }
    }
}

    created_event = service.events().insert(
    calendarId='primary',
    body=event,
    sendUpdates='all',
    conferenceDataVersion=1
    ).execute()

    return {
        'event_id': created_event['id'],
        'interview_time': interview_time.strftime('%B %d, %Y at %I:%M %p'),
        'meet_link': created_event.get('hangoutLink', 'No Meet link')
    }