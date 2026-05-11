from django.db import models
from accounts.models import User
from societies.models import Flat


class Resident(models.Model):

    RESIDENT_TYPE = (
        ('owner', 'Owner'),
        ('tenant', 'Tenant'),
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    flat = models.ForeignKey(
        Flat,
        on_delete=models.CASCADE,
        related_name='residents'
    )

    resident_type = models.CharField(
        max_length=20,
        choices=RESIDENT_TYPE
    )

    phone_number = models.CharField(max_length=15)

    emergency_contact = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    move_in_date = models.DateField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username

class Vehicle(models.Model):

    VEHICLE_TYPES = (
        ('bike', 'Bike'),
        ('car', 'Car'),
    )

    resident = models.ForeignKey(
        Resident,
        on_delete=models.CASCADE,
        related_name='vehicles'
    )

    vehicle_number = models.CharField(max_length=30)

    vehicle_type = models.CharField(
        max_length=20,
        choices=VEHICLE_TYPES
    )

    parking_slot = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.vehicle_number        