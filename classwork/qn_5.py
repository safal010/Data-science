from module_help import calculate_petrol_needed
from module_help import calculate_cost_trip
from module_help import calculate_total_cost

distance = int(input("Enter your distance: "))
bike_mileage = int(input("Enter your mileage: "))
petrol_price = int(input("Enter price: "))

petrol_needed = calculate_petrol_needed(distance,bike_mileage)
print(petrol_needed)
cost_trip = calculate_cost_trip(petrol_needed, petrol_price)
print(cost_trip)
total_cost = calculate_total_cost(cost_trip)
print(total_cost)