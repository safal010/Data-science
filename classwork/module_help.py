def calculate_petrol_needed(distance,mileage):
    return distance / mileage

def calculate_cost_trip(calculate_petrol_needed,petrol_price):
    return calculate_petrol_needed*petrol_price

def calculate_total_cost(calculate_cost_trip):
    return calculate_cost_trip*2