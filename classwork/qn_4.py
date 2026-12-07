def calculate_energy_cost(rate, unit):
    return rate * unit

def calculate_total_bill(calculate_energy_cost, service):
    return calculate_energy_cost + service

units_used_this_month = int(input("Enter your unit used this month: "))
one_unit = 9.5
service_charge = 30
energy_cost = calculate_energy_cost(one_unit, units_used_this_month)
print ("Energy cost: ", energy_cost)
total_bill = calculate_total_bill(energy_cost,service_charge)
print("Total bill: ", total_bill)


