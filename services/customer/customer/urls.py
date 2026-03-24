from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import CustomerViewSet

router = DefaultRouter()
router.register("customer", CustomerViewSet, basename="customer")

urlpatterns = [
    path("api/", include(router.urls)),
]
