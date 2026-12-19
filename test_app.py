import tempfile
import unittest
from pathlib import Path

import app as api


class ChamadosAPITestCase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        api.DATABASE = Path(self.temp_dir.name) / "teste.sqlite3"
        api.inicializar_banco()
        self.client = api.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def criar(self, titulo="Impressora sem conexão"):
        return self.client.post("/chamados", json={
            "titulo": titulo,
            "descricao": "A impressora não aparece na rede.",
            "solicitante": "Ana",
            "prioridade": "media",
        })

    def test_lista_vazia(self):
        resposta = self.client.get("/chamados")
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.get_json(), [])

    def test_criar_e_persistir_apos_nova_inicializacao(self):
        resposta = self.criar()
        self.assertEqual(resposta.status_code, 201)
        chamado = resposta.get_json()
        self.assertIsInstance(chamado["id"], int)
        self.assertEqual(chamado["status"], "aberto")

        # Simula reinicialização: a inicialização não deve apagar os dados.
        api.inicializar_banco()
        consulta = self.client.get(f"/chamados/{chamado['id']}")
        self.assertEqual(consulta.status_code, 200)
        self.assertEqual(consulta.get_json()["titulo"], "Impressora sem conexão")

    def test_listar_e_consultar(self):
        criado = self.criar().get_json()
        lista = self.client.get("/chamados")
        self.assertEqual(lista.status_code, 200)
        self.assertEqual(len(lista.get_json()), 1)
        consulta = self.client.get(f"/chamados/{criado['id']}")
        self.assertEqual(consulta.status_code, 200)
        self.assertEqual(consulta.get_json()["id"], criado["id"])

    def test_atualizar_preserva_id_e_persistencia(self):
        criado = self.criar().get_json()
        dados = {
            "titulo": "Impressora voltou a funcionar",
            "descricao": "Equipamento conectado novamente.",
            "solicitante": "Ana",
            "prioridade": "baixa",
            "status": "concluido",
        }
        resposta = self.client.put(f"/chamados/{criado['id']}", json=dados)
        self.assertEqual(resposta.status_code, 200)
        atualizado = resposta.get_json()
        self.assertEqual(atualizado["id"], criado["id"])
        self.assertEqual(atualizado["status"], "concluido")

        api.inicializar_banco()
        consulta = self.client.get(f"/chamados/{criado['id']}")
        self.assertEqual(consulta.get_json()["titulo"], dados["titulo"])

    def test_excluir_retorna_204_sem_corpo_e_persiste(self):
        criado = self.criar().get_json()
        resposta = self.client.delete(f"/chamados/{criado['id']}")
        self.assertEqual(resposta.status_code, 204)
        self.assertEqual(resposta.data, b"")

        api.inicializar_banco()
        consulta = self.client.get(f"/chamados/{criado['id']}")
        self.assertEqual(consulta.status_code, 404)

    def test_operacoes_nao_afetam_outros_registros(self):
        primeiro = self.criar("Chamado A").get_json()
        segundo = self.criar("Chamado B").get_json()
        self.client.put(f"/chamados/{primeiro['id']}", json={
            "titulo": "Chamado A atualizado",
            "descricao": "Descrição A",
            "solicitante": "Ana",
            "prioridade": "alta",
            "status": "em andamento",
        })
        self.client.delete(f"/chamados/{primeiro['id']}")
        restante = self.client.get("/chamados").get_json()
        self.assertEqual([item["id"] for item in restante], [segundo["id"]])
        self.assertEqual(restante[0]["titulo"], "Chamado B")

    def test_ids_inexistentes(self):
        self.assertEqual(self.client.get("/chamados/987654").status_code, 404)
        dados = {
            "titulo": "T", "descricao": "D", "solicitante": "S",
            "prioridade": "baixa", "status": "aberto",
        }
        self.assertEqual(self.client.put("/chamados/987654", json=dados).status_code, 404)
        resposta = self.client.delete("/chamados/987654")
        self.assertEqual(resposta.status_code, 404)
        self.assertEqual(resposta.get_json(), {"mensagem": "Chamado não encontrado"})

    def test_validacoes_de_json(self):
        self.assertEqual(self.client.post("/chamados", data="x",
                                          content_type="application/json").status_code, 400)
        self.assertEqual(self.client.post("/chamados", json={"titulo": "Sem outros campos"}).status_code, 400)


if __name__ == "__main__":
    unittest.main()
