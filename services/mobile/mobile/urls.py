from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MobileViewSet

router = DefaultRouter()
router.register("mobile", MobileViewSet, basename="mobile")

urlpatterns = [
    path("api/", include(router.urls)),
]
