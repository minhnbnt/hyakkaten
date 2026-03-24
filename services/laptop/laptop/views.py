from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Laptop
from .serializers import LaptopSerializer


class LaptopViewSet(viewsets.ModelViewSet):
    queryset = Laptop.objects.all().order_by("id")
    serializer_class = LaptopSerializer
    filter_backends = [SearchFilter]
    search_fields = ["name", "brand", "model"]
