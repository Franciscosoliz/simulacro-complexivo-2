from rest_framework import serializers
from .models import Show, Reservations

class ShowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Show
        fields = ["id", "movie_title", "room", "price", "available_seats"]

class ReservationsSerializer(serializers.ModelSerializer):
    show_id = serializers.CharField(source="show_id", read_only=True)

    class Meta:
        model = Reservations
        fields = ["id", "show_id", "customer_name", "seats", "status", "created_at"]