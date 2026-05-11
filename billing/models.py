from django.db import models
from societies.models import Flat


class MaintenanceBill(models.Model):

    BILL_STATUS = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue'),
    )

    flat = models.ForeignKey(
        Flat,
        on_delete=models.CASCADE,
        related_name='maintenance_bills'
    )

    month = models.CharField(max_length=20)

    year = models.IntegerField()

    maintenance_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    penalty_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    due_date = models.DateField()

    paid_date = models.DateField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=BILL_STATUS,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        self.total_amount = (
            self.maintenance_amount +
            self.penalty_amount
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.flat.flat_number} - {self.month}"

class Payment(models.Model):

    PAYMENT_METHODS = (
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('bank_transfer', 'Bank Transfer'),
    )

    bill = models.OneToOneField(
        MaintenanceBill,
        on_delete=models.CASCADE,
        related_name='payment'
    )

    payment_method = models.CharField(
        max_length=30,
        choices=PAYMENT_METHODS
    )

    transaction_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    paid_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_date = models.DateField()

    remarks = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Payment - {self.bill}"