def calculate_old_regime_tax(income, ded_80c, ded_80d, other_deductions):
    standard_deduction = 50000
    taxable_income = income - standard_deduction - ded_80c - ded_80d - other_deductions
    if taxable_income <= 500000:
        return 0  # Rebate u/s 87A
    
    tax = 0
    # Slabs: 0-2.5L: 0, 2.5-5L: 5%, 5-10L: 20%, >10L: 30%
    if taxable_income > 1000000:
        tax += (taxable_income - 1000000) * 0.30
        tax += 500000 * 0.20
        tax += 250000 * 0.05
    elif taxable_income > 500000:
        tax += (taxable_income - 500000) * 0.20
        tax += 250000 * 0.05
    elif taxable_income > 250000:
        tax += (taxable_income - 250000) * 0.05
    
    cess = tax * 0.04
    return tax + cess

def calculate_new_regime_tax(income):
    standard_deduction = 50000 # Applicable in New Regime for salary
    taxable_income = income - standard_deduction
    
    if taxable_income <= 700000:
        return 0 # Rebate u/s 87A
        
    tax = 0
    # Slabs: 0-3L: 0, 3-6L: 5%, 6-9L: 10%, 9-12L: 15%, 12-15L: 20%, >15L: 30%
    
    remaining_income = taxable_income
    
    # 0-3L
    remaining_income -= 300000
    if remaining_income <= 0: return 0
    
    # 3-6L (5%)
    slice_amt = min(remaining_income, 300000)
    tax += slice_amt * 0.05
    remaining_income -= 300000
    if remaining_income <= 0: return tax * 1.04
    
    # 6-9L (10%)
    slice_amt = min(remaining_income, 300000)
    tax += slice_amt * 0.10
    remaining_income -= 300000
    if remaining_income <= 0: return tax * 1.04

    # 9-12L (15%)
    slice_amt = min(remaining_income, 300000)
    tax += slice_amt * 0.15
    remaining_income -= 300000
    if remaining_income <= 0: return tax * 1.04

    # 12-15L (20%)
    slice_amt = min(remaining_income, 300000)
    tax += slice_amt * 0.20
    remaining_income -= 300000
    if remaining_income <= 0: return tax * 1.04
    
    # >15L (30%)
    tax += remaining_income * 0.30
    
    cess = tax * 0.04
    return tax + cess

def calculate_gst_data(sales, purchases, rate):
    output_gst = sales * (rate / 100)
    input_gst = purchases * (rate / 100)
    net_gst = output_gst - input_gst
    return output_gst, input_gst, net_gst

def get_recommendations(income, ded_80c, gst_payable=0, is_freelancer=False):
    recommendations = []
    
    if income > 1000000 and ded_80c < 150000:
        shortfall = 150000 - ded_80c
        recommendations.append(f"Invest Rs. {shortfall} more in 80C (ELSS, PPF, LIC) to save tax.")
        
    if gst_payable > 10000:
        recommendations.append("High GST payable! Check if you are missing any input tax credits on business purchases.")
        
    if is_freelancer:
        recommendations.append("As a freelancer, ensure you pay Advance Tax quarterly to avoid interest penalties.")
        
    return recommendations
