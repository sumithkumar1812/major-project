from django import forms
from .models import Farmer, Query

class FarmerRegisterForm(forms.ModelForm):
    class Meta:
        model = Farmer
        fields = ['name', 'email', 'phone', 'password']


class QueryForm(forms.ModelForm):
    class Meta:
        model = Query
        fields = ['question']