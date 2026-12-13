from django.db import models


# Aqui estou criando o modelo dos laboratórios do campus que delicia de dia ai mds kkkkkk.
class Laboratorio(models.Model):
    # Nome do laboratório, que não pode se repetir.
    nome = models.CharField(max_length=100, unique=True)

    # Bloco onde o laboratório está localizado.
    bloco = models.CharField(max_length=20)

    # Quantidade máxima de pessoas que o laboratório comporta.
    capacidade = models.PositiveIntegerField()

    class Meta:
        # Organiza os laboratórios pelo nome.
        ordering = ['nome']
        verbose_name = 'laboratório'
        verbose_name_plural = 'laboratórios'

    # Exibe o nome do laboratório acompanhado do bloco.
    def __str__(self):
        return f'{self.nome} (Bloco {self.bloco})'


# Aqui estou criando o modelo responsável pelas reservas.
class Reserva(models.Model):
    # Relaciona cada reserva com um laboratório.
    # PROTECT impede excluir um laboratório que tenha reservas.
    laboratorio = models.ForeignKey(
        Laboratorio,
        on_delete=models.PROTECT,
        related_name='reservas'
    )

    # Nome da pessoa responsável pela reserva.
    responsavel = models.CharField(max_length=100)

    # Motivo pelo qual o laboratório está sendo reservado.
    finalidade = models.CharField(max_length=200)

    # Data e horários da reserva.
    data = models.DateField()
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()

    # Registra automaticamente quando a reserva foi criada.
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Organiza as reservas por data e horário de início.
        ordering = ['data', 'hora_inicio']

    # Mostra laboratório, data e intervalo de horário da reserva.
    def __str__(self):
        return (
            f'{self.laboratorio.nome} - {self.data} '
            f'{self.hora_inicio}-{self.hora_fim}'
        )