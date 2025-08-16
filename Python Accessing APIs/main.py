import requests

# run the URL below in the web browser to see the JSON format of the API
# r = requests.get('https://newsapi.org/v2/top-headlines?country=us&category=business&apiKey=9e0fa87445cc43d29f96a37c73aee436')
# content = r.json()
# print(type(content))
# articles = content['articles']
# print(type(articles))
# # iterate through the API to date
# for article in articles:
#     print("\nTITLE:" + article['title'] + ", DESCRIPTION:" + article['description'] + "\n")


def get_news(category, country, api_key='9e0fa87445cc43d29f96a37c73aee436'):
    url = f'https://newsapi.org/v2/top-headlines?country={country}&category={category}&apiKey={api_key}'
    r = requests.get(url)
    content = r.json()
    articles = content['articles']
    results = []
    # iterate through the API to date
    for article in articles:
       results.append(f"\nTITLE: {article['title']}, \nDESCRIPTION: {article['description']}")



print(get_news('business', 'us'))