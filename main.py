import requests

api_key = "52fe855697834154a907cc801413980f"
url = ("https://newsapi.org/v2/everything?q=apple&"
       "from=2024-11-08&to=2024-11-08&sortBy=popularity&apiKey="
       "52fe855697834154a907cc801413980f")

# Make request
request = requests.get(url)

# Get dictionary with data
content = request.json()

# Access the article titles and description
for article in content["articles"]:
    print(article["title"])
    print(article["description"])