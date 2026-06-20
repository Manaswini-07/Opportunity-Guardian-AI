import sqlite3

conn = sqlite3.connect(
    'opportunity_guardian.db',
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS email_analysis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT,
    sender TEXT,
    category TEXT,
    urgency TEXT,
    deadline TEXT
)
""")

conn.commit()

def save_email_analysis(
    subject,
    sender,
    category,
    urgency,
    deadline
):

    cursor.execute("""
    INSERT INTO email_analysis (
        subject,
        sender,
        category,
        urgency,
        deadline
    )
    VALUES (?, ?, ?, ?, ?)
    """, (
        subject,
        sender,
        category,
        urgency,
        deadline
    ))

    conn.commit()