from django.contrib import admin
from .models import (
    AssetCategory,
    Asset,
    InventoryItem,
    AssetMaintenance,
    AssetIssue
)

admin.site.register(AssetCategory)
admin.site.register(Asset)
admin.site.register(InventoryItem)
admin.site.register(AssetMaintenance)
admin.site.register(AssetIssue)