import os
import requests
from datetime import datetime, timedelta
from send_email import send_email

# ------------------------------
# Configuration
# ------------------------------
topic = "apple"  # or any topic you want

# Read the NewsAPI key from an environment variable instead of hardcoding it.
# Get a free key at https://newsapi.org, then set it before running:
#   export NEWSAPI_KEY="your-newsapi-key"   (macOS/Linux)
#   $env:NEWSAPI_KEY = "your-newsapi-key"    (Windows PowerShell)
api_key = os.getenv("NEWSAPI_KEY")
if not api_key:
    raise ValueError("Missing NEWSAPI_KEY environment variable.")

# Build date range dynamically (7 days ago → today)
today = datetime.now()
seven_days_ago = today - timedelta(days=7)
from_date = seven_days_ago.strftime("%Y-%m-%d")
to_date = today.strftime("%Y-%m-%d")

# Construct API URL safely
url = ("https://newsapi.org/v2/everything?"
       f"q={topic}&"
       f"from={from_date}&"
       f"to={to_date}&"
       "sortBy=popularity&"
       f"apiKey={api_key}&"
       "language=en")

# ------------------------------
# Make API request
# ------------------------------
response = requests.get(url)
content = response.json()

# ------------------------------
# Handle API errors gracefully
# ------------------------------
if "articles" not in content:
    print("❌ Error fetching news articles:")
    print(content.get("message", "Unknown error"))
    exit()

# ------------------------------
# Build email body
# ------------------------------
articles = content["articles"][:20]
body = "Subject: Today's News Digest\n\n"

for article in articles:
    title = article.get("title", "No title")
    description = article.get("description", "No description")
    url = article.get("url", "")
    body += f"{title}\n{description}\n{url}\n\n"

# ------------------------------
# Send email
# ------------------------------
send_email(message=body.encode("utf-8"))
print("✅ Email sent successfully!")
