from flask import Flask, jsonify

# web scrap code for currency exchange rates
from bs4 import BeautifulSoup
import requests

def get_currency(in_currency, out_currency):
    url = f"https://www.x-rates.com/calculator/?from={in_currency}&to={out_currency}&amount=1"
    content = requests.get(url).text
    soup = BeautifulSoup(content, 'html.parser')
    rate = soup.find("span", class_="ccOutputRslt").get_text()
    rate = float(rate[:-4])
    return rate


app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Currency Rate API</h1><br><p>URL e.g.: /api/v1/usd-eur</p>'


@app.route('/api/v1/<in_cur>-<out_cur>')
def api(in_cur, out_cur):
    rate = get_currency(in_cur, out_cur)
    result = {'input_currency':in_cur, 'output_currency':out_cur, 'rate':rate}
    # convert data into json
    return jsonify(result)


# run server on localhost
app.run(host='127.0.0.1')