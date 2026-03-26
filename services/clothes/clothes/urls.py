from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ClothesViewSet

router = DefaultRouter()
router.register("clothes", ClothesViewSet, basename="clothes")

urlpatterns = [
    path("api/", include(router.urls)),
]
