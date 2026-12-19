# Testes da API de Chamados — Semana 04

## Como executar

Com as dependências instaladas pelo `uv`, execute na raiz do projeto:

```bash
uv run python -m unittest -v
```

A suíte usa um banco SQLite temporário, isolado do banco local de desenvolvimento. Os cenários de persistência executam novamente a inicialização do schema antes de consultar os dados, verificando que a inicialização não apaga registros. Para a conferência manual, inicialize o banco com `uv run python init_db.py`, inicie a API e use o Swagger em `http://localhost:5000/apidocs/`.

## Cenários cobertos pela suíte automatizada

| Nº | Operação | Resultado esperado |
|---|---|---|
| 1 | GET `/chamados` sem registros | HTTP 200 e `[]` |
| 2 | POST `/chamados` | HTTP 201, ID inteiro gerado pelo SQLite e status `aberto` |
| 3 | Reinicializar schema e consultar registro criado | Registro permanece disponível (HTTP 200) |
| 4 | GET `/chamados` e GET `/chamados/<id>` | HTTP 200 com os dados persistidos |
| 5 | PUT `/chamados/<id>` | HTTP 200, dados atualizados e ID preservado |
| 6 | Reinicializar schema após PUT e consultar | Novos dados permanecem no SQLite |
| 7 | DELETE `/chamados/<id>` | HTTP 204 e corpo vazio |
| 8 | Reinicializar schema após DELETE e consultar | HTTP 404 |
| 9 | Atualizar e excluir um chamado entre dois registros | O segundo registro permanece inalterado |
| 10 | GET, PUT e DELETE com ID inexistente | HTTP 404 e mensagem JSON |
| 11 | POST com JSON inválido ou campos ausentes | HTTP 400 |

## Registro de execução

Os cenários acima estão implementados em `test_app.py`. Execute o comando indicado e confira a saída do `unittest`: cada teste deve aparecer como `ok` e o resumo deve indicar `OK`.

**Importante:** não foram inventados IDs nem resultados de testes manuais no Swagger. Os testes automatizados criam IDs dinamicamente a partir da resposta do SQLite. Registre abaixo a data, a saída efetiva e eventuais testes manuais depois de executá-los no seu ambiente.

### Execução no ambiente local

- Data: preencher após executar.
- Comando: `uv run python -m unittest -v`
- Resultado observado: preencher com a saída real do terminal.
- Testes manuais no Swagger/Postman: preencher após execução.

### Execução automatizada no GitHub Actions

- Data: 18/12/2026.
- Ambiente: GitHub Actions.
- Comando: `uv run python -m unittest -v`.
- Resultado observado: execução concluída com sucesso. Todos os testes automatizados passaram.
- Status do workflow: sucesso (verde).

## Execução automatizada dos testes

Os testes foram executados pelo GitHub Actions, utilizando o comando:

`uv run python -m unittest -v`

**Resultado da execução:**
- Testes executados: 8
- Testes aprovados: 8
- Testes com falha: 0
- Status: OK

Execução concluída com sucesso.
