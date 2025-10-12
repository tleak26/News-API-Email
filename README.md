# API Email News Digest

A Python project that fetches the latest news articles from a topic of your choice using the **NewsAPI** and sends them via email automatically.  
You can customize the topic and the recipient, making it a simple **daily news digest** tool.

---

## Features

- Fetches the latest news for a specified topic using the [NewsAPI](https://newsapi.org/).
- Sends the top 20 articles via email.
- Supports Gmail (SMTP) for sending emails.
- Automatically builds the date range for the last 7 days.
- Handles API errors gracefully.

---

## Project Structure

.
├── main.py # Main script to fetch news and send email
├── send_email.py # Handles sending emails securely via SMTP
├── README.md

---

## Requirements

- Python 3.7+
- [requests](https://pypi.org/project/requests/)
- Access to a Gmail account for sending emails

Install dependencies with:

```bash
pip install requests

Setup

Get NewsAPI key
Sign up at https://newsapi.org/ and get your API key.

Set up email credentials as environment variables
On Windows (PowerShell):
setx EMAIL_USER "your_email@gmail.com"
setx EMAIL_PASS "your_email_password"
setx EMAIL_RECEIVER "recipient_email@gmail.com"

On macOS/Linux:
export EMAIL_USER="your_email@gmail.com"
export EMAIL_PASS="your_email_password"
export EMAIL_RECEIVER="recipient_email@gmail.com"

Note: EMAIL_RECEIVER defaults to EMAIL_USER if not provided.

Update the topic and API key in main.py:
topic = "apple"  # Your desired topic
api_key = "YOUR_NEWSAPI_KEY"

Usage

Run the script:
python main.py

The script will fetch the top 20 most popular articles from the last 7 days for the specified topic.
The email will be sent automatically to the configured receiver.
Sample email content includes:
Article title
Short description
URL to the full article

How It Works

Fetch News: main.py uses the NewsAPI everything endpoint to get articles for a topic.
Build Email: Collects titles, descriptions, and URLs for the top 20 articles.
Send Email: send_email.py logs into the Gmail SMTP server using SSL and sends the email.
