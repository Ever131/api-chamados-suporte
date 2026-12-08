# Registro dos testes manuais — Semana 03

**Ambiente:** API Flask executada localmente; testes realizados pela Swagger UI (`/apidocs/`).

> Preencha a coluna “Resultado observado” com o status e o retorno efetivamente vistos na Swagger UI. Não registre como executado um cenário que ainda não foi testado. Faça todos os passos na mesma execução do servidor, sem reiniciá-lo entre eles.

## Dados enviados

### Cadastro do primeiro chamado (POST /chamados)

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Cadastro do segundo chamado (POST /chamados)

```json
{
  "titulo": "Computador não liga",
  "descricao": "O computador da sala 2 não inicia.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```

### Atualização do primeiro chamado (PUT /chamados/{id})

Use o ID retornado no primeiro cadastro:

```json
{
  "titulo": "Impressora voltou a funcionar",
  "descricao": "Equipamento conectado novamente à rede.",
  "solicitante": "Ana",
  "status": "concluido",
  "prioridade": "baixa"
}
```

## Cenários executados

| Passo | Operação executada | Resultado esperado | Resultado observado | Situação |
|---:|---|---|---|---|
| 1 | GET `/chamados` sem registros | HTTP 200 e `[]` | **PREENCHER após executar** | Pendente |
| 2 | Dois POST `/chamados` | HTTP 201 em ambos; IDs distintos; status `aberto` | **PREENCHER IDs e retornos** | Pendente |
| 3 | GET `/chamados` | HTTP 200 e os dois registros | **PREENCHER após executar** | Pendente |
| 4 | GET `/chamados/{id}` para cada ID criado | HTTP 200 e dados correspondentes | **PREENCHER IDs e retornos** | Pendente |
| 5 | PUT `/chamados/{id}` no primeiro ID | HTTP 200; mesmo ID; campos atualizados | **PREENCHER após executar** | Pendente |
| 6 | Consultar os dois IDs novamente | Primeiro atualizado; segundo preservado | **PREENCHER após executar** | Pendente |
| 7 | DELETE `/chamados/{id}` do primeiro ID | HTTP 204 e corpo vazio | **PREENCHER após executar** | Pendente |
| 8 | GET do ID excluído | HTTP 404 e `{"mensagem":"Chamado não encontrado"}` | **PREENCHER após executar** | Pendente |
| 9 | GET `/chamados` | HTTP 200 e somente o segundo chamado | **PREENCHER após executar** | Pendente |
| 10 | PUT e DELETE de um ID inexistente | HTTP 404 em ambas; segundo chamado preservado | **PREENCHER após executar** | Pendente |

## Conclusão

**PREENCHER após executar os dez cenários:** informe quantos testes passaram, se houve falhas e quais correções foram realizadas. Se algum teste falhar, corrija a implementação e registre aqui o resultado da nova execução.
