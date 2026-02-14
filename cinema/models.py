from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Show(models.Model):
    movie_title = models.CharField(max_length=120, unique=True)
    room = models.CharField(max_length=20, unique=True)
    price = models.DecimalField(
        max_digits=10,  # total de dígitos
        decimal_places=2,  # decimales
        default=0
    )
    available_seats = models.IntegerField(
        null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(120)]
    )

    def __str__(self):
        return f"{self.movie_title} {self.room} {self.price} {self.available_seats}"

class Reservations(models.Model):
    show_id = models.ForeignKey(Show, on_delete=models.PROTECT, related_name="reservaciones")
    customer_name = models.CharField(max_length=120)
    seats =  models.FloatField(default=0)
    status =models.CharField(max_length=120), {
        ('RESERVED', 'reserved'),
        ('CONFIRMED', 'confirmed'),
        ('CANCELLED', 'cancelled')
    }
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.show_id} {self.customer_name} {self.seats} {self.status} {self.created_at}"