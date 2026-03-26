from django.db.models import Prefetch
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Cart, CartItem
from .serializers import CartAddSerializer, CartSerializer


class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all().order_by("id").prefetch_related(
        Prefetch("items", queryset=CartItem.objects.all().order_by("id"))
    )
    serializer_class = CartSerializer

    @action(detail=False, methods=["post"], url_path="add")
    def add(self, request):
        serializer = CartAddSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        customer_id = serializer.validated_data["customer_id"]
        product_type = serializer.validated_data["product_type"]
        product_id = serializer.validated_data["product_id"]
        quantity = serializer.validated_data["quantity"]

        cart, _ = Cart.objects.get_or_create(customer_id=customer_id)
        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product_type=product_type,
            product_id=product_id,
            defaults={"quantity": quantity},
        )
        if not created:
            item.quantity += quantity
            item.save(update_fields=["quantity", "updated_at"])

        payload = CartSerializer(cart).data
        return Response(payload, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["post"], url_path="clear")
    def clear(self, request):
        customer_id = request.data.get("customer_id")
        if not customer_id:
            return Response({"detail": "customer_id is required"}, status=status.HTTP_400_BAD_REQUEST)

        cart = Cart.objects.filter(customer_id=customer_id).first()
        if not cart:
            return Response({"detail": "Cart not found"}, status=status.HTTP_404_NOT_FOUND)

        cart.items.all().delete()
        payload = CartSerializer(cart).data
        return Response(payload, status=status.HTTP_200_OK)
