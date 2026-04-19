employees = [{"name":"Mario", "rate":500, "hours":40}, {"name":"Luigi", "rate":550, "hours":35}, {"name":"Peach", "rate":800, "hours":20}]

def calculate_pay(employees):
    total_company_payout = 0
    for x in employees:
        print(f"Pay for {x['name']}: ₱{x['rate'] * x['hours']}")
        total_company_payout += x['rate'] * x['hours']
    return f"Total Company Payout: ₱{total_company_payout}"
    
print(calculate_pay(employees))