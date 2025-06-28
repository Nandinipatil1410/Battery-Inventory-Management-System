from django import forms
from .models import Battery, Transaction

class BatteryForm(forms.ModelForm):
    class Meta:
        model = Battery
        fields = ['battery_id', 'charge_status', 'condition']

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['battery', 'transaction_type']
