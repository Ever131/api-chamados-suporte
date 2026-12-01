
from flask import Flask, jsonify, request

app = Flask(__name__)

# Armazenamento temporário em memória.
chamados = []
proximo_id = 1


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    }), 200


@app.route("/chamados", methods=["POST"])
def cadastrar_chamado():
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto"
    }

    chamados.append(chamado)
    proximo_id += 1

    return jsonify(chamado), 201


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    return jsonify(chamados), 200


@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({
        "mensagem": "Chamado não encontrado"
    }), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
