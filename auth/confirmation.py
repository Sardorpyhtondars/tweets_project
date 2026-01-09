import smtplib
import random
from email.mime.text import MIMEText
from core.config import EMAIL_USER, EMAIL_PASS

def send_verification_code(to_email):
    code = random.randint(000000, 999999)

    msg = MIMEText(f" Your verification code: {code}")
    msg["Subject"] = "Verification Code"
    msg["From"] = EMAIL_USER
    msg["To"] = to_email

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)

    return code