from django.db import models


class ExpenseCategory(models.Model):

    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Vendor(models.Model):

    name = models.CharField(max_length=255)

    mobile_number = models.CharField(max_length=15)

    address = models.TextField(
        blank=True,
        null=True
    )

    service_type = models.CharField(
        max_length=255
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Expense(models.Model):

    PAYMENT_STATUS = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
    )

    category = models.ForeignKey(
        ExpenseCategory,
        on_delete=models.SET_NULL,
        null=True,
        related_name='expenses'
    )

    vendor = models.ForeignKey(
        Vendor,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='expenses'
    )

    title = models.CharField(max_length=255)

    description = models.TextField(
        blank=True,
        null=True
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    expense_date = models.DateField()

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='pending'
    )

    bill_file = models.FileField(
        upload_to='expenses/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Income(models.Model):

    INCOME_TYPES = (
        ('maintenance', 'Maintenance'),
        ('amenity', 'Amenity Booking'),
        ('penalty', 'Penalty'),
        ('other', 'Other'),
    )

    title = models.CharField(max_length=255)

    income_type = models.CharField(
        max_length=30,
        choices=INCOME_TYPES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    received_from = models.CharField(
        max_length=255
    )

    received_date = models.DateField()

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


from residents.models import Resident


class MaintenanceInvoice(models.Model):

    PAYMENT_STATUS = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue'),
    )

    resident = models.ForeignKey(
        Resident,
        on_delete=models.CASCADE,
        related_name='maintenance_invoices'
    )

    invoice_number = models.CharField(
        max_length=100,
        unique=True
    )

    billing_month = models.CharField(max_length=20)

    billing_year = models.IntegerField()

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    penalty_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    due_date = models.DateField()

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS,
        default='pending'
    )

    generated_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        self.total_amount = (
            self.amount +
            self.penalty_amount
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.invoice_number


class InvoicePayment(models.Model):

    PAYMENT_METHODS = (
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('bank_transfer', 'Bank Transfer'),
    )

    invoice = models.ForeignKey(
        MaintenanceInvoice,
        on_delete=models.CASCADE,
        related_name='payments'
    )

    payment_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=30,
        choices=PAYMENT_METHODS
    )

    transaction_reference = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    payment_date = models.DateField()

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.invoice)        

class FinancialTransaction(models.Model):

    TRANSACTION_TYPES = (
        ('credit', 'Credit'),
        ('debit', 'Debit'),
    )

    title = models.CharField(max_length=255)

    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    transaction_date = models.DateField()

    reference_id = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title        