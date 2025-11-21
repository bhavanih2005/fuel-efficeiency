import sys

if len(sys.argv) == 4:
    distance = float(sys.argv[1])
    fuel = float(sys.argv[2])
    mileage = float(sys.argv[3])
    print("User provided input")
else:
    print("No input values, default values are used")
    distance = 200
    fuel = 1
    mileage = 14

fuel_efficiency = distance / mileage
efficiency=(exceptecd_fuel/ fuel_efficiency)*100
 

print("Distance travelled:", distance)
print("Fuel used:", fuel)
print("Mileage:", mileage)
print("Fuel efficiency:", fuel_efficiency)
print("Efficiency:", efficiency)