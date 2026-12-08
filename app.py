from flask import Flask, jsonify, request
from flasgger import Swagger
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)

app.wsgi_app = ProxyFix(
    app.wsgi_app,
    x_for=1,
    x_proto=1,
    x_host=1
)

chamados = []
proximo_id = 1

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API para cadastro, consulta, atualização e exclusão de chamados.",
        "version": "1.0.0",
    },
    "basePath": "/",
    "schemes": ["https"],
}

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)


@app.route("/", methods=["GET"])
def inicio():
    """Página inicial da API.
    ---
    tags:
      - Início
    summary: Verifica se a API está funcionando
    description: Retorna uma mensagem simples indicando que a API está ativa.
    responses:
      200:
        description: API em funcionamento.
        examples:
          application/json:
            mensagem: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.route("/chamados", methods=["POST"])
def cadastrar_chamado():
    """Cadastra um novo chamado.
    ---
    tags:
      - Chamados
    summary: Cadastrar chamado
    description: Cria um chamado. O ID é gerado automaticamente e o status inicial é aberto.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: chamado
        required: true
        description: Dados necessários para cadastrar o chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso.
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      400:
        description: Corpo JSON ausente ou inválido.
    """
    global proximo_id

    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"mensagem": "Corpo JSON inválido ou ausente"}), 400

    campos = ["titulo", "descricao", "solicitante", "prioridade"]
    if not all(campo in dados for campo in campos):
        return jsonify({"mensagem": "Campos obrigatórios ausentes"}), 400

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    proximo_id += 1
    return jsonify(chamado), 201


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """Lista todos os chamados cadastrados.
    ---
    tags:
      - Chamados
    summary: Listar chamados
    description: Retorna todos os chamados. Caso não existam registros, retorna um array vazio.
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados (pode estar vazia).
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              status:
                type: string
                example: aberto
              prioridade:
                type: string
                example: media
    """
    return jsonify(chamados), 200


@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    """Consulta um chamado pelo ID.
    ---
    tags:
      - Chamados
    summary: Consultar chamado
    description: Busca e retorna o chamado correspondente ao identificador informado.
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
        example: 1
    responses:
      200:
        description: Chamado encontrado.
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """Atualiza os dados editáveis de um chamado existente.
    ---
    tags:
      - Chamados
    summary: Atualizar chamado
    description: Atualiza titulo, descricao, solicitante, status e prioridade. O ID é preservado e nenhum registro é criado.
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado que será atualizado.
        example: 1
      - in: body
        name: chamado
        required: true
        description: Todos os campos editáveis do chamado.
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora voltou a funcionar
            descricao:
              type: string
              example: Equipamento conectado novamente à rede.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: concluido
            prioridade:
              type: string
              example: baixa
    responses:
      200:
        description: Chamado atualizado com sucesso.
      400:
        description: Corpo JSON ausente, inválido ou com campos obrigatórios ausentes.
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    chamado = next((item for item in chamados if item["id"] == id), None)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"mensagem": "Corpo JSON inválido ou ausente"}), 400

    campos = ["titulo", "descricao", "solicitante", "status", "prioridade"]
    if not all(campo in dados for campo in campos):
        return jsonify({"mensagem": "Campos obrigatórios ausentes"}), 400

    for campo in campos:
        chamado[campo] = dados[campo]

    return jsonify(chamado), 200


@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """Exclui um chamado pelo ID.
    ---
    tags:
      - Chamados
    summary: Excluir chamado
    description: Remove o chamado identificado. Em caso de sucesso, retorna HTTP 204 sem corpo.
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador do chamado que será removido.
        example: 1
    responses:
      204:
        description: Chamado removido com sucesso. A resposta não possui corpo.
      404:
        description: Chamado não encontrado.
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    indice = next(
        (i for i, chamado in enumerate(chamados) if chamado["id"] == id),
        None,
    )
    if indice is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    chamados.pop(indice)
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
