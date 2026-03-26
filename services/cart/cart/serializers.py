from rest_framework import serializers

from .models import Cart, CartItem


class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ["id", "product_type", "product_id", "quantity"]


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)

    class Meta:
        model = Cart
        fields = ["id", "customer_id", "items", "created_at", "updated_at"]


class CartAddSerializer(serializers.Serializer):
    customer_id = serializers.IntegerField(min_value=1)
    product_type = serializers.ChoiceField(choices=[CartItem.PRODUCT_TYPE_LAPTOP, CartItem.PRODUCT_TYPE_CLOTHES])
    product_id = serializers.IntegerField(min_value=1)
    quantity = serializers.IntegerField(min_value=1)
