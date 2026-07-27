from flask import Flask, render_template, request, jsonify
from ia import responder_ia
#I use flask to comunicate with the server
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    dados = request.get_json()
    pergunta = dados["mensagem"]

    resposta = responder_ia(pergunta)

    return jsonify({
        "resposta": resposta
    })

if __name__ == "__main__":
    app.run(debug=True)
