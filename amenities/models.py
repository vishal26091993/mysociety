from django.db import models
from residents.models import Resident


class Amenity(models.Model):

    name = models.CharField(max_length=255)

    description = models.TextField()

    booking_charge = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class AmenityBooking(models.Model):

    BOOKING_STATUS = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    )

    resident = models.ForeignKey(
        Resident,
        on_delete=models.CASCADE,
        related_name='amenity_bookings'
    )

    amenity = models.ForeignKey(
        Amenity,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    booking_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=BOOKING_STATUS,
        default='pending'
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):

        self.total_amount = self.amenity.booking_charge

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.resident} - {self.amenity}"