# forms.py

from django import forms


class DeliveryForm(forms.Form):
    full_name = forms.CharField(max_length=255)
    email = forms.EmailField()
    phone = forms.CharField(max_length=50)

    address = forms.CharField(max_length=255)
    city = forms.CharField(max_length=100)
    state = forms.CharField(max_length=100)
    postal_code = forms.CharField(max_length=50)
    country = forms.CharField(max_length=100)

    notes = forms.CharField(
        required=False,
        widget=forms.Textarea
    )