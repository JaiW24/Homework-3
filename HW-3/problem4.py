# Get user input
p0 = float(input("Enter amount to borrow: "))
r = float(input("Enter annual interest rate (decimal form): "))
n = int(input("Enter loan term in years: "))

k = 12

# Calculate monthly payment
d = p0 / ((1 - (1 + r / k) ** (-n * k)) / (r / k))

# Display result
print("Monthly payment:", d)
