import requests

def text_Scrapper(article_url):

      url = "https://extract-news.p.rapidapi.com/v0/article"

      querystring = {"url":article_url}

      headers = {
            'x-rapidapi-host': "extract-news.p.rapidapi.com",
            'x-rapidapi-key': "f28eae25e3mshd6ca736c46a36b3p169620jsn35a4af3e9d17"
             }
            #  f28eae25e3mshd6ca736c46a36b3p169620jsn35a4af3e9d17
            #  ac78535502msh79f584e82d263b8p1144dfjsnefde4afec2eb
      response = requests.request("GET", url, headers=headers, params=querystring)
      ar = response.json()
      open = ar['article']
      text = (open['text'])
      print(text)
      return text