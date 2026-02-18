#https://newsapi.org/

import requests #pip instal requests

query = input("What type of news are you interested in today?")
api = "08429b652cb5411d97b157b2afcaed1a"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-02-17&to=2026-02-17&sortBy=popularity&apiKey={api}"
#"https://newsapi.org/v2/everything?q=apple&from=2026-02-17&to=2026-02-17&sortBy=popularity&apiKey=08429b652cb5411d97b157b2afcaed1a"

print(url)
r = requests.get(url)

data =r.json()
articles = data["articles"]

for index, article in enumerate(articles):
    print(f"Article {index + 1}:")
    print(index +1, article["title"],article["url"])
    print("\n*******************************\n")