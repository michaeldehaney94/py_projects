import requests
import json

url = 'https://api.languagetool.org/v2/check'
data = {
    'text': 'Tis is the nineth dah',
    'language':'auto'
}

response = requests.post(url, data)
result = json.loads(response.text)
print(result)
