
from datetime import time

from rest_framework import serializers
from django.utils import timezone
from .models import Laboratorio, Reserva


class LaboratorioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laboratorio
        fields = '__all__'


class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'

    def validate_data(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError(
                "Não é possível criar uma reserva com data passada."
            )
        return value

    def validate(self, data):
        inicio = data.get(
            'hora_inicio',
            self.instance.hora_inicio if self.instance else None
        )
        fim = data.get(
            'hora_fim',
            self.instance.hora_fim if self.instance else None
        )

        # Horário de funcionamento do laboratório.
        abertura = time(7, 30)
        fechamento = time(22, 30)

        if inicio is not None and fim is not None:
            if inicio >= fim:
                raise serializers.ValidationError({
                    'hora_fim': "O horário final deve ser posterior ao horário inicial."
                })

            if inicio < abertura or fim > fechamento:
                raise serializers.ValidationError({
                    'hora_inicio': (
                        "As reservas devem ocorrer entre 07h30 e 22h30."
                    )
                })

        laboratorio = data.get(
            'laboratorio',
            self.instance.laboratorio if self.instance else None
        )
        data_reserva = data.get(
            'data',
            self.instance.data if self.instance else None
        )

        if laboratorio and data_reserva and inicio and fim:
            conflitos = Reserva.objects.filter(
                laboratorio=laboratorio,
                data=data_reserva,
                hora_inicio__lt=fim,
                hora_fim__gt=inicio
            )

            if self.instance:
                conflitos = conflitos.exclude(pk=self.instance.pk)

            if conflitos.exists():
                raise serializers.ValidationError(
                    "Já existe uma reserva para este laboratório nesse horário."
                )

        return data
