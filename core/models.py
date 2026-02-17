from django.db import models
from django.contrib.auth.models import User

class TaxRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    annual_income = models.DecimalField(max_digits=12, decimal_places=2)
    deduction_80c = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    deduction_80d = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    other_deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax_old_regime = models.DecimalField(max_digits=12, decimal_places=2)
    tax_new_regime = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.created_at.strftime('%Y-%m-%d')}"

class GSTRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_sales = models.DecimalField(max_digits=12, decimal_places=2)
    gst_rate = models.DecimalField(max_digits=5, decimal_places=2) # e.g. 18.00
    total_purchases = models.DecimalField(max_digits=12, decimal_places=2)
    output_gst = models.DecimalField(max_digits=12, decimal_places=2)
    input_gst = models.DecimalField(max_digits=12, decimal_places=2)
    net_gst_payable = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"GST - {self.user.username} - {self.created_at}"

class TDSRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    monthly_salary = models.DecimalField(max_digits=12, decimal_places=2)
    monthly_tds = models.DecimalField(max_digits=12, decimal_places=2)
    annual_tds = models.DecimalField(max_digits=12, decimal_places=2)
    expected_refund_or_balance = models.DecimalField(max_digits=12, decimal_places=2, help_text="Positive for balance to pay, Negative for refund")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"TDS - {self.user.username} - {self.created_at}"
