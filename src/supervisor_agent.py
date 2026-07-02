import os
from dotenv import load_dotenv
from llm import get_main_llm
import smtplib
from email.mime.text import MIMEText

load_dotenv()
llm = get_main_llm()

EMAIL_ADDRESS = os.getenv("SENDER_EMAIL")
EMAIL_PASSWORD = os.getenv("SENDER_PASSWORD")
EMAIL_RECIEVER=os.getenv("SUPERVISOR_EMAIL")


# -----------------------------
# 1. Generate email content (LLM)
# -----------------------------
def generate_supervisor_email(report):

    prompt = f"""
You are an insurance operations manager.

You are writing an escalation email to a supervisor.

Write a professional email including:

1. Short summary of situation
2. Key issues ranked by importance
3. Severity explanation
4. Recommended actions

DATA:
{report}

Rules:
- Be formal
- Be concise
- Focus on HIGH severity issues

the sender is Ahmed Jaouahdou and the reciever is Mr Manager
"""

    email_body = llm.invoke(prompt).content

    return email_body


# -----------------------------
# 2. Send email (REAL ACTION)
# -----------------------------
def send_email(subject: str, body: str):

    sender_email = EMAIL_ADDRESS
    sender_password = EMAIL_PASSWORD
    to_email=EMAIL_RECIEVER

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = to_email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)

        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()

        return True

    except Exception as e:
        print("Email sending failed:", e)
        return False


# -----------------------------
# 3. Full pipeline (LLM + send)
# -----------------------------
def escalate_to_supervisor(report):

    email_content = generate_supervisor_email(report)

    subject = " Insurance Complaint Alert - Daily Report"

    success = send_email(
        subject=subject,
        body=email_content,
    )

    return {
        "sent": success,
        "content": email_content
    }