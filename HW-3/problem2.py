# Get user input
d = float(input("Enter the monthly deposit amount: "))
r = float(input("Enter the annual interest rate (decimal form): "))

k = 12

# Calculate final balance
p24 = d * (((1 + r / k) ** (24 * k)) - 1) / (r / k)

# Display result
print("Final balance after 24 months:", p24)
