
from datetime import date, time, timedelta

from django.test import TestCase
from rest_framework.test import APIClient

from .models import Laboratorio, Reserva


# Aqui estou preparando os dados que vou utilizar nos testes.
class ReservaAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

        self.lab1 = Laboratorio.objects.create(
            nome="Laboratório de Informática",
            bloco="A",
            capacidade=30
        )

        self.lab2 = Laboratorio.objects.create(
            nome="Laboratório de Eletrônica",
            bloco="B",
            capacidade=20
        )

        self.data_reserva = date.today() + timedelta(days=5)

        self.reserva = Reserva.objects.create(
            laboratorio=self.lab1,
            responsavel="Cristiano",
            finalidade="Aula de programação",
            data=self.data_reserva,
            hora_inicio=time(8, 0),
            hora_fim=time(10, 0)
        )

    # Aqui estou criando uma reserva em um horário disponível.
    def test_criar_reserva_sem_conflito(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Ana",
                "finalidade": "Aula de redes",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "10:00:00",
                "hora_fim": "12:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 201)

    # Aqui estou verificando se uma sobreposição parcial é bloqueada.
    def test_bloquear_sobreposicao_parcial(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Bruno",
                "finalidade": "Aula de eletrônica",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "09:00:00",
                "hora_fim": "11:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se um intervalo que engloba outro é bloqueado.
    def test_bloquear_intervalo_que_englobar_outro(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Carlos",
                "finalidade": "Aula de física",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "07:00:00",
                "hora_fim": "11:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se uma reserva totalmente contida em outra é bloqueada.
    def test_bloquear_intervalo_contido(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Daniel",
                "finalidade": "Estudo",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "08:30:00",
                "hora_fim": "09:30:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se horários adjacentes são permitidos.
    def test_permitir_horarios_adjacentes(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Eduarda",
                "finalidade": "Aula",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "10:00:00",
                "hora_fim": "11:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 201)

    # Aqui estou verificando se o mesmo horário pode ser usado em outro laboratório.
    def test_permitir_mesmo_horario_em_outro_laboratorio(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab2.id,
                "responsavel": "Fernanda",
                "finalidade": "Aula de eletrônica",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "08:00:00",
                "hora_fim": "10:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 201)

    # Aqui estou verificando se uma data passada é recusada.
    def test_bloquear_data_passada(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Gabriel",
                "finalidade": "Aula",
                "data": (date.today() - timedelta(days=1)).isoformat(),
                "hora_inicio": "10:00:00",
                "hora_fim": "11:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se horários invertidos são recusados.
    def test_bloquear_horario_invertido(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab2.id,
                "responsavel": "Helena",
                "finalidade": "Aula",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "12:00:00",
                "hora_fim": "10:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se horários iguais são recusados.
    def test_bloquear_horarios_iguais(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab2.id,
                "responsavel": "Igor",
                "finalidade": "Aula",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "10:00:00",
                "hora_fim": "10:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se uma reserva pode ser editada sem conflitar consigo mesma.
    def test_editar_reserva_sem_conflito_consigo_mesma(self):
        resposta = self.client.patch(
            f"/api/reservas/{self.reserva.id}/",
            {"finalidade": "Aula de programação atualizada"},
            format="json"
        )

        self.assertEqual(resposta.status_code, 200)

    # Aqui estou verificando se uma edição que gera conflito é bloqueada.
    def test_bloquear_edicao_com_conflito(self):
        outra_reserva = Reserva.objects.create(
            laboratorio=self.lab1,
            responsavel="João",
            finalidade="Outra aula",
            data=self.data_reserva,
            hora_inicio=time(11, 0),
            hora_fim=time(12, 0)
        )

        resposta = self.client.patch(
            f"/api/reservas/{self.reserva.id}/",
            {
                "hora_inicio": "11:30:00",
                "hora_fim": "12:30:00"
            },
            format="json"
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se o filtro por laboratório funciona.
    def test_filtrar_reservas_por_laboratorio(self):
        resposta = self.client.get(
            f"/api/reservas/?laboratorio={self.lab1.id}"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.data), 1)


    # Aqui estou verificando se o filtro por data funciona.
    def test_filtrar_reservas_por_data(self):
        resposta = self.client.get(
            f"/api/reservas/?data={self.data_reserva.isoformat()}"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.data), 1)
    
    # Aqui estou verificando se horários exatamente iguais são bloqueados.
    def test_bloquear_sobreposicao_exata(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Mariana",
                "finalidade": "Aula de programação",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "08:00:00",
                "hora_fim": "10:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se uma reserva pode terminar exatamente quando outra começa.
    def test_permitir_reserva_antes_do_horario_existente(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Paulo",
                "finalidade": "Aula",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "07:30:00",
                "hora_fim": "08:00:00"
            }
        )
        self.assertEqual(resposta.status_code, 201)

        # Aqui estou verificando se o laboratório permite reservas a partir das 07h30.
    def test_permitir_reserva_no_horario_de_abertura(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab2.id,
                "responsavel": "Lucas",
                "finalidade": "Aula",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "07:30:00",
                "hora_fim": "08:30:00"
            }
        )

        self.assertEqual(resposta.status_code, 201)

    # Aqui estou verificando se reservas antes das 07h30 são bloqueadas.
    def test_bloquear_reserva_antes_da_abertura(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab2.id,
                "responsavel": "Lucas",
                "finalidade": "Aula",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "07:00:00",
                "hora_fim": "08:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se reservas após as 22h30 são bloqueadas.
    def test_bloquear_reserva_apos_fechamento(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab2.id,
                "responsavel": "Lucas",
                "finalidade": "Aula",
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "22:00:00",
                "hora_fim": "23:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se o mesmo horário pode ser reservado em outra data.
    def test_permitir_mesmo_horario_em_data_diferente(self):
        resposta = self.client.post(
            "/api/reservas/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": "Paula",
                "finalidade": "Aula",
                "data": (self.data_reserva + timedelta(days=1)).isoformat(),
                "hora_inicio": "08:00:00",
                "hora_fim": "10:00:00"
            }
        )

        self.assertEqual(resposta.status_code, 201)

    # Aqui estou verificando se posso alterar somente a data de uma reserva.
    def test_editar_somente_data(self):
        resposta = self.client.patch(
            f"/api/reservas/{self.reserva.id}/",
            {"data": (self.data_reserva + timedelta(days=1)).isoformat()},
            format="json"
        )

        self.assertEqual(resposta.status_code, 200)

        # Aqui estou verificando se posso alterar somente o laboratório de uma reserva.
    def test_editar_somente_laboratorio(self):
        resposta = self.client.patch(
            f"/api/reservas/{self.reserva.id}/",
            {"laboratorio": self.lab2.id},
            format="json"
        )

        self.assertEqual(resposta.status_code, 200)

            # Aqui estou verificando se a troca de laboratório pode gerar conflito.
    def test_bloquear_edicao_ao_trocar_laboratorio(self):
        Reserva.objects.create(
            laboratorio=self.lab2,
            responsavel="Rafael",
            finalidade="Outra aula",
            data=self.data_reserva,
            hora_inicio=time(8, 0),
            hora_fim=time(10, 0)
        )

        resposta = self.client.patch(
            f"/api/reservas/{self.reserva.id}/",
            {"laboratorio": self.lab2.id},
            format="json"
        )

        self.assertEqual(resposta.status_code, 400)

    # Aqui estou verificando se uma edição pode colocar a reserva no passado.
    def test_bloquear_edicao_para_data_passada(self):
        resposta = self.client.patch(
            f"/api/reservas/{self.reserva.id}/",
            {"data": (date.today() - date.resolution).isoformat()},
            format="json"
        )

        self.assertEqual(resposta.status_code, 400)

        # Aqui estou verificando se consigo filtrar por laboratório e data juntos.
    def test_filtrar_reservas_por_laboratorio_e_data(self):
        resposta = self.client.get(
            f"/api/reservas/?laboratorio={self.lab1.id}&data={self.data_reserva}"
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]['laboratorio'], self.lab1.id)


    # Aqui estou verificando se consigo excluir uma reserva.
    def test_excluir_reserva(self):
        resposta = self.client.delete(
            f"/api/reservas/{self.reserva.id}/"
        )

        self.assertEqual(resposta.status_code, 204)
        self.assertFalse(
            Reserva.objects.filter(id=self.reserva.id).exists()
        )

        # Aqui estou verificando se não consigo excluir um laboratório reservado.
    def test_impedir_exclusao_de_laboratorio_com_reserva(self):
        resposta = self.client.delete(
            f"/api/laboratorios/{self.lab1.id}/"
        )

        self.assertEqual(resposta.status_code, 405)
        self.assertTrue(
            Laboratorio.objects.filter(id=self.lab1.id).exists()
        )

        # Aqui estou verificando se a API exige os campos obrigatórios.
    def test_impedir_criacao_sem_campos_obrigatorios(self):
        resposta = self.client.post(
            "/api/reservas/",
            {},
            format="json"
        )

        self.assertEqual(resposta.status_code, 400)
        self.assertIn('laboratorio', resposta.data)
        self.assertIn('responsavel', resposta.data)
        self.assertIn('finalidade', resposta.data)
        self.assertIn('data', resposta.data)
        self.assertIn('hora_inicio', resposta.data)
        self.assertIn('hora_fim', resposta.data)

        
        # Aqui estou verificando se o PUT também bloqueia horários conflitantes.
    def test_bloquear_conflito_em_edicao_com_put(self):
        Reserva.objects.create(
            laboratorio=self.lab1,
            responsavel="Rafael",
            finalidade="Outra aula",
            data=self.data_reserva,
            hora_inicio=time(10, 0),
            hora_fim=time(12, 0)
        )

        resposta = self.client.put(
            f"/api/reservas/{self.reserva.id}/",
            {
                "laboratorio": self.lab1.id,
                "responsavel": self.reserva.responsavel,
                "finalidade": self.reserva.finalidade,
                "data": self.data_reserva.isoformat(),
                "hora_inicio": "09:00",
                "hora_fim": "11:00"
            },
            format="json"
        )

        self.assertEqual(resposta.status_code, 400)