from django.db import models
from django.conf import settings
from django.utils import timezone


class Service(models.Model):
    provider = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='services'
    )

    name = models.CharField(max_length=100)
    description = models.TextField()

    duration = models.IntegerField(help_text="Duração em minutos")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(default=timezone.now, editable=False)

    def __str__(self):
        return self.name