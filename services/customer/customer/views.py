from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Customer
from .serializers import CustomerSerializer


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all().order_by("id")
    serializer_class = CustomerSerializer
    filter_backends = [SearchFilter]
    search_fields = ["name", "email", "phone", "address"]
