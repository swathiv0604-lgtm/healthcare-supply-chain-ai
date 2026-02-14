from django.contrib import admin
from .models import InventoryItem


@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'sku',
        'batch_number',
        'expiry_date',
        'quantity',
        'minimum_quantity',
        'is_active',
        'created_at',
    )

    list_filter = (
        'is_active',
        'expiry_date',
    )

    search_fields = (
        'name',
        'sku',
        'batch_number',
    )

    ordering = ('expiry_date',)
