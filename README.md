# API de Chamados de Suporte — Semana 04

**Estudante:** EVERLIR RICHARDSON DA SILVA

API REST em Flask para cadastrar, listar, consultar, atualizar e excluir chamados. Todos os dados são persistidos em SQLite.

## Tecnologias e requisitos

- Python 3.10 ou superior
- [uv](https://docs.astral.sh/uv/)
- Flask
- Flasgger
- SQLite (incluído na biblioteca padrão do Python)

## Instalação

Clone o repositório e entre na pasta do projeto. Instale o `uv` conforme a documentação oficial e execute:

```bash
uv sync
```

O `uv sync` instala as dependências e cria/atualiza o ambiente virtual. O arquivo `uv.lock` registra as versões resolvidas.

## Inicialização do banco

Execute:

```bash
uv run python init_db.py
```

O comando cria a pasta `instance/` e o banco `instance/chamados.sqlite3`. A tabela é criada com `CREATE TABLE IF NOT EXISTS`, portanto executar novamente a inicialização não apaga nem recria registros existentes.

## Execução da API

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A API ficará disponível em `http://localhost:5000/`.

## Documentação interativa

- Swagger UI: http://localhost:5000/apidocs/
- Especificação Swagger 2.0: http://localhost:5000/apispec_1.json

## Endpoints

| Método | Rota | Comportamento | Respostas |
|---|---|---|---|
| POST | `/chamados` | Cadastra no SQLite; ID automático e status inicial `aberto` | 201, 400 |
| GET | `/chamados` | Lista todos; retorna `[]` quando vazio | 200 |
| GET | `/chamados/<id>` | Consulta por ID | 200, 404 |
| PUT | `/chamados/<id>` | Atualiza os cinco campos editáveis e preserva o ID | 200, 400, 404 |
| DELETE | `/chamados/<id>` | Exclui; sucesso sem corpo | 204, 404 |

## Exemplo de cadastro — POST `/chamados`

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

O ID é gerado pelo SQLite e o status inicial é definido pela API como `aberto`.

## Exemplo de atualização — PUT `/chamados/<id>`

Substitua `<id>` pelo identificador retornado no cadastro. Envie todos os campos editáveis:

```json
{
  "titulo": "Impressora voltou a funcionar",
  "descricao": "Equipamento conectado novamente à rede.",
  "solicitante": "Ana",
  "prioridade": "baixa",
  "status": "concluido"
}
```

O ID não deve ser enviado no corpo e permanece inalterado.

## Persistência e organização

Os registros ficam no arquivo SQLite `instance/chamados.sqlite3` e permanecem após reiniciar a API. A pasta `instance/` está no `.gitignore`, pois contém o banco local; o `schema.sql` é versionado no repositório.

## Testes

Consulte `TESTES.md` para o roteiro e o registro dos testes de API e persistência. Execute os testes automatizados com:

```bash
uv run python -m unittest -v
```
