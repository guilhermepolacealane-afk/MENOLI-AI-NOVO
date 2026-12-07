
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1>MENOLI AI</h1>
    <p>Assistente iniciado com sucesso!</p>
    """

@app.route("/status")
def status():
    return jsonify({
        "nome": "MENOLI AI",
        "status": "online"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
