from django.db import models
from accounts.models import User


class Staff(models.Model):

    DEPARTMENT_CHOICES = (
        ('security', 'Security'),
        ('housekeeping', 'Housekeeping'),
        ('maintenance', 'Maintenance'),
        ('admin', 'Admin'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    employee_id = models.CharField(
        max_length=50,
        unique=True
    )

    department = models.CharField(
        max_length=30,
        choices=DEPARTMENT_CHOICES
    )

    joining_date = models.DateField()

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    shift_start = models.TimeField()

    shift_end = models.TimeField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.employee_id} - {self.user.username}"


class Attendance(models.Model):

    ATTENDANCE_STATUS = (
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('half_day', 'Half Day'),
        ('leave', 'Leave'),
    )

    staff = models.ForeignKey(
        Staff,
        on_delete=models.CASCADE,
        related_name='attendances'
    )

    attendance_date = models.DateField()

    check_in = models.TimeField(
        blank=True,
        null=True
    )

    check_out = models.TimeField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=ATTENDANCE_STATUS
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.staff} - {self.attendance_date}"


class Payroll(models.Model):

    PAYROLL_STATUS = (
        ('pending', 'Pending'),
        ('paid', 'Paid'),
    )

    staff = models.ForeignKey(
        Staff,
        on_delete=models.CASCADE,
        related_name='payrolls'
    )

    month = models.CharField(max_length=20)

    year = models.IntegerField()

    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    bonus = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    deductions = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_date = models.DateField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=PAYROLL_STATUS,
        default='pending'
    )

    def save(self, *args, **kwargs):

        self.total_salary = (
            self.basic_salary +
            self.bonus -
            self.deductions
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.staff} - {self.month}"