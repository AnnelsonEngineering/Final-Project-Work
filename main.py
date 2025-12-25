from models import Farmer
from utils import predict_annual_yield

print("FARMERLINE COCOA YIELD PREDICTOR")
print("Region: Western North")

name = input("Enter farmer name: ").strip()

farmer = Farmer(name, "WESTERN NORTH")

print("\nEnter cocoa harvest (bags) for the first 3 months:")

month = 1
while month <= 3:
    try:
        bags = float(input(f"Month {month}: "))
        if bags < 0:
            print("Harvest cannot be negative. Enter a valid number.")
            continue
        farmer.add_harvest(bags)
        month += 1
    except ValueError:
        print("Invalid input. Please enter a numeric value.")

average = farmer.get_average_harvest()
predicted_yield = predict_annual_yield(average, farmer.location)

print("\n--- YIELD SUMMARY ---")
print("Farmer:", farmer.name)
print("Region:", farmer.location.title())
print(f"Average monthly harvest: {average:.2f} bags")
print(f"Estimated annual yield: {predicted_yield:.2f} bags")