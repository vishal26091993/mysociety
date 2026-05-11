from django.db import models


class Society(models.Model):

    name = models.CharField(max_length=255)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Building(models.Model):

    society = models.ForeignKey(
        Society,
        on_delete=models.CASCADE,
        related_name='buildings'
    )

    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.society.name} - {self.name}"


class Floor(models.Model):

    building = models.ForeignKey(
        Building,
        on_delete=models.CASCADE,
        related_name='floors'
    )

    floor_number = models.IntegerField()

    def __str__(self):
        return f"{self.building.name} - Floor {self.floor_number}"


class Flat(models.Model):

    floor = models.ForeignKey(
        Floor,
        on_delete=models.CASCADE,
        related_name='flats'
    )

    flat_number = models.CharField(max_length=20)

    AREA_TYPES = (
        ('1bhk', '1 BHK'),
        ('2bhk', '2 BHK'),
        ('3bhk', '3 BHK'),
        ('4bhk', '4 BHK'),
    )

    flat_type = models.CharField(max_length=20, choices=AREA_TYPES)

    area_sqft = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    maintenance_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return self.flat_number