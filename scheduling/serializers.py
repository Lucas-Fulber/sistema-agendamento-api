from django.utils import timezone
from rest_framework import serializers
from .models import Availability, Appointment
from services.models import Service


class AvailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Availability
        fields = ['id', 'provider', 'weekday', 'start_time', 'end_time']
        read_only_fields = ['id', 'provider']

    def validate(self, data):
        request = self.context['request']
        provider = request.user

        weekday = data.get('weekday')
        start_time = data.get('start_time')
        end_time = data.get('end_time')

        if start_time >= end_time:
            raise serializers.ValidationError(
                "O horário de início deve ser menor que o horário de fim."
            )

        overlapping = Availability.objects.filter(
            provider=provider,
            weekday=weekday,
            start_time__lt=end_time,
            end_time__gt=start_time
        )

        if self.instance:
            overlapping = overlapping.exclude(id=self.instance.id)

        if overlapping.exists():
            raise serializers.ValidationError(
                "Já existe um horário sobreposto para este prestador neste dia."
            )

        return data

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'client', 'service', 'datetime', 'status']
        read_only_fields = ['id', 'client', 'status']

    def validate(self, data):
        request = self.context['request']
        user = request.user
        service = data.get('service')
        appointment_datetime = data.get('datetime')

        if user.user_type != 'client':
            raise serializers.ValidationError(
                "Apenas clientes podem criar agendamentos."
            )

        if not service.is_active:
            raise serializers.ValidationError(
                "Não é possível agendar um serviço inativo."
            )

        if appointment_datetime <= timezone.now():
            raise serializers.ValidationError(
                "O agendamento deve ser em uma data e horário futuros."
            )

        provider = service.provider
        weekday = appointment_datetime.weekday()
        appointment_time = appointment_datetime.time()

        availability_exists = Availability.objects.filter(
            provider=provider,
            weekday=weekday,
            start_time__lte=appointment_time,
            end_time__gt=appointment_time
        ).exists()

        if not availability_exists:
            raise serializers.ValidationError(
                "O horário escolhido não está dentro da disponibilidade do prestador."
            )

        conflict_exists = Appointment.objects.filter(
            service__provider=provider,
            datetime=appointment_datetime,
            status__in=['pending', 'confirmed']
        ).exists()

        if conflict_exists:
            raise serializers.ValidationError(
                "Já existe um agendamento para este prestador neste horário."
            )

        return data

    def create(self, validated_data):
        return Appointment.objects.create(
            client=self.context['request'].user,
            **validated_data
        )