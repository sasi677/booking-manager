from django import forms

from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["customer", "service", "date", "status"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}
