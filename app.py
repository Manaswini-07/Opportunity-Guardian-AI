import streamlit as st
import requests

st.set_page_config(
    page_title="Opportunity Guardian AI",
    layout="wide"
)

# -----------------------------
# FETCH EMAILS
# -----------------------------

response = requests.get(
    "http://127.0.0.1:8000/scan-emails"
)

emails = response.json()

important_emails = [
    email for email in emails
    if email["analysis"]["important"]
]

jobs_count = len([
    email for email in emails
    if email["analysis"]["category"] == "Internship"
])

# -----------------------------
# HEADER
# -----------------------------

st.title("🛡️ Opportunity Guardian AI")

st.caption(
    "Never miss internships, interviews, hackathons, or deadlines again."
)

# -----------------------------
# METRICS
# -----------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Important Emails",
        len(important_emails)
    )

with col2:
    st.metric(
        "Total Emails",
        len(emails)
    )

with col3:
    st.metric(
        "Jobs",
        jobs_count
    )

# -----------------------------
# MAIN LAYOUT
# -----------------------------

left_col, right_col = st.columns([1, 3])

# -----------------------------
# LEFT SIDE
# -----------------------------

with left_col:

    st.subheader("📂 Categories")

    selected_category = st.radio(
      "Select Category",
      [
        "All",
        "Critical",
        "Jobs",
        "Hackathons",
        "Opportunities"
    ]
    )
# -----------------------------
# RIGHT SIDE
# -----------------------------

with right_col:

    st.subheader("💬 AI Assistant")

    question = st.selectbox(
        "Suggested Questions",
        [
            "Are there any important emails today?",
            "Do I have internship opportunities?",
            "Any hackathons?",
            "What should I focus on today?"
        ]
    )

    if st.button("Ask AI"):

        st.chat_message("user").write(question)

        if "focus" in question.lower():

            st.chat_message("assistant").write(
                """
Recommended Actions:

1. Review Wipro Internship Opportunity

2. Claim IBM SkillsBuild Credential

3. Monitor new opportunities

Overall Priority: Medium
                """
            )

        elif len(important_emails) > 0:

            answer = (
                f"Yes. I found "
                f"{len(important_emails)} important opportunities."
            )

            st.chat_message("assistant").write(answer)

            for email in important_emails:

                st.success(
                    f"📌 {email['subject']}"
                )

        else:

            st.chat_message("assistant").write(
                "No important opportunities found."
            )
st.divider()

st.caption(
    "Opportunity Guardian AI • Built for Bharat Academix CodeQuest 2026"
)
st.divider()

st.subheader("📬 All Emails")

for email in emails:

    with st.expander(email["subject"]):

        st.write(
            f"📧 Sender: {email['sender']}"
        )

        st.write(
            f"📂 Category: {email['analysis']['category']}"
        )

        st.write(
            f"⚡ Priority: {email['analysis']['urgency']}"
        )

        st.write(
            f"📝 Preview: {email['snippet']}"
        )