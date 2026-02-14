from django.urls import path
from .views import inventory_items, inventory_risk_report

urlpatterns = [
    path('items/', inventory_items),
    path('risk-report/', inventory_risk_report),
]
