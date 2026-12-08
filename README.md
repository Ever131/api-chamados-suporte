# API de Chamados de Suporte

**Estudante:** EVERLIR RICHARDSON DA SILVA

## Objetivo

API REST para cadastrar, listar, consultar, atualizar e excluir chamados de suporte. Os dados são armazenados em memória, sem banco de dados.

## Tecnologias

- Python 3.10 ou superior
- Flask
- Flasgger (documentação Swagger 2.0)
- uv

## Instalação

Instale o [uv](https://docs.astral.sh/uv/) caso ainda não esteja instalado. Na pasta do projeto, execute:

```bash
uv sync
```

O comando instala as dependências e atualiza o arquivo `uv.lock`. Para instalações futuras com o lock atualizado, use `uv sync --locked`.

## Execução

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A API ficará disponível em `http://localhost:5000/`.

## Documentação interativa

- Swagger UI: http://localhost:5000/apidocs/
- Especificação Swagger 2.0 (JSON): http://localhost:5000/apispec_1.json

## Endpoints

| Método | Endpoint | Finalidade | Respostas principais |
|---|---|---|---|
| GET | `/` | Verifica se a API está funcionando | 200 |
| POST | `/chamados` | Cadastra chamado; ID automático e status inicial `aberto` | 201; 400 |
| GET | `/chamados` | Lista todos os chamados; sem registros retorna `[]` | 200 |
| GET | `/chamados/{id}` | Consulta chamado por ID | 200; 404 |
| PUT | `/chamados/{id}` | Atualiza os cinco campos editáveis, preservando o ID | 200; 400; 404 |
| DELETE | `/chamados/{id}` | Exclui chamado; sucesso sem corpo | 204; 404 |

### Exemplo de cadastro (POST /chamados)

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

O ID é gerado automaticamente e o status inicial é definido pela API como `aberto`.

### Exemplo de atualização (PUT /chamados/{id})

Substitua `{id}` pelo identificador retornado no cadastro. O corpo deve conter todos os campos editáveis:

```json
{
  "titulo": "Impressora voltou a funcionar",
  "descricao": "Equipamento conectado novamente à rede.",
  "solicitante": "Ana",
  "status": "concluido",
  "prioridade": "baixa"
}
```

## Armazenamento

Os chamados ficam em uma lista Python durante a execução. Ao reiniciar o servidor, os dados são apagados. Não há persistência em banco de dados.

## Testes manuais

O roteiro e o registro dos resultados devem ser preenchidos em `TESTES.md` após executar os dez cenários pela Swagger UI.
