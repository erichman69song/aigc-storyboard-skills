import smtplib
import argparse
import os
import sys
from email.message import EmailMessage

def main():
    parser = argparse.ArgumentParser(description="Send an email via SMTP")
    parser.add_argument("--to", required=True, help="Recipient email address")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--body", required=True, help="Email body text")
    parser.add_argument("--html", action="store_true", help="Send body as HTML")
    args = parser.parse_args()

    smtp_server = os.environ.get("SMTP_SERVER", "smtp.qq.com")
    smtp_port = int(os.environ.get("SMTP_PORT", "465"))
    smtp_user = os.environ.get("SMTP_USER")
    smtp_pass = os.environ.get("SMTP_PASS")
    sender = os.environ.get("SMTP_SENDER", smtp_user)

    if not smtp_user or not smtp_pass:
        print("Error: SMTP_USER and SMTP_PASS environment variables must be set.", file=sys.stderr)
        sys.exit(1)

    msg = EmailMessage()
    if args.html:
        msg.set_content(args.body, subtype="html")
    else:
        msg.set_content(args.body)

    msg['Subject'] = args.subject
    msg['From'] = sender
    msg['To'] = args.to

    try:
        if smtp_port == 465:
            server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        else:
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
        
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)
        server.quit()
        print(f"Email successfully sent to {args.to}")
    except Exception as e:
        print(f"Failed to send email: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
