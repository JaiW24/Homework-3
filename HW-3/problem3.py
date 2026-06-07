# Get user input
p24 = float(input("Enter desired down payment amount: "))
r = float(input("Enter annual interest rate (decimal form): "))

k = 12

# Calculate monthly deposit needed
d = (p24 * (r / k)) / (((1 + r / k) ** (24 * k)) - 1)

# Display result
print("Monthly deposit needed:", d)
