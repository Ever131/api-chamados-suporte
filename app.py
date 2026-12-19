from contextlib import contextmanager
from pathlib import Path
import sqlite3

from flask import Flask, jsonify, request
from flasgger import Swagger
from werkzeug.middleware.proxy_fix import ProxyFix

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

DATABASE = Path(app.instance_path) / "chamados.sqlite3"
SCHEMA = Path(__file__).with_name("schema.sql")
Path(app.instance_path).mkdir(parents=True, exist_ok=True)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API para cadastro, consulta, atualização e exclusão de chamados com persistência SQLite.",
        "version": "2.0.0",
    },
    "basePath": "/",
    "schemes": ["http", "https"],
}
swagger_config = {
    "headers": [],
    "specs": [{
        "endpoint": "apispec_1",
        "route": "/apispec_1.json",
        "rule_filter": lambda rule: True,
        "model_filter": lambda tag: True,
    }],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}
Swagger(app, config=swagger_config, template=swagger_template)


@contextmanager
def conectar():
    """Abre e fecha uma conexão com o banco SQLite."""
    conexao = sqlite3.connect(DATABASE)
    conexao.row_factory = sqlite3.Row
    try:
        yield conexao
    finally:
        conexao.close()


def inicializar_banco():
    """Cria as tabelas ausentes sem apagar os dados existentes."""
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    with conectar() as conexao:
        conexao.executescript(SCHEMA.read_text(encoding="utf-8"))


def obter_chamado(id):
    with conectar() as conexao:
        linha = conexao.execute(
            "SELECT id, titulo, descricao, solicitante, prioridade, status "
            "FROM chamados WHERE id = ?", (id,)
        ).fetchone()
    return dict(linha) if linha else None


@app.get("/")
def inicio():
    """Página inicial.
    ---
    tags: [Início]
    summary: Verifica se a API está funcionando
    responses:
      200:
        description: API em funcionamento.
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def cadastrar_chamado():
    """Cadastra um chamado no SQLite.
    ---
    tags: [Chamados]
    summary: Cadastrar chamado
    consumes: [application/json]
    produces: [application/json]
    parameters:
      - in: body
        name: chamado
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo: {type: string, example: "Impressora sem conexão"}
            descricao: {type: string, example: "A impressora não aparece na rede."}
            solicitante: {type: string, example: "Ana"}
            prioridade: {type: string, example: "media"}
    responses:
      201:
        description: Chamado criado; ID gerado pelo SQLite e status inicial aberto.
      400:
        description: Corpo JSON inválido ou campos obrigatórios ausentes.
    """
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"mensagem": "Corpo JSON inválido ou ausente"}), 400

    campos = ["titulo", "descricao", "solicitante", "prioridade"]
    if not all(campo in dados for campo in campos):
        return jsonify({"mensagem": "Campos obrigatórios ausentes"}), 400

    with conectar() as conexao:
        cursor = conexao.execute(
            """INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status)
               VALUES (?, ?, ?, ?, ?)""",
            (dados["titulo"], dados["descricao"], dados["solicitante"],
             dados["prioridade"], "aberto"),
        )
        chamado_id = cursor.lastrowid
        conexao.commit()

    return jsonify(obter_chamado(chamado_id)), 201


@app.get("/chamados")
def listar_chamados():
    """Lista todos os chamados.
    ---
    tags: [Chamados]
    summary: Listar chamados
    produces: [application/json]
    responses:
      200:
        description: Array de chamados; vazio quando não houver registros.
    """
    with conectar() as conexao:
        linhas = conexao.execute(
            "SELECT id, titulo, descricao, solicitante, prioridade, status "
            "FROM chamados ORDER BY id"
        ).fetchall()
    return jsonify([dict(linha) for linha in linhas]), 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    """Consulta um chamado pelo ID.
    ---
    tags: [Chamados]
    summary: Consultar chamado por ID
    parameters:
      - in: path
        name: id
        type: integer
        required: true
    responses:
      200:
        description: Chamado encontrado.
      404:
        description: Chamado não encontrado.
    """
    chamado = obter_chamado(id)
    if chamado is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return jsonify(chamado), 200


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """Atualiza os cinco campos editáveis, preservando o ID.
    ---
    tags: [Chamados]
    summary: Atualizar chamado
    consumes: [application/json]
    produces: [application/json]
    parameters:
      - in: path
        name: id
        type: integer
        required: true
      - in: body
        name: chamado
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade, status]
          properties:
            titulo: {type: string, example: "Impressora voltou a funcionar"}
            descricao: {type: string, example: "Equipamento conectado novamente."}
            solicitante: {type: string, example: "Ana"}
            prioridade: {type: string, example: "baixa"}
            status: {type: string, example: "concluido"}
    responses:
      200:
        description: Chamado atualizado.
      400:
        description: Corpo JSON inválido ou campos obrigatórios ausentes.
      404:
        description: Chamado não encontrado.
    """
    # Mantém o comportamento da versão anterior: ID inexistente retorna 404.
    if obter_chamado(id) is None:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404

    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"mensagem": "Corpo JSON inválido ou ausente"}), 400

    campos = ["titulo", "descricao", "solicitante", "prioridade", "status"]
    if not all(campo in dados for campo in campos):
        return jsonify({"mensagem": "Campos obrigatórios ausentes"}), 400

    with conectar() as conexao:
        cursor = conexao.execute(
            """UPDATE chamados
               SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
               WHERE id = ?""",
            (dados["titulo"], dados["descricao"], dados["solicitante"],
             dados["prioridade"], dados["status"], id),
        )
        conexao.commit()
        atualizado = cursor.rowcount

    if atualizado == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return jsonify(obter_chamado(id)), 200


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """Exclui um chamado pelo ID.
    ---
    tags: [Chamados]
    summary: Excluir chamado
    parameters:
      - in: path
        name: id
        type: integer
        required: true
    responses:
      204:
        description: Chamado removido; resposta sem corpo.
      404:
        description: Chamado não encontrado.
    """
    with conectar() as conexao:
        cursor = conexao.execute("DELETE FROM chamados WHERE id = ?", (id,))
        conexao.commit()
        excluido = cursor.rowcount

    if excluido == 0:
        return jsonify({"mensagem": "Chamado não encontrado"}), 404
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
