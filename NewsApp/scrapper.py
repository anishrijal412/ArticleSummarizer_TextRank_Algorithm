import requests

url = "https://extract-news.p.rapidapi.com/v0/article"

querystring = {"url":"https://www.engadget.com/facebook-is-pushing-reels-into-nearly-every-part-of-its-app-170028977.html"}

headers = {
    'x-rapidapi-host': "extract-news.p.rapidapi.com",
    'x-rapidapi-key': "ac78535502msh79f584e82d263b8p1144dfjsnefde4afec2eb"
    }

response = requests.request("GET", url, headers=headers, params=querystring)
ar = response.json()
open = ar['article']
text = (open['text'])
print(text)