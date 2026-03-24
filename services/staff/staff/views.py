from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Staff
from .serializers import StaffSerializer


class StaffViewSet(viewsets.ModelViewSet):
    queryset = Staff.objects.all().order_by("id")
    serializer_class = StaffSerializer
    filter_backends = [SearchFilter]
    search_fields = ["name", "email", "phone", "position", "department"]
