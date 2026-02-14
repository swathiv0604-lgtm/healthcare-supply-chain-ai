import requests
from django.core.management.base import BaseCommand
from apps.inventory.models import Supplier, InventoryItem
from django.utils import timezone
import random
from datetime import timedelta



class Command(BaseCommand):
    help = "Sync inventory items from FDA openFDA API"

    def handle(self, *args, **kwargs):
        url = "https://api.fda.gov/drug/ndc.json?limit=10"

        response = requests.get(url)
        data = response.json()

        results = data.get("results", [])

        if not results:
            self.stdout.write(self.style.ERROR("No data received from FDA"))
            return

        for drug in results:
            brand_name = drug.get("brand_name", "Unknown Drug")
            manufacturer = drug.get("labeler_name", "Unknown Supplier")
            sku = drug.get("product_ndc")

            if not sku:
                continue

            supplier, _ = Supplier.objects.get_or_create(
                name=manufacturer
            )

            expiry_date = timezone.now().date() + timedelta(days=random.randint(180, 720))

            item, created = InventoryItem.objects.get_or_create(
                sku=sku,
                defaults={
                    "name": brand_name,
                    "supplier": supplier,
                    "batch_number": f"BATCH-{random.randint(1000,9999)}",
                    "expiry_date": expiry_date,
                    "quantity": random.randint(20, 200),
                    "minimum_quantity": 10,
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"Added: {item.name}"))
            else:
                self.stdout.write(f"Skipped existing SKU: {sku}")

        self.stdout.write(self.style.SUCCESS("FDA inventory sync completed ✅"))
