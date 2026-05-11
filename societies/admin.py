from django.contrib import admin
from .models import Society, Building, Floor, Flat


admin.site.register(Society)
admin.site.register(Building)
admin.site.register(Floor)
admin.site.register(Flat)