
# API de Chamados de Suporte

**Estudante:** EVERLIR RICHARDSON DA SILVA

## Objetivo

Desenvolver uma API de chamados de suporte utilizando Python, Flask e uv, permitindo cadastrar, listar e consultar chamados por identificador.

Os dados são armazenados em memória, sem banco de dados.

## Tecnologias

- Python
- Flask
- uv

## Instalação

```bash
uv sync --locked
```

## Execução

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Endereço: http://localhost:5000/

## Endpoints

### GET /

Retorna uma mensagem indicando que a API está funcionando.

### POST /chamados

Cadastra um novo chamado.

Exemplo de JSON:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

A API gera automaticamente o ID e define o status como aberto.

Retorno: HTTP 201.

### GET /chamados

Lista todos os chamados cadastrados.

Retorno: HTTP 200.

Quando não houver chamados, retorna [].

### GET /chamados/{id}

Consulta um chamado pelo identificador.

Se encontrado, retorna HTTP 200.

Se não encontrado, retorna HTTP 404:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Armazenamento

Os dados são mantidos em uma lista Python durante a execução da aplicação.

Ao reiniciar o servidor, os dados são perdidos, conforme solicitado na atividade.

## Versionamento

A entrega da atividade está identificada pela tag semana-02.
