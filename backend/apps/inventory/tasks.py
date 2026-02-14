from celery import shared_task
from django.utils import timezone
from .models import InventoryItem
from .ml.predictor import predict_risk


@shared_task
def inventory_health_check():
    alerts = []

    for item in InventoryItem.objects.all():
        if item.is_expired():
            alerts.append(f"❌ EXPIRED: {item.name}")

        elif item.is_low_stock():
            alerts.append(f"⚠️ LOW STOCK: {item.name}")

        elif predict_risk(item) == "HIGH":
            alerts.append(f"🚨 HIGH RISK: {item.name}")

    return alerts
