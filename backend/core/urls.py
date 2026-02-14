from django.contrib import admin
from django.urls import path
from apps.inventory import views as inventory_views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # Auth
    path("api/auth/login/", TokenObtainPairView.as_view()),
    path("api/auth/refresh/", TokenRefreshView.as_view()),

    # Inventory
    path("api/items/", inventory_views.inventory_items),
    path("api/risk-report/", inventory_views.inventory_risk_report),
]
