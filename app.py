from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route("/")
def index():
    # Lista de moedas que queremos exibir
    moedas = "bitcoin,ethereum,binancecoin,dogecoin"

    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": moedas,
        "vs_currencies": "usd",
        "include_24hr_change": "true"
    }
    response = requests.get(url, params=params).json()

    # Monta lista de moedas para enviar para o template
    lista_moedas = []
    for moeda, dados in response.items():
        lista_moedas.append({
            "nome": moeda.capitalize(),
            "preco": dados["usd"],
            "variacao": dados["usd_24h_change"]
        })

    return render_template("index.html", moedas=lista_moedas)

if __name__ == "__main__":
    app.run(debug=True)
