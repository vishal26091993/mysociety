from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = (
        ('super_admin', 'Super Admin'),
        ('society_admin', 'Society Admin'),
        ('resident', 'Resident'),
        ('security', 'Security'),
        ('accountant', 'Accountant'),
    )

    role = models.CharField(max_length=30, choices=ROLE_CHOICES)
    mobile = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.username