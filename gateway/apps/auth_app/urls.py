from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("staff/", views.staff_dashboard, name="staff_dashboard"),
    path("staff/staff/", views.staff_list, name="staff_list"),
    path("staff/staff/new/", views.staff_create, name="staff_create"),
    path("staff/staff/<int:item_id>/edit/", views.staff_edit, name="staff_edit"),
    path("staff/staff/<int:item_id>/delete/", views.staff_delete, name="staff_delete"),
    path("staff/laptop/", views.laptop_list, name="laptop_list"),
    path("staff/laptop/new/", views.laptop_create, name="laptop_create"),
    path("staff/laptop/<int:item_id>/edit/", views.laptop_edit, name="laptop_edit"),
    path("staff/laptop/<int:item_id>/delete/", views.laptop_delete, name="laptop_delete"),
    path("staff/mobile/", views.mobile_list, name="mobile_list"),
    path("staff/mobile/new/", views.mobile_create, name="mobile_create"),
    path("staff/mobile/<int:item_id>/edit/", views.mobile_edit, name="mobile_edit"),
    path("staff/mobile/<int:item_id>/delete/", views.mobile_delete, name="mobile_delete"),
    path("customer/", views.customer_dashboard, name="customer_dashboard"),
    path("customer/products/", views.product_list, name="product_list"),
    path("customer/products/<str:product_type>/<int:item_id>/", views.product_detail, name="product_detail"),
    path("customer/profile/", views.customer_profile, name="customer_profile"),
]
