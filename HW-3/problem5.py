# Get user input
d = float(input("Enter monthly payment you can afford: "))
r = float(input("Enter annual interest rate (decimal form): "))

k = 12

# 15 year mortgage
p15 = d * ((1 - (1 + r / k) ** (-15 * k)) / (r / k))

# 30 year mortgage
p30 = d * ((1 - (1 + r / k) ** (-30 * k)) / (r / k))

# Display results
print("Amount you can borrow for a 15-year mortgage:", p15)
print("Amount you can borrow for a 30-year mortgage:", p30)
