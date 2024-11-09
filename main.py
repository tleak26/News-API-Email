import requests
from send_email import send_email

api_key = "52fe855697834154a907cc801413980f"
url = ("https://newsapi.org/v2/everything?q=apple&"
       "from=2024-11-08&to=2024-11-08&sortBy=popularity&apiKey="
       "52fe855697834154a907cc801413980f")

# Make request
request = requests.get(url)

# Get dictionary with data
content = request.json()

# Access the article titles and description
body = ""
for article in content["articles"]:
    if article["title"] is not None:
        body = body + article["title"] + "\n" + article["description"] + 2*"\n"

body = body.encode("utf-8")
send_email(message=body)