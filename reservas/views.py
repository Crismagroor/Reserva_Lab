
from rest_framework import viewsets
from rest_framework.generics import ListAPIView
from .models import Laboratorio, Reserva
from .serializers import LaboratorioSerializer, ReservaSerializer


# Aqui estou criando a consulta dos laboratórios.
# A ideia é permitir apenas a visualização dos dados.
class LaboratorioViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Laboratorio.objects.all()
    serializer_class = LaboratorioSerializer


# Aqui estou criando as operações de consulta e gerenciamento das reservas.
class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.select_related('laboratorio').all()
    serializer_class = ReservaSerializer

    # Aqui estou aplicando os filtros de laboratório e data, quando informados.
    def get_queryset(self):
        queryset = super().get_queryset()

        laboratorio = self.request.query_params.get('laboratorio')
        data = self.request.query_params.get('data')

        if laboratorio:
            queryset = queryset.filter(laboratorio_id=laboratorio)

        if data:
            queryset = queryset.filter(data=data)

        return queryset
