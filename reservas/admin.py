
from django.contrib import admin
from .models import Laboratorio, Reserva


# Estou registrando os laboratórios para gerenciar pelo painel admin.
@admin.register(Laboratorio)
class LaboratorioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'bloco', 'capacidade')
    search_fields = ('nome', 'bloco')


# Estou registrando as reservas para facilitar o gerenciamento.
@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('laboratorio', 'responsavel', 'data', 'hora_inicio', 'hora_fim')
    list_filter = ('data', 'laboratorio')
    search_fields = ('responsavel', 'finalidade')
