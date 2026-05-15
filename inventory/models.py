from django.db import models
from accounting.models import Vendor


class AssetCategory(models.Model):

    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Asset(models.Model):

    ASSET_STATUS = (
        ('active', 'Active'),
        ('under_maintenance', 'Under Maintenance'),
        ('damaged', 'Damaged'),
        ('inactive', 'Inactive'),
    )

    category = models.ForeignKey(
        AssetCategory,
        on_delete=models.SET_NULL,
        null=True,
        related_name='assets'
    )

    vendor = models.ForeignKey(
        Vendor,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='assets'
    )

    asset_name = models.CharField(max_length=255)

    asset_code = models.CharField(
        max_length=100,
        unique=True
    )

    purchase_date = models.DateField()

    purchase_cost = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    warranty_expiry = models.DateField(
        blank=True,
        null=True
    )

    asset_status = models.CharField(
        max_length=30,
        choices=ASSET_STATUS,
        default='active'
    )

    location = models.CharField(max_length=255)

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.asset_name


class InventoryItem(models.Model):

    item_name = models.CharField(max_length=255)

    quantity = models.IntegerField(default=0)

    minimum_stock_alert = models.IntegerField(default=5)

    unit = models.CharField(
        max_length=50,
        default='pcs'
    )

    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.item_name


class AssetMaintenance(models.Model):

    asset = models.ForeignKey(
        Asset,
        on_delete=models.CASCADE,
        related_name='maintenance_logs'
    )

    maintenance_title = models.CharField(max_length=255)

    maintenance_date = models.DateField()

    next_maintenance_date = models.DateField(
        blank=True,
        null=True
    )

    maintenance_cost = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.maintenance_title


class AssetIssue(models.Model):

    ISSUE_STATUS = (
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    )

    asset = models.ForeignKey(
        Asset,
        on_delete=models.CASCADE,
        related_name='issues'
    )

    issue_title = models.CharField(max_length=255)

    description = models.TextField()

    reported_date = models.DateField()

    issue_status = models.CharField(
        max_length=30,
        choices=ISSUE_STATUS,
        default='open'
    )

    def __str__(self):
        return self.issue_title