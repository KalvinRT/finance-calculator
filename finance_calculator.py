# Finance Calculator
# Calculates:
# 1. Compound investment growth
# 2. Monthly loan payments

import stdio

# Calculates final investment value using compound interest
def investment(principal, rate, years):
    rate = rate / 100
    final_amount = principal * (1 + rate) ** years
    rounded_amount = round(final_amount, 2)

    return rounded_amount

# Calculates monthly loan payment based on amortization formula
def loan_payment(principal, rate, years):
    num_payments = years * 12
    # Convert annual rate to monthly rate
    monthly_rate = (rate/100) / 12
    numerator = monthly_rate * principal
    denominator = 1 - (1 + monthly_rate)**(-num_payments)
    monthly_payment = numerator / denominator

    return monthly_payment

# Gets a positive float input from the user (must be > 0)
def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                stdio.writeln("Amount cannot be zero or negative.")
                continue

            return value

        except:
            stdio.writeln("Invalid input. Please enter a number.")

def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                stdio.writeln("Amount cannot be negative.")
                continue

            return value
        
        except:
            stdio.writeln("Invalid input. Please enter a number.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                stdio.writeln("Years must be greater than zero.")
                continue

            return value
        
        except:
            stdio.writeln("Invalid input. Please enter a number.")

while True:
    stdio.writeln("")
    stdio.writeln("Finance Calculator")
    stdio.writeln("1. Investment Growth")
    stdio.writeln("2. Loan Payment")
    stdio.writeln("3. Exit")

    choice = input("Choose option 1, 2 or 3: ")

    if choice == "1":
        principal = get_positive_float("Enter principal amount: ")
        rate = get_non_negative_float("Enter annual interest rate (%): ")
        years = get_positive_int("Enter number of years: ")
        rounded_amount = investment(principal, rate, years)
        stdio.writeln(f"Final investment value: ${rounded_amount:.2f}")

    elif choice == "2":
        principal = get_positive_float("Enter loan amount: ")
        rate = get_non_negative_float("Enter annual interest rate (%): ")
        years = get_positive_int("Enter number of years: ")
        monthly_payment = loan_payment(principal, rate, years)
        stdio.writeln(f"Monthly Payment: ${monthly_payment:.2f}/month")

    elif choice == "3":
        stdio.writeln("Goodbye.")
        break

    else:
        stdio.writeln("Invalid selection, please try again.")