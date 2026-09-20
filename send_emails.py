
import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os


def load_dotenv(path=".env"):
    """Minimal .env loader so no extra dependency is needed."""
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, value = line.partition("=")
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_dotenv()

GMAIL_ADDRESS = os.environ.get("GMAIL_ADDRESS", "")
GMAIL_APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD", "")


DATA_FILE = "1151cp1.csv"
NAME_COLUMN = "name"
EMAIL_COLUMN = "mail"
ID_COLUMN = "id"
ATTENDANCE_COLUMN = "attendance"

SUBJECT = "1151cp1 - Instruction of Onboarding AGY"
ATTACHMENTS = ["agy.pdf"]
COPY_FILE = "professor.csv"


def load_copy_addresses(path=COPY_FILE):
    """Reads the Bcc recipient list from a CSV with a 'mail' column."""
    if not os.path.isfile(path):
        print(f"Warning: '{path}' not found, no copy will be sent.")
        return []
    try:
        df = pd.read_csv(path)
    except Exception as e:
        print(f"Warning: could not read '{path}' ({e}), no copy will be sent.")
        return []
    if EMAIL_COLUMN not in df.columns:
        print(f"Warning: '{path}' has no '{EMAIL_COLUMN}' column, no copy will be sent.")
        return []
    return [str(a).strip() for a in df[EMAIL_COLUMN].dropna() if str(a).strip()]


def attach_files(msg):
    """Attaches every file in ATTACHMENTS to the message."""
    for path in ATTACHMENTS:
        if not os.path.isfile(path):
            print(f"Warning: attachment '{path}' not found, skipping.")
            continue
        with open(path, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header(
            "Content-Disposition",
            "attachment",
            filename=os.path.basename(path),
        )
        msg.attach(part)


def create_email_body(name, id, attendance):
    """Creates a personalized email body."""
    return "\n".join([
        "各位 cp1 的同學你們好：",
        "",
        "本週助教課將帶大家安裝與使用 Antigravity（AGY）、設定 C 開發環境，",
        "並說明如何善用 AI 工具。",
        "",
        "為了讓課程順利進行，請在上課前先完成以下兩件事：",
        "",
        "  1.  申請 Gemini Pro 帳號。", 
        "  2. 安裝 Antigravity -> 請先下載 IDE 版本。",
        "",
        "詳細的步驟可以參考附件 agy.pdf。",
        "",
        "若安裝過程遇到問題，歡迎在課堂上或來信詢問助教。",
        "",
        "TA 團隊敬上！",
        "2026 年 9 月 20 日",
        "",
    ])


def send_copy(server):
    """Sends a single Bcc copy of the notice to the addresses in COPY_FILE."""
    copy_addresses = load_copy_addresses()
    if not copy_addresses:
        return

    msg = MIMEMultipart()
    msg["From"] = GMAIL_ADDRESS
    msg["To"] = GMAIL_ADDRESS
    msg["Bcc"] = ", ".join(copy_addresses)
    msg["Subject"] = SUBJECT

    msg.attach(MIMEText(create_email_body("", "", ""), "plain"))
    attach_files(msg)

    try:
        server.send_message(msg)
        print(f"Copy sent to {', '.join(copy_addresses)}")
    except Exception as e:
        print(f"Failed to send copy: {e}")


def send_emails():
    """Reads recipients from a data file and sends them emails."""
    if not GMAIL_ADDRESS or not GMAIL_APP_PASSWORD:
        print("Error: GMAIL_ADDRESS / GMAIL_APP_PASSWORD are not set.")
        print("Copy .env.example to .env and fill in your Gmail address and app password,")
        print("or export them as environment variables before running.")
        return

    try:
        if DATA_FILE.endswith(".csv"):
            df = pd.read_csv(DATA_FILE)
        else:
            df = pd.read_excel(DATA_FILE)
    except FileNotFoundError:
        print(f"Error: The file '{DATA_FILE}' was not found.")
        return
    except Exception as e:
        print(f"Error reading the data file: {e}")
        return

    if NAME_COLUMN not in df.columns or EMAIL_COLUMN not in df.columns:
        print(f"Error: The file must contain '{NAME_COLUMN}' and '{EMAIL_COLUMN}' columns.")
        return

    try:
        # 587 為何有 Error connecting to Gmail: [Errno 60] Operation timed out
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
        print("Logged in to Gmail successfully.")
    except smtplib.SMTPAuthenticationError:
        print("Gmail login failed. Please check your email address and app password.")
        print("Note: You need to generate an 'App Password' for this script.")
        print("Go to your Google Account -> Security -> 2-Step Verification -> App passwords.")
        return
    except Exception as e:
        print(f"Error connecting to Gmail: {e}")
        return

    for index, row in df.iterrows():
        name = row[NAME_COLUMN]
        recipient_email = row[EMAIL_COLUMN]
        id = row.get(ID_COLUMN, "N/A")
        attendance_raw = row.get(ATTENDANCE_COLUMN, "N/A")
        if name == "林時羽":
            continue
        if isinstance(attendance_raw, (int, float)):
            attendance = int(attendance_raw)
        else:
            attendance = attendance_raw

        msg = MIMEMultipart()
        msg["From"] = GMAIL_ADDRESS
        msg["To"] = recipient_email
        msg["Subject"] = SUBJECT

        body = create_email_body(name, id, attendance)
        msg.attach(MIMEText(body, "plain"))
        attach_files(msg)

        try:
            server.send_message(msg)
            print(f"Email sent to {name} <{recipient_email}>")
        except Exception as e:
            print(f"Failed to send email to {name} <{recipient_email}>: {e}")

    send_copy(server)

    server.quit()
    print("All emails have been sent.")

if __name__ == "__main__":
    send_emails()
