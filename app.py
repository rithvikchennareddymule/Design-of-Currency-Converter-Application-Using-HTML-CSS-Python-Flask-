from flask import Flask, render_template, request

import requests

app = Flask (__name__)

def get_exchange_rate(from_currency, to_currency):

print(from_currency)

print(to_currency)

api_key = '6d7e1c83b5-f92c5026f7-sledz7'

url=f"https://v6.exchangerate-api.com/v6/(api_key}/latest/{from_currency}"

response requests.get(url)

else:

data response.json()

print(response.status_code," status code")

if response.status_code=200:

return data['conversion_rates'][to_currency]
else:

return None

@app.route('/', methods=['GET', 'POST'])

def index():

result = None

if request.method == 'POST':

from_currency = request.form['from_currency']

to_currency = request.form['to_currency"]

amount = float(request.form['amount'])

rate = get_exchange_rate(from_currency, to_currency)

if rate:

result = amount * rate 

else:

result = "Error retrieving conversion rate."

return render_template('index.html', result=result)

if_name_ =='__main__':

app.run(debug=True)