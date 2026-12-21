
import base64
import re
import html

from html.parser import HTMLParser
from email.mime.text import MIMEText
from email.utils import parseaddr
from email.header import decode_header, make_header

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = [
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/gmail.send"
]


# Gmail connection
def get_gmail_service():

    flow = InstalledAppFlow.from_client_secrets_file(
        "credentials.json",
        SCOPES
    )

    creds = flow.run_local_server(
        host="127.0.0.1",
        port=0
    )

    service = build(
        "gmail",
        "v1",
        credentials=creds
    )

    return service


# HTML email content cleaner
class EmailHTMLParser(HTMLParser):

    def __init__(self):
        super().__init__()
        self.text = []
        self.skip = False

    def handle_starttag(self, tag, attrs):
        if tag in ["script", "style"]:
            self.skip = True

        if tag in ["p", "div", "br", "li"]:
            self.text.append("\n")

    def handle_endtag(self, tag):
        if tag in ["script", "style"]:
            self.skip = False

        if tag in ["p", "div", "li"]:
            self.text.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)


def clean_html(content):

    parser = EmailHTMLParser()
    parser.feed(content)

    return html.unescape(
        "".join(parser.text)
    ).strip()


# Decode Gmail message body
def decode_body(data):

    if not data:
        return ""

    try:
        decoded = base64.urlsafe_b64decode(
            data + "=" * (-len(data) % 4)
        )

        return decoded.decode(
            "utf-8",
            errors="replace"
        )

    except Exception:
        return ""


# Extract text from nested email parts
def extract_email_body(payload):

    plain_text = []
    html_text = []

    def process_part(part):

        mime_type = part.get("mimeType", "")
        filename = part.get("filename", "")

        if filename:
            return

        body_data = part.get("body", {}).get("data", "")

        if body_data:

            content = decode_body(body_data)

            if mime_type == "text/plain":
                plain_text.append(content)

            elif mime_type == "text/html":
                html_text.append(content)

        for child in part.get("parts", []):
            process_part(child)

    process_part(payload)

    if plain_text:
        return "\n".join(plain_text).strip()

    if html_text:
        return clean_html("\n".join(html_text))

    return ""


# Decode email headers
def decode_header_value(value):

    try:
        return str(make_header(decode_header(value)))
    except Exception:
        return value or ""


# Get unread emails
def get_new_emails(service):

    results = service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        q="is:unread"
    ).execute()

    messages = results.get("messages", [])

    emails = []

    for message in messages[:5]:

        msg = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        headers = msg.get("payload", {}).get("headers", [])

        subject = ""
        sender = ""

        for header in headers:

            name = header.get("name", "").lower()
            value = header.get("value", "")

            if name == "subject":
                subject = decode_header_value(value)

            elif name == "from":
                sender = decode_header_value(value)

        body = extract_email_body(
            msg.get("payload", {})
        )

        emails.append({
            "id": msg.get("id", ""),
            "thread_id": msg.get("threadId", ""),
            "sender": sender,
            "subject": subject,
            "body": body
        })

    return emails


# Send email
def send_email(service, to, subject, body):

    email_address = parseaddr(to)[1]

    if not email_address:
        raise ValueError("Invalid recipient email address.")

    if not body or not body.strip():
        raise ValueError("Email body cannot be empty.")

    message = MIMEText(
        body,
        "plain",
        "utf-8"
    )

    message["to"] = email_address
    message["subject"] = subject

    raw_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    service.users().messages().send(
        userId="me",
        body={"raw": raw_message}
    ).execute()

    return True


if __name__ == "__main__":

    service = get_gmail_service()

    emails = get_new_emails(service)

    for email_data in emails:

        print("From:", email_data["sender"])
        print("Subject:", email_data["subject"])
        print("Body:", email_data["body"])
        print("-" * 50)
