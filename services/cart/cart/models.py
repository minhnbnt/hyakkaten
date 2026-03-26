from django.db import models


class Cart(models.Model):
    customer_id = models.PositiveBigIntegerField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Cart #{self.id} for customer {self.customer_id}"


class CartItem(models.Model):
    PRODUCT_TYPE_LAPTOP = "laptop"
    PRODUCT_TYPE_CLOTHES = "clothes"
    PRODUCT_TYPE_CHOICES = (
        (PRODUCT_TYPE_LAPTOP, "Laptop"),
        (PRODUCT_TYPE_CLOTHES, "Clothes"),
    )

    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product_type = models.CharField(max_length=20, choices=PRODUCT_TYPE_CHOICES)
    product_id = models.PositiveBigIntegerField()
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("cart", "product_type", "product_id")

    def __str__(self) -> str:
        return f"{self.product_type}:{self.product_id} x {self.quantity}"
