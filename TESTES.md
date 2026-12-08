# Testes da API de Chamados — Semana 03

Os testes foram realizados manualmente pela interface Swagger, disponível em `/apidocs/`.

## Resultados dos testes

| Nº | Operação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| 1 | GET `/chamados` — listar sem registros | HTTP 200 e lista vazia | Aprovado |
| 2 | POST `/chamados` — criar primeiro chamado | HTTP 201 | Aprovado |
| 3 | POST `/chamados` — criar segundo chamado | HTTP 201 | Aprovado |
| 4 | GET `/chamados/1` — consultar primeiro chamado | HTTP 200 | Aprovado |
| 5 | GET `/chamados/2` — consultar segundo chamado | HTTP 200 | Aprovado |
| 6 | PUT `/chamados/1` — atualizar chamado | HTTP 200 | Aprovado |
| 7 | DELETE `/chamados/1` — excluir chamado | HTTP 204, sem corpo | Aprovado |
| 8 | GET `/chamados/1` — consultar chamado excluído | HTTP 404 | Aprovado |
| 9 | GET `/chamados` — listar após exclusão | HTTP 200, somente ID 2 | Aprovado |
| 10 | PUT e DELETE `/chamados/999` — ID inexistente | HTTP 404 | Aprovado |

## Dados utilizados

**Primeiro chamado criado:**
- Título: Impressora sem conexão
- Descrição: A impressora do laboratório não aparece na rede.
- Solicitante: Ana
- Prioridade: media
- Status inicial: aberto

**Segundo chamado criado:**
- Título: Computador não liga
- Descrição: O computador da sala 2 não inicia.
- Solicitante: Carlos
- Prioridade: alta
- Status inicial: aberto

**Atualização do primeiro chamado:**
- Título: Impressora voltou a funcionar
- Descrição: Equipamento conectado novamente à rede.
- Solicitante: Ana
- Status: concluido
- Prioridade: baixa

## Conclusão

Todos os testes foram executados com sucesso. A API apresentou os códigos HTTP esperados para as operações de criação, consulta, atualização e exclusão, incluindo o tratamento de chamados inexistentes.
