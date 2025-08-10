from django.forms import ModelForm, TextInput, CharField, Select, DateInput
from .models import Reservation

class ReservationForms(ModelForm):
    class Meta:
        model = Reservation
        fields = ['name', 'nombre', 'date', 'heure']
        widgets = {
            'name': TextInput(attrs={'class': 'form-control'}),
            'nombre': Select(attrs={'class': 'form-control'}),
            'date': TextInput(attrs={'class': 'form-control datepicker'}),
            'heure': Select(attrs={'class': 'form-control'})
        }

