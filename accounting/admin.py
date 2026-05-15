from django.contrib import admin
from .models import (
    ExpenseCategory,
    Vendor,
    Expense,
    Income,
    FinancialTransaction,
    MaintenanceInvoice,
    InvoicePayment
)

admin.site.register(ExpenseCategory)
admin.site.register(Vendor)
admin.site.register(Expense)
admin.site.register(Income)
admin.site.register(FinancialTransaction)
admin.site.register(MaintenanceInvoice)
admin.site.register(InvoicePayment)