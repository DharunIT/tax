from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import TaxRecord, GSTRecord, TDSRecord
from .forms import IncomeTaxForm, GSTForm, TDSForm
from .utils import calculate_old_regime_tax, calculate_new_regime_tax, get_recommendations

def home(request):
    return render(request, 'core/home.html')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def dashboard(request):
    tax_record = TaxRecord.objects.filter(user=request.user).order_by('-created_at').first()
    gst_record = GSTRecord.objects.filter(user=request.user).order_by('-created_at').first()
    tds_record = TDSRecord.objects.filter(user=request.user).order_by('-created_at').first()
    
    recommendations = []
    income = 0
    ded_80c = 0
    gst_payable = 0
    
    if tax_record:
        income = tax_record.annual_income
        ded_80c = tax_record.deduction_80c
        if tax_record.tax_new_regime < tax_record.tax_old_regime:
            recommendations.append("New Tax Regime is better for you based on your last calculation.")
        else:
            recommendations.append("Old Tax Regime saves more tax given your deductions.")
            
    if gst_record:
        gst_payable = gst_record.net_gst_payable
        
    # Get AI recommendations based on rule engine
    ai_recs = get_recommendations(income or 0, ded_80c or 0, gst_payable or 0, is_freelancer=(gst_record is not None))
    recommendations.extend(ai_recs)
    
    context = {
        'tax_record': tax_record,
        'gst_record': gst_record,
        'tds_record': tds_record,
        'recommendations': recommendations
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def calculate_tax(request):
    result = None
    if request.method == 'POST':
        form = IncomeTaxForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.user = request.user
            
            # Perform calculations
            record.tax_old_regime = calculate_old_regime_tax(
                record.annual_income, 
                record.deduction_80c, 
                record.deduction_80d, 
                record.other_deductions
            )
            
            record.tax_new_regime = calculate_new_regime_tax(record.annual_income)
            
            record.save()
            result = record
            # Redirect to show result or stay on page with result
            # We'll stay on page to show chart
    else:
        form = IncomeTaxForm()
        
    return render(request, 'core/calculate_tax.html', {'form': form, 'result': result})

@login_required
def calculate_gst(request):
    result = None
    if request.method == 'POST':
        form = GSTForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.user = request.user
            
            # Calc
            out_gst = record.total_sales * (record.gst_rate / 100)
            in_gst = record.total_purchases * (record.gst_rate / 100)
            net = out_gst - in_gst
            
            record.output_gst = out_gst
            record.input_gst = in_gst
            record.net_gst_payable = net
            
            record.save()
            result = record
    else:
        form = GSTForm()
        
    return render(request, 'core/calculate_gst.html', {'form': form, 'result': result})

@login_required
def estimate_tds(request):
    result = None
    if request.method == 'POST':
        form = TDSForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.user = request.user
            
            annual_salary = record.monthly_salary * 12
            tax_liability = calculate_new_regime_tax(annual_salary) # Estimate using new regime usually
            
            annual_tds_deducted = record.monthly_tds * 12
            balance = tax_liability - annual_tds_deducted
            
            record.annual_tds = annual_tds_deducted
            record.expected_refund_or_balance = balance
            
            record.save()
            result = record
    else:
        form = TDSForm()
        
    return render(request, 'core/estimate_tds.html', {'form': form, 'result': result})
