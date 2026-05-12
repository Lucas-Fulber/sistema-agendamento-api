from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AvailabilityViewSet,
    ClientAppointmentListCreateView,
    ProviderAppointmentListView,
    ProviderAppointmentStatusUpdateView,
    ClientAppointmentCancelView,
)

router = DefaultRouter()
router.register(r'availabilities', AvailabilityViewSet, basename='availability')

urlpatterns = [
    path('', include(router.urls)),

    path(
        'appointments/client/',
        ClientAppointmentListCreateView.as_view(),
        name='client-appointments'
    ),
    path(
        'appointments/provider/',
        ProviderAppointmentListView.as_view(),
        name='provider-appointments'
    ),
    path(
        'appointments/provider/<int:pk>/status/',
        ProviderAppointmentStatusUpdateView.as_view(),
        name='provider-appointment-status'
    ),
    path(
        'appointments/client/<int:pk>/cancel/',
        ClientAppointmentCancelView.as_view(),
        name='client-appointment-cancel'
    ),
]