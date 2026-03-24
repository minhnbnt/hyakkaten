from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Mobile
from .serializers import MobileSerializer


class MobileViewSet(viewsets.ModelViewSet):
    queryset = Mobile.objects.all().order_by("id")
    serializer_class = MobileSerializer
    filter_backends = [SearchFilter]
    search_fields = ["name", "brand", "model"]
