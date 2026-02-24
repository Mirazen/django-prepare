from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.LoginView.as_view(), name="login"),
    path("accounts/", include("accounts.urls")),
    path("products/", include("products.urls")),
    path("orders/", include("orders.urls")),
]
