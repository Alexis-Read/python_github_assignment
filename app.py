# Welcome message
print("Welcome to my Python program!")
# Ask how much saved today
savings = input("How many dollars did you save today?")
# Test input
try:
    savings = float(savings)
except ValueError:
    print("Please enter a valid number.")
    exit()
# Calculate weekly savings
weekly_savings = savings * 7
# Results
print(f"You are on track to save ${weekly_savings} this week!")

