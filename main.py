import requests
from send_email import send_email

topic = "apple"

api_key = "52fe855697834154a907cc801413980f"
url = ("https://newsapi.org/v2/everything?"
       f"q={topic}&"
       "from=2024-11-08&"
       "to=2024-11-08&"
       "sortBy=popularity&"
       "apiKey=52fe855697834154a907cc801413980f&"
       "language=en")

# Make request
request = requests.get(url)

# Get dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"][:20]:
    if article["title"] is not None:
        body = ("Subject: Today's news"
                + "\n" + body + article["title"] + "\n"
                + article["description"]
                + "\n" + article["url"] + 2*"\n")

body = body.encode("utf-8")
send_email(message=body)