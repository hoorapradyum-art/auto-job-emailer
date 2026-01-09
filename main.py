
import smtplib
import re
from email.message import EmailMessage

def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    return match.group(0) if match else None

def send_email(sender, password, receiver, resume_path):
    msg = EmailMessage()
    msg['Subject'] = 'Job Application'
    msg['From'] = sender
    msg['To'] = receiver
    msg.set_content('Hello Sir/Madam,\n\nPlease find my resume attached for the job application.\n\nRegards')

    with open(resume_path, 'rb') as f:
        msg.add_attachment(f.read(), maintype='application', subtype='pdf', filename='resume.pdf')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)

print("Auto Job Emailer MVP")
job_text = input("Paste Job Post Text: ")
email = extract_email(job_text)

if not email:
    print("No email found in job post.")
else:
    sender = input("Your Gmail: ")
    password = input("Gmail App Password: ")
    resume = input("Resume file path (PDF): ")
    send_email(sender, password, email, resume)
    print("Email sent successfully!")
