from fastapi import FastAPI

from backend.gmail_service import fetch_emails
from backend.ai_service import analyze_email
from backend.calendar_service import create_calendar_event
from backend.database import save_email_analysis

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Opportunity Guardian AI Backend Running"}

@app.get("/scan-emails")
def scan_emails():

    emails = fetch_emails()

    analyzed_results = []

    for email in emails:

        ai_result = analyze_email(
            email["subject"],
            email["snippet"]
        )

        save_email_analysis(
            subject=email["subject"],
            sender=email["sender"],
            category=ai_result["category"],
            urgency=ai_result["urgency"],
            deadline=ai_result["deadline"]
        )

        if ai_result["deadline"] != "Not Found":

            create_calendar_event(
                title=email["subject"],
                deadline=ai_result["deadline"]
            )

        analyzed_results.append({
            "subject": email["subject"],
            "sender": email["sender"],
            "snippet": email["snippet"],
            "analysis": ai_result
        })

    return analyzed_results