from django.contrib import admin
from .models import Staff, Attendance, Payroll


admin.site.register(Staff)
admin.site.register(Attendance)
admin.site.register(Payroll)