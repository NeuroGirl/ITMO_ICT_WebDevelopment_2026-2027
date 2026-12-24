from django.db import models

class Owner(models.Model):
    id_owner = models.AutoField(primary_key=True)
    surname = models.CharField(max_length=30)
    first_name = models.CharField(max_length=30)
    birth_date = models.DateTimeField()

    def __str__(self):
        return f'{self.first_name} {self.surname}'


class Car(models.Model):
    id_car = models.AutoField(primary_key=True)
    registration_number = models.CharField(max_length=15)
    make = models.CharField(max_length=20)
    model = models.CharField(max_length=20)
    color = models.CharField(max_length=30, null=True, blank=True)
    owners = models.ManyToManyField(Owner, through='Ownership')  

    def __str__(self):
        return f'{self.make} {self.model}'

class Ownership(models.Model):
    id_owner_car = models.AutoField(primary_key=True)
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name="ownerships", null=True, blank=True)
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="ownerships", null=True, blank=True)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField(null=True, blank=True)


class DriverLicense(models.Model):
    id_license = models.AutoField(primary_key=True)
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, related_name="driver_licenses")
    license_number = models.CharField(max_length=10)
    license_type = models.CharField(max_length=10)
    issue_date = models.DateTimeField()
