from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import LaptopViewSet

router = DefaultRouter()
router.register("laptop", LaptopViewSet, basename="laptop")

urlpatterns = [
    path("api/", include(router.urls)),
]
