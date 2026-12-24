from django.contrib import admin
from .models import Car, DriverLicense, Owner, Ownership


admin.site.register([Owner, Car, Ownership, DriverLicense])
