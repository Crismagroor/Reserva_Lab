
from rest_framework import serializers
from django.utils import timezone
from .models import Laboratorio, Reserva


# Aqui estou definindo os campos que a API vai disponibilizar dos laboratórios.
class LaboratorioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Laboratorio
        fields = '__all__'


# Aqui estou definindo os campos e as validações das reservas.
class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'

    # Aqui estou verificando se a data da reserva não ficou no passado.
    def validate_data(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError(
                "Não é possível criar uma reserva com data passada."
            )
        return value

    # Aqui estou verificando os horários e se já existe outra reserva no período.
    def validate(self, data):
        inicio = data.get('hora_inicio')
        fim = data.get('hora_fim')

        if inicio is None:
            inicio = self.instance.hora_inicio if self.instance else None

        if fim is None:
            fim = self.instance.hora_fim if self.instance else None

        if inicio is not None and fim is not None and inicio >= fim:
            raise serializers.ValidationError({
                'hora_fim': "O horário final deve ser posterior ao horário inicial."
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

            # Aqui estou ignorando a própria reserva durante uma edição.
            if self.instance:
                conflitos = conflitos.exclude(pk=self.instance.pk)

            if conflitos.exists():
                raise serializers.ValidationError(
                    "Já existe uma reserva para este laboratório nesse horário."
                )

        return data
