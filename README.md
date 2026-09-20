# Batch Email Sender

Reads recipients from a CSV file and sends each of them a personalized email through Gmail.

## Usage

### 1. Install dependencies

```bash
pip install pandas
```

### 2. Configure your Gmail account

Put your credentials in `.env` — **never** hardcode them in the source (`.env` is git-ignored):

```bash
cp .env.example .env
```

Then edit `.env`:

```
GMAIL_ADDRESS=xxx@gmail.com
GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
```

Environment variables work too, and take priority over `.env`:

```bash
export GMAIL_ADDRESS="xxx@gmail.com"
export GMAIL_APP_PASSWORD="xxxx xxxx xxxx xxxx"
```

#### How to generate an app password

1. Open [Google App Passwords](https://myaccount.google.com/apppasswords).
2. Copy the 16-character password it gives you.

### 3. Prepare your data (CSV)

Point `DATA_FILE` in `send_emails.py` at your CSV. It needs these columns:

| Column | Description |
| --- | --- |
| `name` | Recipient name |
| `mail` | Recipient email address |
| `id` | Student ID |
| `attendance` | Number of absences |

Example:

```csv
name,id,mail,attendance
Alice Chen,110703066,alice@example.com,0
Bob Lin,110703067,bob@example.com,1
```

Optionally, create `professor.csv` with a `mail` column to Bcc a copy to instructors after the batch:

```csv
mail
instructor@example.com
```

### 4. Run

```bash
python send_emails.py
```

### 5. Customize

Edit `create_email_body()` and `SUBJECT` in `send_emails.py` to write your own email. For inquiries, contact kidflash7011@gmail.com.
