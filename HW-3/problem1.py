import math

# Get information from user
p0 = float(input("Enter the initial investment amount: "))
t = float(input("Enter the number of years: "))
r = float(input("Enter the annual interest rate (decimal form): "))

# Calculate final amount
pt = p0 * math.e ** (r * t)

# resuts
print("Final amount:", pt)
