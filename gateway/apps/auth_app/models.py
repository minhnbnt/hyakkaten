from django.conf import settings
from django.db import models


class UserProfile(models.Model):
    ROLE_STAFF = "staff"
    ROLE_CUSTOMER = "customer"
    ROLE_CHOICES = ((ROLE_STAFF, "Staff"), (ROLE_CUSTOMER, "Customer"))

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_CUSTOMER)

    def __str__(self) -> str:
        return f"{self.user.username} ({self.role})"
