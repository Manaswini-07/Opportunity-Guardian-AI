from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly'
]

def fetch_emails():

    creds = Credentials.from_authorized_user_file(
        'credentials/token.json',
        SCOPES
    )

    service = build('gmail', 'v1', credentials=creds)

    results = service.users().messages().list(
        userId='me',
        maxResults=10,
        labelIds=['INBOX']
    ).execute()

    messages = results.get('messages', [])

    emails = []

    for msg in messages:

        message = service.users().messages().get(
            userId='me',
            id=msg['id']
        ).execute()

        headers = message['payload']['headers']

        subject = ""
        sender = ""

        for header in headers:

            if header['name'] == 'Subject':
                subject = header['value']

            if header['name'] == 'From':
                sender = header['value']

        snippet = message.get('snippet', '')

        emails.append({
            "subject": subject,
            "sender": sender,
            "snippet": snippet
        })

    return emails