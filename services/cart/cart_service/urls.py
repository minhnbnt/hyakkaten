from django.urls import include, path

urlpatterns = [
    path("", include("cart.urls")),
]
