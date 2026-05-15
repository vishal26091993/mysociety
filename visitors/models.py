from django.db import models
from residents.models import Resident


class Visitor(models.Model):

    VISITOR_TYPES = (
        ('guest', 'Guest'),
        ('delivery', 'Delivery'),
        ('maid', 'Maid'),
        ('driver', 'Driver'),
        ('vendor', 'Vendor'),
    )

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('exited', 'Exited'),
    )

    resident = models.ForeignKey(
        Resident,
        on_delete=models.CASCADE,
        related_name='visitors'
    )

    visitor_name = models.CharField(max_length=255)

    mobile_number = models.CharField(max_length=15)

    visitor_type = models.CharField(
        max_length=20,
        choices=VISITOR_TYPES
    )

    purpose = models.TextField()

    vehicle_number = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )

    photo = models.ImageField(
        upload_to='visitors/',
        blank=True,
        null=True
    )

    entry_time = models.DateTimeField(auto_now_add=True)

    exit_time = models.DateTimeField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    approved_by_resident = models.BooleanField(default=False)

    def __str__(self):
        return self.visitor_name