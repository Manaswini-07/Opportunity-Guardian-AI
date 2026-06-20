import google.generativeai as genai
import json
import re
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-1.5-flash-latest")
def extract_deadline(text):

    patterns = [
        r"\d{1,2}/\d{1,2}/\d{4}",
        r"\d{1,2}-\d{1,2}-\d{4}"
    ]

    for pattern in patterns:

        match = re.search(pattern, text)

        if match:
            return match.group()

    return "Not Found"

def clean_json_response(text):

    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    return text.strip()

def analyze_email(subject, content):

    text = (subject + " " + content).lower()

    if any(word in text for word in ["interview", "interview invitation"]):
        return {
            "category": "Interview",
            "urgency": "High",
           "deadline": extract_deadline(text),
            "important": True
        }

    elif any(word in text for word in ["internship", "intern"]):
        return {
            "category": "Internship",
            "urgency": "High",
            "deadline": extract_deadline(text),
            "important": True
        }

    elif any(word in text for word in ["hackathon", "codequest"]):
        return {
            "category": "Hackathon",
            "urgency": "High",
            "deadline": extract_deadline(text),
            "important": True
        }

    elif any(word in text for word in ["webinar", "workshop"]):
        return {
            "category": "Webinar",
            "urgency": "Medium",
           "deadline": extract_deadline(text),
            "important": True
        }

    elif any(word in text for word in [
        "qualified",
        "shortlisted",
        "selected",
        "round 2",
        "congratulations"
    ]):
        return {
            "category": "Opportunity",
            "urgency": "High",
            "deadline": extract_deadline(text),
            "important": True
        }

    return {
        "category": "General",
        "urgency": "Low",
        "deadline": extract_deadline(text),
        "important": False
    }
   