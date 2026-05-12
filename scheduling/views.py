from rest_framework import viewsets, generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Availability, Appointment
from .serializers import AvailabilitySerializer, AppointmentSerializer
from users.permissions import IsProvider, IsClient


class AvailabilityViewSet(viewsets.ModelViewSet):
    serializer_class = AvailabilitySerializer
    queryset = Availability.objects.all()
    permission_classes = [IsAuthenticated, IsProvider]

    def get_queryset(self):
        return Availability.objects.filter(provider=self.request.user)

    def perform_create(self, serializer):
        serializer.save(provider=self.request.user)


class ClientAppointmentListCreateView(generics.ListCreateAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated, IsClient]

    def get_queryset(self):
        queryset = Appointment.objects.filter(client=self.request.user)

        status_param = self.request.query_params.get('status')
        date_param = self.request.query_params.get('date')

        if status_param:
            queryset = queryset.filter(status=status_param)

        if date_param:
            queryset = queryset.filter(datetime__date=date_param)

        return queryset.order_by('datetime')


class ProviderAppointmentListView(generics.ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated, IsProvider]

    def get_queryset(self):
        queryset = Appointment.objects.filter(service__provider=self.request.user)

        status_param = self.request.query_params.get('status')
        date_param = self.request.query_params.get('date')

        if status_param:
            queryset = queryset.filter(status=status_param)

        if date_param:
            queryset = queryset.filter(datetime__date=date_param)

        return queryset.order_by('datetime')


class ProviderAppointmentStatusUpdateView(APIView):
    permission_classes = [IsAuthenticated, IsProvider]

    def patch(self, request, pk):
        try:
            appointment = Appointment.objects.get(
                pk=pk,
                service__provider=request.user
            )
        except Appointment.DoesNotExist:
            return Response(
                {"detail": "Agendamento não encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

        if appointment.status == 'cancelled':
            return Response(
                {"detail": "Agendamentos cancelados não podem ser alterados."},
                status=status.HTTP_400_BAD_REQUEST
            )

        new_status = request.data.get('status')

        if new_status not in ['confirmed', 'cancelled']:
            return Response(
                {"detail": "Status inválido. Use 'confirmed' ou 'cancelled'."},
                status=status.HTTP_400_BAD_REQUEST
            )

        appointment.status = new_status
        appointment.save()

        serializer = AppointmentSerializer(appointment)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ClientAppointmentCancelView(APIView):
    permission_classes = [IsAuthenticated, IsClient]

    def patch(self, request, pk):
        try:
            appointment = Appointment.objects.get(
                pk=pk,
                client=request.user
            )
        except Appointment.DoesNotExist:
            return Response(
                {"detail": "Agendamento não encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

        if appointment.status == 'cancelled':
            return Response(
                {"detail": "Este agendamento já está cancelado."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if appointment.status != 'pending':
            return Response(
                {"detail": "O cliente só pode cancelar agendamentos pendentes."},
                status=status.HTTP_400_BAD_REQUEST
            )

        appointment.status = 'cancelled'
        appointment.save()

        serializer = AppointmentSerializer(appointment)
        return Response(serializer.data, status=status.HTTP_200_OK)