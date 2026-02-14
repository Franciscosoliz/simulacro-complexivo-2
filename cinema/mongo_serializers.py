from rest_framework import serializers

class MovieTypeSerializer(serializers.Serializer):
    movie_title = serializers.CharField(max_length=120)
    genre = serializers.CharField(required=False, allow_blank=True)
    duration_min = serializers.DateTimeField(required=False)
    rating = serializers.FloatField(required=False)
    is_active = serializers.BooleanField(default=True)

class ReservationServiceSerializer(serializers.Serializer):
    reservation_id = serializers.IntegerField(required=False, min_value=0)        
    event_type = serializers.CharField(max_length=120),
    CHOICES = {
        ("CREATED", "created"),
        ("CONFIRMED","confirmed"),
        ("CANCELLED", "cancelled"),
        ("CHECKED_IN","checked_in")
        } 
    source = serializers.CharField(max_length=120), {
        ("WEB", "web"),
        ("MOBILE", "mobile"),
        ("SYSTEM", "system")
    }    
    note = serializers.CharField(max_length=120)
    created_at = serializers.DateField(required=False)