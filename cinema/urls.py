from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ShowViewSet, ReservationsViewSet
from .movie_types_views import movie_types_list_create, movie_types_detail
from .reservation_services_views import reservation_services_list_create, reservation_services_detail

router = DefaultRouter()
router.register(r"show", ShowViewSet, basename="show")
router.register(r"reservaciones", ReservationsViewSet, basename="reservaciones")

urlpatterns = [
    # Mongo
    path("movie-types/", movie_types_list_create),
    path("movie-types//", movie_types_detail),
    path("reservation-services/", reservation_services_list_create),
    path("reservation-services//", reservation_services_detail),
]

urlpatterns += router.urls