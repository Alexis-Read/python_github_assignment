print("Welcome to my Python program!")
savings = input("How many dollars did you save today?")
savings = float(savings)
weekly_savings = savings * 7
print(f"You are on track to save ${weekly_savings} this week!")
try:
    savings = float(savings)
except ValueError:
    print("Please enter a valid number.")
    exit()