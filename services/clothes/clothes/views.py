from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Clothes
from .serializers import ClothesSerializer


class ClothesViewSet(viewsets.ModelViewSet):
    queryset = Clothes.objects.all().order_by("id")
    serializer_class = ClothesSerializer
    filter_backends = [SearchFilter]
    search_fields = ["name", "brand", "size", "color", "material"]
