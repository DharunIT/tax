from django import forms
from .models import TaxRecord, GSTRecord, TDSRecord

class IncomeTaxForm(forms.ModelForm):
    class Meta:
        model = TaxRecord
        fields = ['annual_income', 'deduction_80c', 'deduction_80d', 'other_deductions']
        widgets = {
            'annual_income': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Annual Income'}),
            'deduction_80c': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '80C Investments (Max 1.5L)'}),
            'deduction_80d': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Medical Insurance Premium'}),
            'other_deductions': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Other Deductions'}),
        }

class GSTForm(forms.ModelForm):
    class Meta:
        model = GSTRecord
        fields = ['total_sales', 'gst_rate', 'total_purchases']
        widgets = {
            'total_sales': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Total Sales'}),
            'gst_rate': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'GST Rate (%)'}),
            'total_purchases': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Total Purchases'}),
        }

class TDSForm(forms.ModelForm):
    class Meta:
        model = TDSRecord
        fields = ['monthly_salary', 'monthly_tds']
        widgets = {
            'monthly_salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Monthly Salary'}),
            'monthly_tds': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'TDS Deducted per Month'}),
        }
