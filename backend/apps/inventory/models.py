from django.db import models
from django.utils import timezone


class Supplier(models.Model):
    name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class InventoryItem(models.Model):
    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)

    # ✅ SAFE & CORRECT SUPPLIER LINK
    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='inventory_items'
    )

    batch_number = models.CharField(max_length=100)
    expiry_date = models.DateField()

    quantity = models.PositiveIntegerField()
    minimum_quantity = models.PositiveIntegerField(default=10)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['expiry_date']
        indexes = [
            models.Index(fields=['sku']),
            models.Index(fields=['expiry_date']),
        ]

    def is_low_stock(self):
        return self.quantity <= self.minimum_quantity

    def is_expired(self):
        return self.expiry_date < timezone.now().date()

    def stock_status(self):
        if self.is_expired():
            return "EXPIRED"
        if self.is_low_stock():
            return "LOW_STOCK"
        return "OK"

    def __str__(self):
        return f"{self.name} ({self.sku})"
