from django import forms

from .models import Car, Owner


class OwnerForm(forms.ModelForm):
    class Meta:
        model = Owner
        fields = ("surname", "first_name", "birth_date")


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ("registration_number", "make", "model", "color")
