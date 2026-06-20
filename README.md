# 🛡️ Opportunity Guardian AI

## Overview

Opportunity Guardian AI is an intelligent email analysis and opportunity detection platform designed to help students and professionals avoid missing important opportunities hidden within crowded inboxes.

The system integrates with Gmail, scans incoming emails, identifies relevant opportunities such as internships, hackathons, certifications, webinars, and interview invitations, and displays them through an interactive dashboard.

---

## Problem Statement

Students and professionals receive hundreds of emails every week. Important notifications such as:

* Internship opportunities
* Interview invitations
* Hackathon updates
* Webinar registrations
* Certifications
* Scholarship announcements

often get buried among promotional and less relevant emails.

This can lead to missed deadlines, lost opportunities, and reduced productivity.

---

## Solution

Opportunity Guardian AI automatically:

* Connects to Gmail securely
* Retrieves inbox emails
* Analyzes email content
* Detects important opportunities
* Classifies emails into categories
* Highlights high-priority emails
* Provides an AI assistant-style dashboard

---

## Features

### 📧 Email Retrieval

* Gmail API integration
* Secure OAuth authentication
* Real-time inbox scanning

### 🤖 Opportunity Detection

* Internship detection
* Hackathon identification
* Opportunity classification
* Important email prioritization

### 📊 Dashboard

* Streamlit-based user interface
* Opportunity overview
* Email categorization
* AI assistant interaction

### 🚨 Important Opportunity Tracking

* Highlights high-priority emails
* Reduces information overload
* Improves opportunity visibility

---

## System Architecture

Gmail API
↓
FastAPI Backend
↓
Email Classification Engine
↓
Streamlit Dashboard
↓
User Interface

---

## Technology Stack

### Backend

* Python
* FastAPI

### Frontend

* Streamlit

### APIs & Services

* Gmail API
* Google OAuth 2.0

### Database

* SQLite

### Development Tools

* GitHub
* VS Code

---

## Project Structure

Opportunity-Guardian-AI/

├── backend/

│ ├── main.py

│ ├── gmail_service.py

│ ├── ai_service.py

│ └── auth_setup.py

│

├── frontend/

│ └── app.py

│

├── credentials/

│ (Not included in repository)

│

├── requirements.txt

├── README.md

└── .gitignore

---

## How to Run

### Clone Repository

```bash
git clone <repository-url>
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start Backend

```bash
uvicorn backend.main:app --reload
```

### Start Frontend

```bash
python -m streamlit run frontend/app.py
```

---

## Future Improvements

* AI-powered email summarization
* Deadline extraction
* Google Calendar integration
* Smart reminders
* Personalized recommendations
* Spam and phishing detection
* Multi-platform email support
* Mobile application

---

## Team

Developed as part of Bharat Academix CodeQuest 2026.

---

## License

This project is developed for educational and hackathon purposes.
