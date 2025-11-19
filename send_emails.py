
import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


GMAIL_ADDRESS = "xxx@gmail.com"  # <-- REPLACE WITH YOUR GMAIL ADDRESS
GMAIL_APP_PASSWORD = "xxx"  # <-- REPLACE WITH YOUR GMAIL APP PASSWORD


XLSX_FILE = "students.xlsx"
NAME_COLUMN = "name"
EMAIL_COLUMN = "email"
ID_COLUMN = "id"
ATTENDANCE_COLUMN = "attendence"

SUBJECT = "「FUN經濟-智慧新體驗」 出缺席通知信"


def create_email_body(name, id, attendance):
    """Creates a personalized email body."""
    body = f"""
    親愛的 {name} 學長姐您好，

    以下是您 xxx 的出缺席狀況，如有疑問，請於這週五下課前與我聯絡，謝謝您。

    學號: {id}。
    上課時間: 截至 x 日。
    缺席情況: {attendance} 次缺席。

    
    祝 順心如意！
    x 敬上
    2025 年 11 月 19 日
    """
    return body


def send_emails():
    """Reads recipients from an XLSX file and sends them emails."""
    try:
        df = pd.read_excel(XLSX_FILE)
    except FileNotFoundError:
        print(f"Error: The file '{XLSX_FILE}' was not found.")
        return
    except Exception as e:
        print(f"Error reading the XLSX file: {e}")
        return

    if NAME_COLUMN not in df.columns or EMAIL_COLUMN not in df.columns:
        print(f"Error: The XLSX file must contain '{NAME_COLUMN}' and '{EMAIL_COLUMN}' columns.")
        return

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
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

        try:
            server.send_message(msg)
            print(f"Email sent to {name} <{recipient_email}>")
        except Exception as e:
            print(f"Failed to send email to {name} <{recipient_email}>: {e}")

    server.quit()
    print("All emails have been sent.")

if __name__ == "__main__":
    send_emails()
