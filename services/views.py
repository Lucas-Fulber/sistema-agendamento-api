from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import Service
from .serializers import ServiceSerializer
from users.permissions import IsProvider
from scheduling.models import Appointment


class ServiceViewSet(viewsets.ModelViewSet):
    serializer_class = ServiceSerializer
    queryset = Service.objects.all()

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]

        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsProvider()]

        return [AllowAny()]

    def get_queryset(self):
        if self.request.user.is_authenticated and self.request.user.user_type == 'provider':
            return Service.objects.filter(provider=self.request.user)

        return Service.objects.filter(is_active=True)

    def perform_create(self, serializer):
        serializer.save(provider=self.request.user)

    def destroy(self, request, *args, **kwargs):
        service = self.get_object()

        has_future_appointments = Appointment.objects.filter(
            service=service,
            status='confirmed',
            datetime__gt=timezone.now()
        ).exists()

        if has_future_appointments:
            return Response(
                {"detail": "Não é possível deletar serviço com agendamentos futuros confirmados."},
                status=status.HTTP_400_BAD_REQUEST
            )

        service.is_active = False
        service.save()

        return Response(
            {"detail": "Serviço desativado com sucesso."},
            status=status.HTTP_200_OK
        )